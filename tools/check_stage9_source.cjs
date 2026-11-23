// Syntax-level validation using the locally installed global TypeScript compiler.
// This is NOT a typecheck against React/Vite types or a successful npm build.
const ts = require('/opt/nvm/versions/node/v22.16.0/lib/node_modules/typescript');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const paths = ['src/main.tsx','src/app/App.tsx','src/app/ErrorBoundary.tsx','src/components/WorldArtwork.tsx','src/components/Navigation.tsx','src/domain/routes.ts','src/geography/GeoLab.tsx','vite.config.ts','playwright.config.ts'];
let found = 0;
for (const name of paths) {
  const p = path.join(root,name);
  const txt = fs.readFileSync(p,'utf8');
  const result = ts.transpileModule(txt,{fileName:name,compilerOptions:{target:ts.ScriptTarget.ES2022,jsx:ts.JsxEmit.ReactJSX,module:ts.ModuleKind.ESNext},reportDiagnostics:true});
  const problems = (result.diagnostics||[]).filter(d=>d.category===ts.DiagnosticCategory.Error);
  if(!result.outputText||problems.length) {console.error(name,problems.map(d=>ts.flattenDiagnosticMessageText(d.messageText,'\n')));found+=problems.length||1;}
}
console.log(`${paths.length} TypeScript/TSX files transpiled; syntax errors: ${found}. (Dependency typecheck unavailable offline.)`);
process.exitCode=found>0?1:0;
