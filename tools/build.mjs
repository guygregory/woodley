import {build} from 'esbuild';
import {copyFile, mkdir, readFile, writeFile} from 'node:fs/promises';
await mkdir('map/fonts',{recursive:true});
for(const family of ['dm-sans','fraunces']){
  const dir='node_modules/@fontsource-variable/'+family;
  await copyFile(dir+'/files/'+family+'-latin-wght-normal.woff2','map/fonts/'+family+'.woff2');
  const license=await readFile(dir+'/LICENSE','utf8');
  await writeFile('map/fonts/'+family+'-LICENSE.txt',license.replace(/[ \t]+$/gm,''));
}
await copyFile('node_modules/three/LICENSE','map/THREE-LICENSE.txt');
await build({entryPoints:['map/src/boot.js'],bundle:true,minify:true,format:'esm',target:'es2020',
  outfile:'map/woodley.js',charset:'utf8',legalComments:'eof',logLevel:'info'});
