const fs=require('fs'),ts=require('typescript');const vm=require('vm'),path=require('path');
const src=fs.readFileSync(path.join(__dirname,'../src/game/engine.ts'),'utf8');
const compiled=ts.transpileModule(src,{compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2022}}).outputText;
const ctx={exports:{},module:{exports:{}},require}; vm.runInNewContext(compiled,ctx);
const score=ctx.exports.scoreFromCounts;
const n=16,k=8;let zeros=0,total=0,sum=0,max=0,min=Infinity;const hist={};
for(let mask=0;mask<(1<<n);mask++){
 let tp=0,fp=0;
 for(let i=0;i<n;i++)if(mask>>i&1){if(i<k)tp++;else fp++}
 const s=score(n,k,tp,fp);sum+=s;max=Math.max(max,s);min=Math.min(min,s);if(s===0)zeros++;hist[s]=(hist[s]||0)+1;total++;
 if(tp===k&&fp===0&&s!==1000)throw Error('perfect not 1000');
 if(tp===k&&fp===n-k&&s!==0)throw Error('select all not zero');
}
for(let tp=0;tp<=k;tp++)for(let fp=0;fp<=n-k;fp++){
 const a=score(n,k,tp,fp);
 if(tp<k&&score(n,k,tp+1,fp)<a)throw Error('adding true decreased score');
 if(fp<n-k&&score(n,k,tp,fp+1)>a)throw Error('adding false increased score');
}
const r={status:'PASS',n,k,selections:total,zeroScores:zeros,zeroPercent:Number((100*zeros/total).toFixed(2)),uniformSubsetMeanScore:Math.round(sum/total),max,min,exampleOneTrueNoExtras:score(n,k,1,0),exampleFourTrueNoExtras:score(n,k,4,0),exampleSevenTrueOneExtra:score(n,k,7,1),note:'Uniform random subsets, not representative of human players. No scoring changes made.'};
fs.writeFileSync(path.join(__dirname,'../design/stage13/fairness_distribution.json'),JSON.stringify(r,null,2)+'\n');console.log(JSON.stringify(r,null,2));
