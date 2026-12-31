// Western court and green, distinct from the 1967 lock-ups on the east.
// All rows use the original survey frame, including the Blender exporter.
// Plot columns: u, v, front rotation (degrees), level, type, width, depth,
// height and variant/bay count. Local -Y faces the front of a building.
import plan from '../data/rivermead-green.json' with {type:'json'};
const [x0,y0,deg]=plan.datum,angle=deg*Math.PI/180,c=Math.cos(angle),s=Math.sin(angle);
export const greenPoint=(u,v)=>[x0+c*u-s*v,y0+s*u+c*v];
export const greenBounds={};
export const greenDivisions={};
for(const [key,{origin:[a,b,z],plots}] of Object.entries(plan.groups)){
  greenBounds[key]=plots.map(([u,v,rot,base,,w,d,h])=>[u-a,v-b,w,d,h+base-z,rot]);
  if(['homes','lockups'].includes(plots[0][4]))greenDivisions[key]=plots.map(p=>p[8]);
}

// Blend towards the surveyed thresholds over the last few metres of
// lawn. Keep the existing road levels, including the turning head.
const ramp=t=>Math.max(0,Math.min(1,t));
export function greenLevel(x,y,z){
  const u=c*(x-x0)+s*(y-y0),v=c*(y-y0)-s*(x-x0);
  if(v>44){
    const court=ramp((14-Math.abs(u-4))/4)*ramp((15.5-Math.abs(v-56.6))/5);
    return z+(10.712-.009*(u-3.9)-z)*court;
  }
  for(const key of ['SouthTerrace','NorthTerrace']){
    for(const [a,b,,base,,w,d] of plan.groups[key].plots){
      const right=a+w/2+(a>6?4.5:0);
      const weight=ramp((u-a+w/2+2.6)/3.4)*ramp((right+2.6-u)/3.4)*ramp((d/2+5-Math.abs(v-b))/4);
      z+=(base-.045-z)*weight;
    }
  }
  return z;
}

const path=points=>points.flatMap(([x,y])=>greenPoint(x,y));
const rect=(l,b,r,t)=>path([[l,b],[r,b],[r,t],[l,t]]);
export function common(year,{area:A,line:L,boundary,prop:P,tree:T,sites}){
  if(year<1974)return;
  const edge=(a,b,h=1.36,style='Fence')=>boundary(path([a,b]),h,style,0);
  const walk=(pts,width=1.19)=>L('walk',width,path(pts));
  const active=sites.flatMap(site=>plan.groups[site.model]?.plots||[]);
  // The D77 court flares into the hammerhead at its north end. The
  // small island lies between the two entries, clear of both door lines.
  A('garageApron',path([[.82,49.13],[7.49,49.13],[7.49,62.36],[10.64,65.98],
    [14,68.5],[14,73.59],[6.54,73.59],[.82,72.04]]));

  A('pave',path([[7.46,62.48],[12.67,62.48],[13.35,63.45],[13.35,67.34],[11.41,67.53],[8.83,66.43]]));
  A('garden',path([[7.98,62.98],[12.35,62.98],[12.85,63.78],[12.85,66.4],[11.4,66.79],[9.38,65.94]]));
  for(const [a,b] of [[-4.94,49.06],[-4.94,65.96],[13.48,49.04],[13.48,62.26]])
    P('GardenBorder',...greenPoint(a,b),angle,.77);
  edge([-5.09,48.71],[-5.09,69.85],1.48,'Hedge');
  edge([13.62,48.65],[13.62,62.21],1.18,'Hedge');
  edge([-5.09,69.85],[.27,69.85],1.3);
  // D66, D67 and D77 show the lower doors face *north*, across the
  // open green. The shared footpath is approached from the street end.
  A('turf',rect(-11.45,-16.02,20.91,48.71));
  A('grass',rect(-10.62,11.87,21.5,21.61));
  walk([[-10.61,11.81],[20.62,11.81],[25.64,12.81],[34.12,12.56]],1.39);
  walk([[-10.61,21.59],[20.62,21.59],[25.64,12.81]],1.32);
  walk([[-10.61,11.81],[-10.61,21.59]]);
  walk([[20.62,11.81],[20.62,21.59]]);
  // Leave the street and the garage approach clear of the garden ends.
  // Split the two corners instead of drawing a hedge across the path.
  for(const [a,b] of [[[20.41,-15.83],[26.26,-15.83]],[[26.26,-15.83],[26.26,1.87]],
    [[26.26,1.87],[24.3,10.98]],[[19.14,24.61],[19.14,48.71]]])edge(a,b,1.13,'Hedge');
  walk([[25.64,12.81],[27.65,2.23],[27.65,-6.2],[27.65,-16.9],[23.35,-18.74]],1.31);
  for(const north of [false,true]){
    const key=north?'NorthTerrace':'SouthTerrace';
    const sign=north?-1:1, lane=north?21.59:11.81,back=north?48.71:-15.83;
    const blocks=plan.groups[key].plots;
    let index=0;
    for(const [a,b,,,,w,d,,count] of blocks){
      const step=w/count,front=b+sign*d/2,rear=b-sign*d/2;
      for(let i=0;i<count;i++,index++){
        const left=a-w/2+i*step,mid=left+step/2;
        const extension=active.find(([u,v,,,type])=>type==='front'&&Math.abs(u-mid)<.17&&Math.abs(v-front)<2);
        const deep=extension?.[6]||0;
        const side=extension?([0,2,3].includes(extension[8])?-sign:sign):((north?i:count-i-1)%2?sign:-sign);
        const door=mid+side*1.346;
        walk([[door,front+(deep+.12)*sign],[door,lane]],1.05);
        const planting=2*mid-door;
        for(const shift of [-.36,.44])
          P('GardenBorder',...greenPoint(planting+shift,front+sign*(deep+.986)),angle,.67);
        if(Math.abs(front-lane)>deep+3.2)
          edge([left+.125,front+sign*.18],[left+.125,lane-sign*1.32],.65,'Hedge');
        // Rear plot lines belong on the outside of the two rows.
        edge([left,rear],[left,back],1.54);
        edge([left,back],[left+step,back],1.48,index%3===1?'Hedge':'Fence');
        A('patio',rect(left+.09,Math.min(rear,rear-sign*2.79),left+step-.09,Math.max(rear,rear-sign*2.79)));
        if(index%2===0)T(...greenPoint(mid-1,back+sign*1.95),3.34,1.34,5634+index+(north?43:0));
      }
    }
  }
  for(const [x,y,h,r] of [[-8.42,15.27,5.09,1.95],[-4.85,17.03,3.3,1.24],[14.48,15.76,5.02,1.85],
    [1.16,45.26,4.3,1.65],[21.4,43.7,4.96,1.53]])T(...greenPoint(x,y),h,r,Math.round(518+x*88));
}
