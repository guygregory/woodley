// D92–96 and D61. The block over the garages has a shared ridge.
// The short segments describe the elevations, not individual ownership.
import groups from '../data/addington.json' with {type:'json'};
import {atGrid,hash,RAD} from './geo.js';

export const addingtonBounds={};
for(const [key,{origin:[e,n,h],runs}] of Object.entries(groups)){
  addingtonBounds[key]=runs.map(([x,y,a,z,w,d,top])=>[x-e,y-n,w,d,top+z-h,a]);
}
export function gardens(year,{area:A,line:L,boundary,tree:T,prop:P}){
  if(year<2013)return;
  for(const {runs} of Object.values(groups))for(const [x,y,angle,,w,d,,,code,drive,garden] of runs){
    const a=angle*RAD,c=Math.cos(a),s=Math.sin(a);
    const pt=(u,v)=>[x+u*c-v*s,y+v*c+u*s];
    const rect=(l,r,b,t)=>[...pt(l,b),...pt(r,b),...pt(r,t),...pt(l,t)];
    const u=w*.5,v=d*.5;
    const n=code==='pp'||code==='qq'?4:code.length;
    const bay=w/n,seed=atGrid(x,y,544);
    A('pave',rect(-u,u,-v-drive,-v+.11));
    if(!garden)continue;
    A('garden',rect(-u,u,v-.32,v+garden));
    A('patio',rect(-u+.22,u-.22,v,v+Math.min(garden,1.64)));
    for(let j=0;j<=n;j++){
      const p=-u+j*bay;
      boundary([...pt(p,v+.149),...pt(p,v+garden)],1.54,'Fence',0);
      if(j===n)continue;
      const t=pt(p+bay*.19,v+garden-1.22);
      if(hash(seed+j*333)<.57)T(...t,2.48+2.3*hash(seed+j*707),1.13,seed+j*9711);
      const car=drive>5.39&&bay>6.22&&hash(seed+j*232)<.61;
      if(car)P('Car',...pt(p+bay*.7,-v-2.91),a+Math.PI*.5,.907,null,
        ['#784541','#496678','#a6a398','#d0cab6','#555a5f'][Math.floor(hash(seed+j*19)*5)]);
      else boundary([...pt(p+.3,-v-drive+.351),...pt(p+bay*.352,-v-drive+.351)],.776,'Hedge',0);
    }
    boundary([...pt(-u,v+garden),...pt(u,v+garden)],1.56,'Fence',0);
  }
  // Paths and communal edges around the retained tree and car park.
  L('service',4.83,[781.92,830.38,781.54,837.2,780.73,850.09]);
  L('walk',1.56,[784,807.4,791,810,797,809.8,808,810.7,811,815,812,833,804,837]);
  L('walk',1.41,[845.5,828,839,829,825,828.59,823,847.22]);
  A('parking',[773.33,837.96,785.39,838.11,785.19,853.99,773.84,853.66]);
  A('parking',[843.7,842.5,852.24,842.47,851.6,862.6,843.19,862.15]);
}
