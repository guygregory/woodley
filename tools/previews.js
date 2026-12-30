import {Town} from '../map/src/town.js';
import {project} from '../map/src/projection.js';
import {dataFiles} from '../map/src/geo.js';
import {asView,autoWeather,cameras} from '../map/src/collection.js';

// Only used by the local authoring script. No selections or classroom text.
const canvas=document.createElement('canvas');
async function start(){
  const data=await dataFiles();
  const town=await Town.create(canvas,data);
  window.presetNames=Object.keys(cameras);
  window.drawPreset=(id,w=640,h=390,left=0,bottom=0,custom=null)=>{
    const v=asView(custom||cameras[id]);
    town.change(v.year,autoWeather(id,v.year));
    v.level=town.basis.ground(v.x,v.y);
    town.draw(project(v,w,h,left,bottom));
    return canvas.toDataURL('image/webp',.91);
  };
}
start().catch(e=>{console.error(e);window.failed=true});
