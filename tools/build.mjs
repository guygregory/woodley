import {build} from 'esbuild';
import {createHash} from 'node:crypto';
import {copyFile, mkdir, readdir, readFile, writeFile} from 'node:fs/promises';
await mkdir('map/fonts',{recursive:true});
for(const family of ['dm-sans','fraunces']){
  const dir='node_modules/@fontsource-variable/'+family;
  await copyFile(dir+'/files/'+family+'-latin-wght-normal.woff2','map/fonts/'+family+'.woff2');
  const license=await readFile(dir+'/LICENSE','utf8');
  await writeFile('map/fonts/'+family+'-LICENSE.txt',license.replace(/[ \t]+$/gm,''));
}
await copyFile('node_modules/three/LICENSE','map/THREE-LICENSE.txt');
// A returning class may have the old GLB, inventory or photographs
// cached when a new release arrives. Tie each URL to its own contents.
const digest=async path=>createHash('sha256').update(await readFile(path)).digest('hex').slice(0,12);
const versions={};
for(const folder of ['map/models','map/data','map/assets','map/views']){
  for(const file of (await readdir(folder)).sort()){
    if(!/\.(?:gz|webp|glb)$|^inventory\.json$/.test(file))continue;
    const path=folder+'/'+file;
    versions[path]=await digest(path);
  }
}
await build({define:{__MAP_REVS__:JSON.stringify(versions)},entryPoints:['map/src/boot.js'],bundle:true,minify:true,format:'esm',target:'es2020',
  outfile:'map/woodley.js',charset:'utf8',legalComments:'eof',logLevel:'info'});

const entry=await readFile('index.html','utf8');
for(const path of ['map/woodley.js','map/style.css'])versions[path]=await digest(path);
const next=entry.replace(/"\.\/(map\/(?:woodley\.js|style\.css|assets\/opening\.webp))(?:\?v=[a-f0-9]+)?"/g,
    (_,path)=>'"./'+path+'?v='+versions[path]+'"');
if(next!==entry)await writeFile('index.html',next);
