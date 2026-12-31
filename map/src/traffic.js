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
