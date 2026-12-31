// Railway profile in local metres. Sampled on the embankment on both
// sides of the apparent gaps in the 1 m ground model. The ground under
// the bridges is very different from the elevation of the track.
const section=[
  [-800,-71,20.87],[-735,-92,20.5],[-672,-110,20.05],[-615,-125,19.73],
  [-554,-140,19.39],[-504,-150,19.1],[-295,-184,17.7],[0,-236,16],
  [310,-290,13.98],[422,-309.6,13.19],[495,-324.1,12.51],[549,-337.5,12.03],
  [575,-344.3,11.8],[612,-355,11.52],[634,-361.4,11.41],[656,-367.5,11.24],
  [781,-405,10.49],[843,-426.5,10.23],[913,-454.1,9.8],[996,-491,9.24],
  [1068,-524.6,8.8],[1156,-571.9,8.44],[1201,-597,8.48],[1268,-638.6,8.54],
  [1324,-674,8.74],[1687,-922,9.79],[1698,-930,9.84],[2092,-1200,10.9]
];
function part(x){
  let start=0,end=section.length-1;
  while(end-start>1){
    const mid=(start+end)>>1;
    if(section[mid][0]<=x)start=mid;else end=mid;
  }
  return start;
}
function value(x,k,i){
  const a=section[i],b=section[i+1];
  return a[k]+(x-a[0])*(b[k]-a[k])/(b[0]-a[0]);
}
export function railBed(x){return value(x,2,part(x))}
export function gradeTerrain(x,y,z){
  if(y>-56||x>2095)return z;
  const i=part(x),d=Math.abs(y-value(x,1,i));
  if(d>11)return z;
  // Shave off local terrain spikes without filling in underpasses.
  const limit=value(x,2,i)-.22;
  return z>limit?z-(z-limit)*Math.min(1,(11-d)/4):z;
}

export function track(f,line,g,view,year){
  const p=line.p;
  const bridge=line.flag===1;
  const roadSpan=bridge&&(line.i===234920758||line.i===234920768);
  const brick=line.i===72625082||line.i===234920759||line.i===56693999||line.i===234920760||line.i===234920769||line.i===234920775;
  for(let j=2;j<p.length;j+=2){
    const x=p[j-2],y=p[j-1],dx=p[j]-x,dy=p[j+1]-y,len=Math.hypot(dx,dy);
    if(len<.02||!view.visible(x+dx/2,y+dy/2,14,len*.51+16))continue;
    const u=dx/len,v=dy/len;
    const pt=(d,b,z)=>[x-800+d*u+b*v,railBed(x+d*u)+z,400-y-d*v+b*u];
    const slab=(start,end,l,r,z,h,tint)=>f.quad(pt(start,l,z),pt(end,l,z),pt(end,r,h),pt(start,r,h),tint);
    const pieces=Math.ceil(len/8);
    for(let k=0;k<pieces;k++){
      const a=k*len/pieces-.13,b=(k+1)*len/pieces+.13;
      // The outer arches and splayed wing walls extend past the OSM
      // bridge tag on the western approach. Leave the barrels open.
      const aboveArch=brick||(!bridge&&x+u*(a+b)/2>594&&x+u*(a+b)/2<656);
      const base=bridge&&!brick&&!roadSpan?-.91:-.43;
      slab(a,b,2.04,-2.04,0,0,0x6b5b50);
      for(const s of [-1,1]){
        slab(a,b,s*2.04,s*2.04,0,base,0x655347);
        if(bridge&&!brick&&!roadSpan){
          slab(a,b,2.08*s,2.08*s,base,.37,0x8d6654);
          slab(a,b,2.08*s,2.08*s,.59,.67,0x6b5f50);
        }else if(!bridge&&!aboveArch){
          // Where a laser return falls away before a bridge end, carry
          // the bank all the way to the abutment. Trim to the low ground.
          const toe=d=>{
            const q=pt(d,2.04*s,base);
            const ground=g(q[0]+800,400-q[2]);
            const t=pt(d,s*(2.05+Math.max(0,Math.min(3.4,(q[1]-ground)*.72))),-.38);
            t[1]=Math.min(ground-1.05,g(t[0]+800,400-t[2])-.76,t[1]);
            return t;
          };
          f.quad(pt(a,s*2.04,base),pt(b,s*2.04,base),toe(b),toe(a),0x899151);
        }
      }
      if(bridge&&!brick&&!roadSpan)slab(a,b,-2.08,2.08,base,base,0x5e5349);
      if(!bridge&&!aboveArch&&(k===0||k===pieces-1)){
        for(const end of [a,b]){
          const floor=Math.min(g(x+u*end,y+v*end)-.67,railBed(x+u*end)-.81);
          const bl=pt(end,-2.2,base),br=pt(end,2.2,base);
          bl[1]=br[1]=floor;
          f.quad(pt(end,-2.15,base),pt(end,2.15,base),br,bl,0x8c5341);
        }
      }
      for(const s of [-1,1]){
        slab(a,b,.80*s,.71*s,.154,.154,0xc0b9a9);
        slab(a,b,.77*s,.77*s,.039,.153,0x844c35);
      }
      if(year>=1939){
        // A conductor rail beside each running pair after electrification.
        // Generalise the side, ramps and interruptions at broad scale.
        slab(a,b,1.164,1.034,.232,.232,0x8d8a80);
        slab(a,b,1.099,1.099,.074,.231,0x49382e);
        if(view.px>2.5&&!view.fast){
          for(let t=a+.21;t<b-.09;t+=2.84){
            slab(t,t+.14,1.211,.987,.125,.125,0xb4ac96);
            slab(t,t+.14,1.165,1.165,.058,.127,0x8a7d67);
          }
        }
      }
      if(view.px>1.12&&!view.fast&&view.visible(x+u*a,y+v*a,14,18)){
        for(let t=a+.16;t<b-.18;t+=.71)slab(t,t+.24,1.29,-1.29,.065,.065,0x46382e);
      }
    }
  }
}
