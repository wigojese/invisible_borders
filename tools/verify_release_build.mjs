#!/usr/bin/env node
/**
 * Offline build preflight and connected clean-build verifier.
 * Never deploys, never updates release authorization or GATE statuses.
 * Usage:
 *   node tools/verify_release_build.mjs --inspect
 *   node tools/verify_release_build.mjs --verify   (connected machine, after lockfile created)
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import process from 'node:process';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const mode = process.argv[2] ?? '--inspect';
if (!['--inspect','--verify'].includes(mode)) {
  console.error('Usage: node tools/verify_release_build.mjs --inspect|--verify');
  process.exit(2);
}
const stamp = new Date().toISOString().replace(/[:.]/g,'-');
const evidenceDir = path.join(root,'docs','release-evidence','build',stamp);
fs.mkdirSync(evidenceDir,{recursive:true});
const nodeMajor = Number(process.versions.node.split('.')[0]);
const nodeMinor = Number(process.versions.node.split('.')[1]);
const compatible = (nodeMajor===20&&nodeMinor>=19)||(nodeMajor===22&&nodeMinor>=12)||nodeMajor>22;
const present=(p)=>fs.existsSync(path.join(root,p));
const result = {
  phase: 'RELEASE_READINESS_STEP_1_BUILD',
  mode,
  checkedAt: new Date().toISOString(),
  machine: {node:process.version,platform:process.platform,arch:process.arch,hostname:os.hostname()},
  requiredNodeCompatible: compatible,
  files: {
    packageJson: present('package.json'),
    packageLock: present('package-lock.json'),
    nodeModules: present('node_modules'),
    compiledDist: present('dist/index.html'),
    compiledSmokeSuite: present('tests/shell.spec.ts'),
    playwrightConfig: present('playwright.config.ts'),
    unitTests: present('tests/engine.test.ts'),
  },
  steps: [],
  // This verifier's success is evidence only. An external reviewer must separately authorize gate closure.
  buildGate: 'BLOCKED',
  deploymentAuthorized: false,
};
function report(){
  const target=path.join(evidenceDir,'result.json');
  fs.writeFileSync(target,JSON.stringify(result,null,2)+'\n');
  console.log(`Evidence: ${path.relative(root,target)}`);
  console.log(`BUILD gate: ${result.buildGate} (never auto-approved)`);
}
function command(label,cmd,args,timeout=600000){
  const started=new Date().toISOString();
  const outcome=spawnSync(cmd,args,{cwd:root,encoding:'utf8',timeout,shell:process.platform==='win32',maxBuffer:1024*1024*30});
  const log=`$ ${cmd} ${args.join(' ')}\n${outcome.stdout||''}\n${outcome.stderr||''}\n`;
  const filename=`${String(result.steps.length+1).padStart(2,'0')}_${label.replace(/[^a-z0-9_-]/gi,'_')}.log`;
  fs.writeFileSync(path.join(evidenceDir,filename),log);
  const entry={label,started,exitCode:outcome.status,error:outcome.error?.message??null,log:filename,passed:outcome.status===0};
  result.steps.push(entry);
  console.log(`${entry.passed?'PASS':'FAIL'} ${label}`);
  return entry.passed;
}
if (!compatible) {
  result.steps.push({label:'node-version',passed:false,note:'Vite 8 needs Node 20.19+, 22.12+, or a newer supported version.'});
  report();process.exit(1);
}
if(mode==='--inspect'){
  const pkg=JSON.parse(fs.readFileSync(path.join(root,'package.json'),'utf8'));
  result.packageVersion=pkg.version;
  result.dependencyCount=Object.keys(pkg.dependencies??{}).length+Object.keys(pkg.devDependencies??{}).length;
  result.steps.push({label:'offline-preflight',passed:result.files.packageLock&&result.files.nodeModules&&result.files.compiledDist,note:'This does not prove a build. Run --verify on a connected system with a committed lockfile.'});
  report();
  process.exit(result.steps[0].passed?0:1);
}
if(!result.files.packageLock){
  result.steps.push({label:'lockfile-prerequisite',passed:false,note:'On a connected machine run npm install --package-lock-only, inspect and commit package-lock.json, then rerun --verify.'});
  report();process.exit(1);
}
const commands=[
 ['npm-clean-install','npm',['ci','--no-audit','--no-fund']],
 ['typecheck','npm',['run','typecheck']],
 ['lint','npm',['run','lint']],
 ['unit-tests','npm',['run','test']],
 ['production-build','npm',['run','build']],
 ['browser-install','npx',['playwright','install','chromium']],
 ['compiled-browser-tests','npm',['run','test:smoke']],
 ['dependency-tree','npm',['ls','--all']],
 ['security-audit','npm',['audit','--audit-level=high']],
];
for(const [label,exe,args] of commands){
  if(!command(label,exe,args)){
    result.steps.push({label:'pipeline',passed:false,note:'Stopped on first failure. Investigate the preceding log and rerun from clean install.'});
    report();process.exit(1);
  }
}
result.compiledArtifacts=['dist/index.html'];
result.steps.push({label:'pipeline',passed:true,note:'Build and compiled-browser checks passed on this machine; independent code review and all other P0 gates are still required.'});
// Record factual test outcome without changing the administrative gate status or claiming owner sign-off.
result.verifiedBuildOnThisMachine=true;
report();
