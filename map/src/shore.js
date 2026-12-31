// A shared set of margins for the ground paint and close-up 3D details.
// Use metre offsets from the actual channel of each period. Never seed a
// plant from a calendar year, a tile number or the order of scene creation.
import {atGrid,rng,stride} from './geo.js';
import {intersects,openSpace,inside} from './planting.js';

const colours=['#716447','#76664d','#958163','#a08d72','#978760','#786d50','#767746','#898856'];
const grasses=['#657445','#7b8740','#7f9354','#697d47','#969c59','#829353','#617846'];
const margins=new WeakMap();

function trace(line){
  if(margins.has(line))return margins.get(line);
  const segments=[],{p,width}=line,half=width*.5;
  const river=line.k==='river',scale=river?1:.562;
  for(let i=2;i<p.length;i+=2){
    const x=p[i-2],y=p[i-1],dx=p[i]-x,dy=p[i+1]-y,len=Math.hypot(dx,dy);
    const u=dx/len,v=dy/len;
    if(len<.135)continue;
    const items=[],n=Math.ceil(len/(scale*.638));
    const segment={x:x+dx*.5,y:y+dy*.5,r:len*.5+half+3,items};
    segments.push(segment);
    for(const sign of [-1,1]){
      const angle=Math.atan2(dy,dx)+(sign===1?0:Math.PI);
      const random=rng(atGrid(x,y,sign>0?727:5179));
      let amount=.28;
      for(let j=0;j<n;j++){
        const t=(j+.497)/n;
        const m=x+t*dx,north=y+t*dy;
        const a=m-sign*v*half,b=north+sign*u*half;
        amount=amount*.7+random()*.3;
        const bank=scale*(amount*1.44-.75);
        const px=a-v*sign*bank,py=b+u*sign*bank;
        // A sharp inside bend and the outer return of the same bend may
        // meet. Do not cross the channel itself with gravel or stems.
        if(intersects(a,b,p,half-scale*.35))continue;
        const span=(.41+random()*.391)*scale;
        const offset=(.34+random()*.94)*scale;
        const light=colours[Math.floor(random()*colours.length)];
        const grass=grasses[Math.floor(random()*grasses.length)];
        const chance=random(),size=(river?.563:.325)+random()*(river?.53:.37);
        const type=chance<.046?'RiverRush':chance<.107?'RiverShingle':chance<.291?'RiverSedge':null;
        const up=type==='RiverSedge'?.36:type==='RiverRush'?-.151:.064;
        items.push({x:px,y:py,r:span,light,grass,angle,
          a:px-sign*v*offset,b:py+sign*u*offset,
          e:px-sign*v*up,n:py+sign*u*up,type,size});
      }
    }
  }
  margins.set(line,segments);
  return segments;
}

export function soften(c,line,tile){
  const xe=tile.e+100,yn=tile.n-100;
  for(const s of trace(line)){
    if(Math.abs(xe-s.x)>s.r+100||Math.abs(yn-s.y)>s.r+100)continue;
    for(const v of s.items){
      if(Math.abs(xe-v.x)>104||Math.abs(yn-v.y)>104)continue;
      c.fillStyle=v.light;c.beginPath();c.arc(v.x,v.y,v.r,0,Math.PI*2);c.fill();
      c.fillStyle=v.grass;c.beginPath();c.arc(v.a,v.b,v.r*1.555,0,Math.PI*2);c.fill();
    }
  }
}

const clear=new WeakMap();
function available(scene,line,v){
  if(clear.has(v))return clear.get(v);
  const {e,n}=v;
  const i=Math.floor((e+800)/stride),j=Math.floor((2000-n)/stride),t=scene.grid[i+j*16];
  if(!t||i<0||i>15)return false;
  let yes=true;
  // Preserve the landing, garden, footbridges, arch faces and piers.
  if(e>526&&e<578&&n> -492&&n< -419){
    const s=(n+473)*.84805+(e-552)*.52992;
    if(s> -15&&s<12||e<543+(n+468)*.779&&n> -469)yes=false;
  }
  if(e>607&&e<652&&Math.abs(n+359.26+.253*(e-626.8))<7)yes=false;
  if(yes&&!openSpace(t,e,n,.57))yes=false;
  if(yes)for(const l of t.lines){
    if(l===line||l.flag===1&&l.k!=='path')continue;
    if(intersects(e,n,l.p,l.width*.5+.596)){yes=false;break}
  }
  if(yes&&t.areas.some(a=>['parking','asphalt','court','play'].includes(a.k)&&inside(e,n,a.p)))yes=false;
  clear.set(v,yes);
  return yes;
}

export function margins3D(scene,frame,add){
  if(frame.px<1.39||frame.fast)return;
  for(const line of scene.lines){
    if(line.k!=='river'&&line.k!=='stream')continue;
    for(const s of trace(line)){
      if(!frame.visible(s.x,s.y,3.4,s.r+6))continue;
      for(const v of s.items){
        if(!v.type||v.type==='RiverShingle'&&frame.px<3.45)continue;
        const {e,n,angle,size}=v;
        if(!frame.visible(e,n,3.4,9)||!available(scene,line,v))continue;
        // Ground in a Blender scene uses Z in metres. The shared layout
        // transforms it onto the renderer’s vertical axis.
        const z=scene.ground(e,n);
        add(v.type,e,n,z,angle,size,size,size);
      }
    }
  }
}
