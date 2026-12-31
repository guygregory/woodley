// The sampled digital terrain is a record of the land, not the water
// surface. In particular, erasing modern roads and the railway from a
// grid put a succession of artificial hills *in* the pre-war river.
// The two dated routes share a gently descending, illustrative profile.
// Tie heights to D61 samples in clear water away from the bridge decks.
// In metres relative to 35 m. This is not a hydraulic or flood model.
export const earlier=[575,-812,556,-686,532,-554,544,-483,570,-441,594,-403,627,-359,662,-320,
  682,-300,725,-272,755,-245,782,-204,825,-148,854,-121,882,-103,931,-75,970,-55,1013.4,-45];
export function riverUnderBypass(p){
  // The simplified line passes very close to a support. Keep the
  // painted channel, bank vegetation and ground on the same centre line.
  const j=p.indexOf(688.8);
  return j<0?p:[...p.slice(0,j),636.094,-355.52,646.54,-340.63,
    678.547,-295.361,689.783,-285.8,...p.slice(j+2)];
}

const profiles=new WeakMap();
const cell=(e,n)=>Math.floor(e/64)*128+Math.floor(n/64);
const limit=x=>Math.max(0,Math.min(1,x));
function index(lines,old){
  const cells=new Map();
  function section(p,width,from,to){
    let length=0;
    for(let i=2;i<p.length;i+=2)length+=Math.hypot(p[i]-p[i-2],p[i+1]-p[i-1]);
    let along=0;
    for(let i=2;i<p.length;i+=2){
      const x=p[i-2],y=p[i-1],dx=p[i]-x,dy=p[i+1]-y;
      const d=Math.hypot(dx,dy);
      if(d<.01)continue;
      const dz=(to-from)/length;
      const step={x,y,ux:dx/d,uy:dy/d,d,half:width/2,level:from+dz*along,dz};
      const left=Math.floor((Math.min(x,p[i])-16)/64),right=Math.floor((Math.max(x,p[i])+16)/64);
      const south=Math.floor((Math.min(y,p[i+1])-16)/64),north=Math.floor((Math.max(y,p[i+1])+16)/64);
      for(let u=left;u<=right;u++)for(let v=south;v<=north;v++){
        const id=u*128+v;
        if(!cells.has(id))cells.set(id,[]);
        cells.get(id).push(step);
      }
      along+=d;
    }
  }
  const up=lines.find(l=>l[4]===552601634),down=lines.find(l=>l[4]===111507780);
  if(up)section(old?earlier:riverUnderBypass(up[5]),old?17:up[3],2.455,2.244);
  if(down)section(down[5],down[3],2.244,1.85);
  return function bank(e,n,terrain){
    const nearby=cells.get(cell(e,n));
    if(!nearby)return terrain;
    let closest=256,level,half;
    for(const part of nearby){
      const x=e-part.x,y=n-part.y,t=Math.max(0,Math.min(x*part.ux+y*part.uy,part.d));
      const q=x-t*part.ux,r=y-t*part.uy,d2=q*q+r*r;
      if(d2>=closest)continue;
      closest=d2;
      level=part.level+part.dz*t;
      half=part.half;
    }
    if(closest>=225)return terrain;
    const edge=Math.sqrt(closest)-half;
    if(edge<=.24)return level;
    // A short soft shelf gives the irregular marginal plants a footing.
    // Beyond that follow the estimated height only up to the field edge.
    const f=limit((edge-.24)*.214),join=f*f*(3-2*f);
    const toe=level+Math.min(.54,(edge-.24)*.21);
    return toe+(terrain-toe)*join;
  };
}
export function channel(lines,year){
  if(!lines)return null;
  if(!profiles.has(lines))profiles.set(lines,[index(lines,true),index(lines,false)]);
  return profiles.get(lines)[year<1974?0:1];
}
