import {elevated,motorway} from './viaduct.js';
import * as T from 'three';
import {linesOfTowers} from './electricity.js';
import {track} from './rail.js';
import {hash,mix,clamp} from './geo.js';

class Faces {
  constructor(){this.vertices=[];this.colors=[];this.color=new T.Color()}
  tri(a,b,c,tint){
    this.vertices.push(...a,...b,...c);
    this.color.set(tint);
    for(let j=0;j<3;j++)this.colors.push(this.color.r,this.color.g,this.color.b);
  }
  quad(a,b,c,d,col){this.tri(a,b,c,col);this.tri(a,c,d,col)}
  end(){
    const g=new T.BufferGeometry();
    g.setAttribute('position',new T.Float32BufferAttribute(this.vertices,3));
    g.setAttribute('color',new T.Float32BufferAttribute(this.colors,3));
    g.computeVertexNormals();g.computeBoundingSphere();return g;
  }
}
const wallColors=[0xb57c58,0xa69a85,0xa46d4e,0xd4c9af,0xc0aa88,0xaf9175];
const roofColors=[0x896651,0x86847a,0x6e706e,0x828382,0x785d4d];
function block(f,{foot:p,h,x,y,seed},base,detail){
  const points=[];
  for(let i=0;i<p.length-2;i+=2)points.push(new T.Vector2(p[i],p[i+1]));
  if(points.length<3)return;
  const triangles=T.ShapeUtils.triangulateShape(points,[]),z=base+h;
  const roof=roofColors[Math.floor(hash(13*seed)*roofColors.length)];
  const wall=wallColors[Math.floor(hash(seed)*wallColors.length)];
  const modern=y< -300&&x>802;
  const cw=T.ShapeUtils.isClockWise(points);
  const vec=(i,b)=>[points[i].x-800,b,400-points[i].y];
  for(const [a,b,c] of triangles)f.tri(vec(a,z),vec(b,z),vec(c,z),roof);
  for(let j=0;j<points.length;j++){
    const k=(j+1)%points.length;
    const a=cw?k:j,b=cw?j:k;
    f.quad(vec(a,base-1.58),vec(b,base-1.58),vec(b,z),vec(a,z),wall);
    const u=points[b].x-points[a].x,v=points[b].y-points[a].y;
    const len=Math.hypot(u,v);
    if(!detail||len<3.8)continue;
    const at=(t,h,r=.033)=>[points[a].x-800+(u*t+v*r)/len,h,400-points[a].y-(v*t-u*r)/len];
    f.quad(at(0,z-.44,.08),at(len,z-.44,.08),at(len,z,.08),at(0,z,.08),0xa5a196);
    const windows=Math.floor(len/3.41);
    if(h>3)for(let w=0;w<windows;w++){
      const start=w*len/windows+.46,end=(w+1)*len/windows-.46;
      for(let i=0;i<Math.min(7,Math.floor(h/3));i++){
        const h1=base+1.04+i*3;
        const h2=Math.min(h1+1.6,z-.6);
        if(h1>=h2)continue;
        f.quad(at(start,h1),at(end,h1),at(end,h2),at(start,h2),modern?0x48636b:0x5b6260);
        f.quad(at(start,h1-.11),at(end,h1-.11),at(end,h1),at(start,h1),0xede5ca);
      }
    }
  }
}

// Only the minor outlying crossings still use the common section.
// Individual measured bridges and footbridges come from Blender.
const crossings=new Set([31672179,492098409,104111543,168217606]);
function viaduct(f,segment,ground){
  const {i:id,p,width:w}=segment;
  if(segment.flag!==1||crossings.has(id)||elevated.has(id))return;
  const width=w+.64;
  const start=ground(p[0],p[1]),end=ground(p.at(-2),p.at(-1));
  const depth=.39;
  const totalLength=p.slice(2).reduce((a,c,j)=>j%2?a:a+Math.hypot(c-p[j],p[j+3]-p[j+1]),0);
  let dx=0;
  function level(u){return mix(start,end,u)+.36+Math.sin(Math.PI*u)*2.1}
  for(let i=2;i<p.length;i+=2){
    const x=p[i-2],y=p[i-1],ex=p[i],ey=p[i+1];
    const a=Math.atan2(ey-y,ex-x),len=Math.hypot(ex-x,ey-y);
    const right=Math.sin(a),up=Math.cos(a);
    const prep=(d,v,h)=>[x-800+d*up+v*right,h+level((dx+d)/totalLength),400-y-d*right+v*up];
    if(len<.03)continue;
    const panel=(u,v,z1,z2,col,d1=-.19,d2=len+.19)=>{
      f.quad(prep(d1,u,z1),prep(d2,u,z1),prep(d2,v,z2),prep(d1,v,z2),col);
    };
    const r=width/2;
    panel(r,-r,0,0,0x86837c);
    panel(-r,r,-depth,-depth,0x766c5b);
    for(const side of [-1,1]){
      const y=side*r;
      panel(y,y,-depth,.23,0xb2aa99);
      const offset=y-side*.114;
      {
        panel(offset,offset,.39,.47,0x706e67);
        panel(offset,offset,.91,.994,0x6c6d66);
        for(let l=0;l<len;l+=2.99)panel(offset,offset,.13,.98,0x616662,l,l+.11);
      }
    }
    dx+=len;
  }
}
// Repeat the same lower saddle and arm spacing in each period.
// Use the ground at each individual leg group, including the early farm.
function power(f,show,instance,line,ground){
  const towers=line.map(row=>[...row,ground(row[0],row[1])]);
  for(const [x,y,a,h,z] of towers)if(show.visible(x,y,z+h*.5,h+9))
    instance('Pylon',x,y,z,a*Math.PI/180,1,h/30,1);
  for(let i=1;i<towers.length;i++){
    const c=towers[i-1],d=towers[i];
    if(!show.visible((c[0]+d[0])/2,(c[1]+d[1])/2,18,173))continue;
    const sag=Math.hypot(c[0]-d[0],c[1]-d[1])*.03;
    for(const [run,rise] of [[4.41,14.85],[5.19,19.05],[4.23,23.23],[0,30]]){
      for(const s of run?[-1,1]:[0]){
        const anchor=([x,y,a,h,z])=>[x-800+s*run*Math.cos(a*Math.PI/180),z+rise*h/30,400-y-s*run*Math.sin(a*Math.PI/180)];
        const start=anchor(c),end=anchor(d);
        const point=(t,dy)=>[mix(start[0],end[0],t)+dy*.2,mix(start[1],end[1],t)-t*(1-t)*4*sag+dy,mix(start[2],end[2],t)];
        const radius=.024;
        for(let j=0;j<20;j++){
          const u=j/20,v=(j+1)/20;
          f.quad(point(u,radius),point(u,-radius),point(v,-radius),point(v,radius),0x434747);
        }
      }
    }
  }
}
export function infrastructure(scene,show,instance){
  const faces=new Faces();
  motorway(scene.year,show,instance);
  for(const line of linesOfTowers(scene.year))power(faces,show,instance,line,scene.ground);
  for(const v of scene.homes){
    if(v.ty!=='block')continue;
    const h=scene.ground(v.x,v.y);
    if(show.visible(v.x,v.y,h,Math.max(v.w,v.d)+50))block(faces,v,h,show.px>.76);
  }
  for(const line of scene.lines){
    if(line.k==='rail')track(faces,line,scene.ground,show,scene.year);
    else if(line.flag===1)viaduct(faces,line,scene.ground);
  }
  return faces.end();
}
