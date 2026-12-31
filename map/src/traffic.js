// The same stretch of road may be split across several independent ways.
// Test actual oriented envelopes, allowing parallel rows of parked cars and
// different heights on a flyover. Use the high-detail dimensions even in
// the overview so a zoom never introduces an overlapping car.
const models=/^(Car|Estate|Motor|Saloon|Tourer)(Detail)?$/;
const buses=new Set(['Goldline','TownBus','LoddonBus']);
const index=(x,y)=>x*2048+y;
export function clearTraffic(dimensions){
  const occupied=new Map();
  return (model,x,y,z,a,sx,sy)=>{
    const m=models.exec(model);
    if(!m&&!buses.has(model))return true;
    const [w,d]=dimensions[m?m[1]+'Detail':model];
    const u=Math.cos(a),v=Math.sin(a);
    const l=w*.5*sx+.047,r=d*.5*sy+.027;
    const i=Math.floor(x/14),j=Math.floor(y/14);
    for(let q=i-1;q<=i+1;q++)for(let t=j-1;t<=j+1;t++){
      const cell=occupied.get(index(q,t));
      if(!cell)continue;
      for(const b of cell){
        if(Math.abs(z-b.z)>1.98)continue;
        const e=b.x-x,n=b.y-y;
        const c=Math.abs(u*b.u+v*b.v),s=Math.abs(u*b.v-v*b.u);
        if(Math.abs(e*u+n*v)>=l+c*b.l+s*b.r||Math.abs(n*u-e*v)>=r+s*b.l+c*b.r)continue;
        if(Math.abs(e*b.u+n*b.v)>=b.l+c*l+s*r||Math.abs(n*b.u-e*b.v)>=b.r+s*l+c*r)continue;
        return false;
      }
    }
    const k=index(i,j);
    if(!occupied.has(k))occupied.set(k,[]);
    occupied.get(k).push({x,y,z,u,v,l,r});
    return true;
  };
}

// Axle offsets and half tracks in metres, from tools/blender/vehicles.py.
// Local +X is the bonnet and +Y the passenger side in Blender.
const wheels={
  Saloon:[1.429,-1.429,.751],Car:[1.243,-1.243,.786],
  Estate:[1.492,-1.492,.801],Tourer:[1.527,-1.527,.825],Motor:[1.403,-1.299,.806]
};
// Terrain faces follow the NW/SW/NE and NE/SW/SE diagonals. A bilinear
// height or a centre sample can leave a tyre suspended on a gradient.
export function roadLevel(g,x,y){
  if(Math.abs(x-562.464)<13&&Math.abs(y+341.064)<16)return g(x,y);
  const a=Math.floor(x*.32)*3.125,b=Math.ceil(y*.32)*3.125;
  let u=(x-a)*.32,v=(b-y)*.32;
  const ne=g(a+3.125,b),sw=g(a,b-3.125);
  if(u+v<=1)return ne*u+sw*v+g(a,b)*(1-u-v);
  return ne*(1-v)+sw*(1-u)+g(a+3.125,b-3.125)*(u+v-1);
}
export function suspension(key,x,y,a,w,d,g){
  const [front,rear,track]=wheels[key.replace(/Detail$/,'')];
  const c=Math.cos(a),s=Math.sin(a);
  const tyre=(l,r)=>roadLevel(g,x+l*w*c-r*d*s,y+l*w*s+r*d*c);
  const fl=tyre(front,track),fr=tyre(front,-track),rl=tyre(rear,track),rr=tyre(rear,-track);
  const grade=(fl+fr-rl-rr)/(2*(front-rear)*w);
  const cross=(fl+rl-fr-rr)/(4*track*d);
  // Omit invented traffic straddling a step, river bank or cutting.
  if(Math.abs(grade)>.19||Math.abs(cross)>.141||Math.abs(fl-fr-rl+rr)>.29)return null;
  return {z:(fl+fr+rl+rr)*.25-grade*(front+rear)*.5*w-.005,
    pitch:Math.atan(grade),roll:Math.atan(cross/Math.hypot(1,grade))};
}
