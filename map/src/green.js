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
// One shared path. Coordinates follow the bend on D77, checked against
// the lamp, opposite doorways and two trunks in the local view. All the
// shorter runs end on it. There is no second route parallel to the houses.
const spine=[[-5.91,15.74],[-1.6,15.44],[2.87,15.53],[7.6,18.22],[10.64,19.16],
  [15.94,19.16],[20.36,17.67],[25.64,12.81],[30.52,12.63]];
function join(u){
  const i=spine.findIndex(([x])=>x>=u);
  if(i===0)return spine[0];
  const [a,b]=spine[i-1],[c,d]=spine[i];
  return [u,b+(d-b)*(u-a)/(c-a)];
}

// The paths from paired doors merge before they reach the common path.
// At the western end the approach turns through the break in the wall.
const northPaths=[
  [[-6.9,21.63],[-5.91,19.52],join(-5.91)],
  [[-4.51,21.63],[-5.91,19.52],join(-5.91)],
  [[3.18,18.55],join(3.95)],
  [[5.38,26.14],[5.19,18.86],join(5.19)],
  [[12.78,25.62],join(12.78)]
];
const southPaths=[
  [[-9.1,12.19],[-5.91,12.19],join(-5.91)],
  [[-3.61,9.16],[-5.91,10.55],[-5.91,12.19],join(-5.91)],
  [[3.81,9.41],[5.18,11.41],join(4.79)],
  [[5.18,11.41],join(4.79)],
  [[14.51,14.14],join(14.61)],
  [[16.46,11.84],[14.51,14.14],join(14.61)]
];
// Replace two sampled canopy high points with explicit tree positions.
export const greenCrown=(x,y)=>(x===734.5&&y===126.5)||(x===714.5&&y===116.5);

function greenFronts(year,{A,P,T,edge}){
  const grow=.23+.77*ramp((year-1974)/46);
  // A spreading tree on the far side, a paler slender trunk on the near
  // side. Leave a clear walking width between their roots even at maturity.
  T(...greenPoint(9.62,22.57),12.3*grow,3.68*grow,5733,8);
  T(...greenPoint(12.55,17.22),10.81*grow,2.33*grow,5971,9);
  T(...greenPoint(-9.96,16.33),9.82*grow,4.39*grow,1946,7);
  P('PathLight',...greenPoint(-.04,14.49),angle+Math.PI,1);
  // The low wall runs alongside the western approach with a break to the lawn.
  for(const v of [8.54,10.63,13.75])P('GardenEdge',...greenPoint(-7.03,v),angle+Math.PI/2,1);
  edge([-8.61,13.11],[-8.61,19.96],2.03,'Hedge');
  edge([15.82,17.68],[20.02,16.32],.96,'Hedge');
  edge([20.02,16.32],[23.37,12.8],.96,'Hedge');
  const planting=(u,v,size,rot=0)=>P('GardenBorder',...greenPoint(u,v),angle+rot,size);
  for(const [x,y,size] of [[-7.52,15.97,1.91],[-7.92,16.7,1.87],[-6.96,17.9,1.24],[-3.78,17.79,2.75],
    [-3.61,13.28,1.08],[-2.89,13.28,.81],[1.42,16.93,1.67],[2.31,17.36,1.11],
    [.46,17.47,1.17],[.26,18.32,1.29],[1.57,18.27,1.37],[1.55,19.27,1.24],
    [.98,20.31,1.87],[1.73,21.23,1.07],[1.88,22.21,.96],[2.13,23.41,.81]])
    planting(x,y,size,x*4.87);
  // Show the present paved approach separately from the shared path.
  if(year>=2018){
    A('pave',path([[11.22,20.46],[18.38,20.46],[28.88,21.13],[27.12,25.63],
      [18.48,25.31],[18.48,30.62],[10.72,30.62],[10.72,26.54]]));
    for(const u of [11.42,14.3,16.63])P('GateBrick',...greenPoint(u,20.58),angle,1);
    edge([14.44,20.58],[16.49,20.58],.73,'Fence');
    P('Car',...greenPoint(16.96,22.84),angle-.07,.97,null,'#bbc3c4');
  }
}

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
  greenFronts(year,{A,P,T,edge});
  // Leave the street and the garage approach clear of the garden ends.
  // Split the two corners instead of drawing a hedge across the path.
  for(const [a,b] of [[[20.41,-15.83],[26.26,-15.83]],[[26.26,-15.83],[26.26,1.87]],
    [[26.26,1.87],[24.3,10.98]],[[19.14,24.61],[19.14,48.71]]])edge(a,b,1.13,'Hedge');
  walk([[25.64,12.81],[27.65,2.23],[27.65,-6.2],[27.65,-16.9],[23.35,-18.74]],1.31);
  for(const north of [false,true]){
    const key=north?'NorthTerrace':'SouthTerrace';
    const sign=north?-1:1, back=north?48.71:-15.83;
    const blocks=plan.groups[key].plots;
    let index=0;
    for(const [a,b,,level,,w,d,,count] of blocks){
      const step=w/count,front=b+sign*d/2,rear=b-sign*d/2;
      for(let i=0;i<count;i++,index++){
        const left=a-w/2+i*step,mid=left+step/2;
        const extension=active.find(([u,v,,,type])=>type==='front'&&Math.abs(u-mid)<.17&&Math.abs(v-front)<2);
        const deep=extension?.[6]||0;
        const flip=north&&count===2;
        const hand=(north?i:count-i-1)%2?sign:-sign;
        const side=extension?([0,2,3].includes(extension[8])?-sign:sign):flip?-hand:hand;
        const door=mid+side*1.346;
        // The present-day photograph establishes colours, not installation
        // dates. Use the actual wall plane of each entrance on the green.
        if(year===2027&&!north){
          if(extension?.[8]===2){
            const [u,v,,z,,,depth]=extension;
            P('RedEntry',...greenPoint(u-1.35,v+depth/2),angle+Math.PI,1,z);
          }else if(index===2){
            P('CharcoalEntry',...greenPoint(door,front),angle+Math.PI,1,level);
          }
        }
        const approach=[door,front+(deep+.12)*sign];
        const routes=north?northPaths:southPaths;
        const run=!north&&index===0&&!extension?
          [[-5.91,12.19],join(-5.91)]:routes[index];
        const p=path([approach,...run]);
        L(!north&&index===3&&extension?'brickPath':'doorPath',.94,p);
        const planting=2*mid-door;
        for(const shift of [-.36,.44])
          P('GardenBorder',...greenPoint(planting+shift,front+sign*(deep+.986)),angle,.67);
        // Rear plot lines belong on the outside of the two rows.
        edge([left,rear],[left,back],1.54);
        edge([left,back],[left+step,back],1.48,index%3===1?'Hedge':'Fence');
        A('patio',rect(left+.09,Math.min(rear,rear-sign*2.79),left+step-.09,Math.max(rear,rear-sign*2.79)));
        if(index%2===0)T(...greenPoint(mid-1,back+sign*1.95),3.34,1.34,5634+index+(north?43:0));
      }
    }
  }
  // Paint the continuous surface over the ends of the little paths.
  L('greenPath',1.45,path(spine));
  for(const [x,y,h,r] of [[1.16,45.26,4.3,1.65],[21.4,43.7,4.96,1.53]])T(...greenPoint(x,y),h,r,Math.round(518+x*88));
}
