import {Town} from './town.js';
import {project} from './projection.js';

// Hitting the same stop twice should cost just a bitmap copy. The page
// requests at most one unavailable frame, so gestures never queue a film.
let town,canvas;
async function initialise(data,base){
  canvas=new OffscreenCanvas(16,16);
  let gl=canvas.getContext('webgl2',{alpha:true,antialias:true,preserveDrawingBuffer:false,powerPreference:'high-performance'});
  if(!gl)throw new Error('No worker WebGL2 surface');
  const info=gl.getExtension('WEBGL_debug_renderer_info');
  // Decide quality locally. No identifying renderer strings leave the worker.
  const low=info&&/swiftshader|llvmpipe|software|softpipe/i.test(gl.getParameter(info.UNMASKED_RENDERER_WEBGL));
  if(low){
    gl.getExtension('WEBGL_lose_context')?.loseContext();
    canvas=new OffscreenCanvas(16,16);
    gl=canvas.getContext('webgl2',{alpha:true,antialias:false,preserveDrawingBuffer:false});
    if(!gl)throw new Error('No compatible software surface');
  }
  town=await Town.create(canvas,data,{base,low});
  canvas.addEventListener('webglcontextlost',()=>self.postMessage({kind:'lost'}));
  self.postMessage({kind:'ready'});
}
self.onmessage=async ({data:job})=>{
  try{
    if(job.kind==='init'){
      await initialise(job.data,job.base);return;
    }
    const {v,w,h,left,bottom,weather,key,dpr}=job;
    town.dpr=dpr;
    town.change(v.year,weather);
    town.draw(project(v,w,h,left,bottom));
    const frame=canvas.transferToImageBitmap();
    self.postMessage({kind:'frame',frame,key,stats:town.stats},[frame]);
  }catch(e){self.postMessage({kind:'error',reason:String(e?.message||e)})}
};
