// Run from the repository root. No network operations or deployment.
import {readFileSync, mkdirSync, writeFileSync, copyFileSync} from 'node:fs';
import {dirname} from 'node:path';
import {Script} from 'node:vm';
const dir = 'dist-baba/games/kadim-yarik';
const source = readFileSync('public/kadim-yarik.html','utf8');
if (!source.includes('kadim_yarik_save_v1') || !source.includes('src="/_lib/baba-sdk.js')) throw Error('Check BABA SDK and save compatibility');
const html = source.replace('src="/_lib/baba-sdk.js','src="../_lib/baba-sdk.js').replaceAll("'/assets/aistudio/","'./assets/aistudio/");
for (const m of html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)) new Script(m[1]);
for (const [,path] of html.matchAll(/'\.\/(assets\/(?:aistudio|char-videos)\/[\w.-]+)'/g)) {
  mkdirSync(dirname(dir+'/'+path),{recursive:true});
  copyFileSync('public/'+path,dir+'/'+path);
}
mkdirSync(dir,{recursive:true});
mkdirSync('dist-baba/games/_lib',{recursive:true});
copyFileSync('public/_lib/baba-sdk.js','dist-baba/games/_lib/baba-sdk.js');
writeFileSync(dir+'/index.html',html);
