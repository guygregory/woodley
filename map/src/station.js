// Grid, train and station use a single gently curving alignment. Measured
// OSM traces of the two running lines have very different sample points.
// Interpolating them independently narrows the gap at the platforms.
import line from '../data/station.json' with {type:'json'};
const [east,north,heading]=line.origin,angle=heading*Math.PI/180;
const c=Math.cos(angle),s=Math.sin(angle),points=line.alignment;
const pos=(x,y)=>[east+c*x-s*y,north+s*x+c*y];
const road=p=>p.flatMap(([x,y])=>pos(x,y));
const clamp=u=>Math.min(1,Math.max(0,u));

export const platforms=[];
for(let i=1;i<points.length;i++){
  const [x,y,z]=points[i-1],[u,v,h]=points[i],a=Math.atan2(v-y,u-x);
  if(x< -87||x>80)continue;
  for(const side of [1,-1]){
    const dx=Math.min(side>0?80.3:77.7,u)-x;
    if(dx<=0)continue;
    platforms.push([x+.5*dx,y+.5*dx*Math.tan(a)+side*(line.edge+.5*line.width),dx,
      line.width,Math.max(z,h)-8.7+2.69,a*180/Math.PI]);
  }
}

export function stationRail(d,side){
  let j=1;
  while(j<points.length-1&&d>points[j][0])j++;
  const [x,y,z]=points[j-1],[u,v,h]=points[j],q=(d-x)/(u-x);
  const [e,n]=pos(d,y+(v-y)*q+side*line.spacing*.5);
  return [e,n,z+q*(h-z),angle+Math.atan2(v-y,u-x)];
}

export function stationLine(i,k,p,Y,L){
  if(k==='rail'&&Y>=1849){
    const side= i===234920761||i===234920760||i===234920762?1:
      i===234920773||i===56693999||i===56694069?-1:0;
    if(!side)return false;
    const q=points.map(([x,y])=>pos(x,y+side*line.spacing*.5));
    const draw=(pts,flag=0)=>L('rail',3.65,side===1?pts.flat():pts.reverse().flat(),flag,i);
    if(i===234920761||i===234920773){
      const west=side===1?p.slice(0,4):[p.at(-2),p.at(-1),p.at(-4),p.at(-3)];
      draw([[west[0],west[1]],[west[2],west[3]],...q.slice(0,-1)]);
    }else if(i===56693999||i===234920760)draw(q.slice(-2),1);
    else{
      const east=side===1?p.slice(2):[p.at(-4),p.at(-3),p.at(-6),p.at(-5),p[0],p[1]];
      draw([q.at(-1),[east[0],east[1]],[east[2],east[3]],[east[4],east[5]]]);
    }
    return true;
  }
  if(k==='path'&&[368314776,368314777,368314778,56694002].includes(i))return true;
  if(Y===1986&&[32555244,32555245,32555246,574179450,574179454,574179459,574179461,574183143].includes(i)){
    L(k,k==='street'?5:1.45,p,0,i);
    return true;
  }
  return false;
}

export function stationGrade(e,n,z,Y){
  const X=e-1189.92,N=n+590.84;
  // The interpolated 3.125 m grid almost closes the small brick arch.
  // Keep the farm lane open, with gently sloping approaches at each end.
  const d=Math.abs(X*.99928-N*.03805);
  if(d<6.95){
    const weight=clamp((6.95-d)*.33)*clamp((23.3-Math.abs(N))*.17);
    z+=(4.076-.004*N-z)*weight;
  }
  if(Y<1986)return z;
  const x=c*(e-east)+s*(n-north),y=c*(n-north)-s*(e-east);
  const blend=(l,r,b,t,w,h)=>{
    const f=clamp(Math.min(x-l,r-x,y-b,t-y)/w);
    z+=(h-z)*f;
  };
  blend(69,106,9.56,33,3.28,4.231);
  blend(77.5,118,-22,-9.025,3.01,4.555-.018*(x-83));
  return z;
}

export function stationAccess(Y,{A,L,P,T,boundary}){
  if(Y<1849)return;
  if(Y<1986){
    L('track',3.02,[1187,-652,1189,-613,1189.44,-604,1190.6,-576,1193.2,-554,1196.5,-503]);
    return;
  }
  L('path',1.653,[1188,-618.2,1190.44,-604,1191.6,-576,1194.4,-569.2,1197.3,-504.8]);
  L('walk',1.825,[...pos(83.48,-12.66),1181.8,-601.86,1188.3,-602.8,1189.5,-576.77,1187.4,-569.67,...pos(85.43,12.35)]);
  L('walk',2.351,road([[85.43,12.35],[85.4,17.7]]));
  A('pave',road([[74,13.4],[100,13.12],[100,30],[85,30],[74,28]]));
  A('garden',road([[52,20.11],[71,20.64],[74.1,24.16],[64,24.3],[58,30.68],[50,34.5]]));
  for(const [x,y] of [[73.14,13.65],[95.14,9.49]])T(...pos(x,y),5.82,2.4,23985+x);
  if(Y<2015){
    A('parking',road([[8,22],[46,20.72],[58,30],[56,52],[13,52]]));
    L('service',4.51,road([[54,38.73],[42,38.5],[20,39.1]]));
  }
}
