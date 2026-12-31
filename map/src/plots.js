// The street kit has mirrored entrances, or two entrances on a semi.
// Reuse the same positions for the path, gate opening and parked vehicle.
// Illustrative garden boundaries never take precedence over mapped roads.
import {stride} from './geo.js';
import {inside,intersects,openSpace} from './planting.js';

export function frontage(b){
  return b.ty==='pair'?[-.375,.375]:[b.variant%2?-.25:.25];
}
export function pathsFor(b,year){
  const width=Math.min(b.w*(b.ty==='pair'?.219:.44),2.78);
  return year<1956?Math.min(1.08,width):width;
}

const clearances=new WeakMap();
// Each house belongs to a single dated terrain. Only test the immediate
// garden at close zoom and keep the results when orbiting the view.
export function vacant(scene,b,i,x,y,angle,width,depth){
  let cache=clearances.get(b);
  if(!cache){cache=[];clearances.set(b,cache)}
  if(cache[i]!==undefined)return cache[i];
  const ux=Math.cos(angle),uy=Math.sin(angle),radius=depth*.5+.109;
  const last=Math.ceil(width/1.61);
  for(let k=0;k<=last;k++){
    const t=(k/last-.5)*width,e=x+ux*t,n=y+uy*t;
    const j=Math.floor((e+800)/stride),q=Math.floor((2000-n)/stride);
    const a=scene.grid[j+16*q];
    if(j<0||j>=16||!a||!openSpace(a,e,n,radius*.6))return cache[i]=false;
    for(const l of a.lines){
      if(l.flag!==1&&intersects(e,n,l.p,l.width*.5+radius))return cache[i]=false;
    }
    for(const r of a.areas){
      if((r.k==='lake'||r.k==='wet'||r.k==='parking'||r.k==='school'||r.k==='play'||r.k==='court')&&
        inside(e,n,r.p)&&!r.holes.some(h=>inside(e,n,h)))return cache[i]=false;
    }
  }
  return cache[i]=true;
}
