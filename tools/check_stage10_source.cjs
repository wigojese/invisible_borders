const ts=require('typescript'), fs=require('node:fs'), path=require('node:path');
const root=path.resolve(__dirname,'..');
const paths=['src/main.tsx','src/app/App.tsx','src/app/ErrorBoundary.tsx','src/components/WorldArtwork.tsx','src/components/Navigation.tsx','src/domain/routes.ts','src/geography/GeoLab.tsx','src/game/engine.ts','vite.config.ts','playwright.config.ts'];
let errors=0;
for (const name of paths){const input=fs.readFileSync(path.join(root,name),'utf8');const ret=ts.transpileModule(input,{fileName:name,compilerOptions:{target:ts.ScriptTarget.ES2022,jsx:ts.JsxEmit.ReactJSX,module:ts.ModuleKind.ESNext},reportDiagnostics:true});const e=(ret.diagnostics||[]).filter(d=>d.category===ts.DiagnosticCategory.Error);errors+=e.length;for(const issue of e)console.error(name,ts.flattenDiagnosticMessageText(issue.messageText,'\n'))}
console.log(`${paths.length} TS/TSX files syntax-transpiled; errors=${errors}. NOT an npm typecheck or production build.`);process.exitCode=errors?1:0;
