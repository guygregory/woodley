import * as T from 'three';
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

// Physical lower and upper crossings. The mesh respects the drop beneath
// the decks. Heights come from sample runs on the 1 m surface returns.
function viaduct(f,segment,ground,year,instance){
  const {i:id,p,width:w}=segment;
  if(segment.flag!==1)return;
  const fly=id===32880819||id===32880822||id===153237955;
  const major=fly||id===168217606;
  let width=w+.64;
  if(fly&&w<4)width=6.01;
  const start=ground(p[0],p[1]),end=ground(p.at(-2),p.at(-1));
  const depth=fly?1.43:major?.88:.39;
  const totalLength=p.slice(2).reduce((a,c,j)=>j%2?a:a+Math.hypot(c-p[j],p[j+3]-p[j+1]),0);
  const nPiers=fly?Math.max(3,Math.floor(totalLength/27.5)):id===168217606?2:0;
  let dx=0,atPier=1,nextCar=id===32880819?18:27;
  function level(x,y,u){
    if(id===32880819)return 13.64-(x-562)*.0062;
    if(id===32880822)return 14.01-(x-553)*.00656;
    if(id===153237955)return 8.18+4.19*u;
    if(id===153237959)return 8.18-4.91*(x-729)/81.1;
    if(id===-15)return 8.18-4.45*Math.min(1,u*1.34);
    if(id===168217606)return mix(Math.max(6.9,start),Math.max(6.43,end),u)+Math.sin(u*Math.PI)*.18;
    if(id===104111543)return 4.61+.44*Math.sin(u*Math.PI);
    return mix(start,end,u)+.36+Math.sin(Math.PI*u)*2.1;
  }
  for(let i=2;i<p.length;i+=2){
    const x=p[i-2],y=p[i-1],ex=p[i],ey=p[i+1];
    const a=Math.atan2(ey-y,ex-x),len=Math.hypot(ex-x,ey-y);
    const right=Math.sin(a),up=Math.cos(a);
    const prep=(d,v,h)=>[x-800+d*up+v*right,h+level(x+d*up,y+d*right,(dx+d)/totalLength),400-y-d*right+v*up];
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
      if(major){
        panel(y-side*.4,y-side*.6,.021,.021,0xe3decd);
        if(w>7)for(let t=0;t<len;t+=9)panel(-.097,.097,.024,.024,0xe9e2cf,t,Math.min(t+2.9,len));
      }
      const offset=y-side*.114;
      {
        panel(offset,offset,.39,.47,0x706e67);
        panel(offset,offset,.91,.994,0x6c6d66);
        for(let l=0;l<len;l+=2.99)panel(offset,offset,.13,.98,0x616662,l,l+.11);
      }
    }
    if(id===32880819||id===32880822){
      // The north deck runs east and the south deck runs west. Place the
      // vehicle on the deck surface, independently of the road below.
      while(nextCar<dx+len){
        const seed=id+Math.round(nextCar*21);
        const lane=hash(seed*3)>.32?-1.89:1.89;
        const [cx,cz,cy]=prep(nextCar-dx,lane,.08);
        const color=[0xe4d8c4,0x707979,0x78463e,0xd0933d,0x344f5e,0x7d897a][Math.floor(hash(seed)*6)];
        instance('Car',cx+800,400-cy,cz,a,1,1,1,color);
        nextCar+=29+hash(seed*7)*57;
      }
    }
    while(atPier<=nPiers){
      const dist=atPier*totalLength/(nPiers+1)-dx;
      if(dist>=len)break;
      atPier++;
      const cx=x+up*dist,cy=y+right*dist;
      if((cx>832&&cx<869)||cx<581)continue;
      const isRiver=cx>645&&cx<721&&Math.abs(cy+323)<40;
      if(isRiver&&cx>659&&cx<700)continue;
      const z=ground(cx,cy)-.72;
      const dz=level(cx,cy,(dist+dx)/totalLength)-z-.22;
      if(dz>1.13)instance('Pier',cx,cy,z,a,.96,dz/10,width/12.1);
    }
    dx+=len;
  }
}
export function infrastructure(scene,show,instance){
  const faces=new Faces();
  for(const v of scene.homes){
    if(v.ty!=='block')continue;
    const h=scene.ground(v.x,v.y);
    if(show.visible(v.x,v.y,h,Math.max(v.w,v.d)+50))block(faces,v,h,show.px>.76);
  }
  for(const line of scene.lines){
    if(line.k==='rail')track(faces,line,scene.ground,show);
    else if(line.flag===1)viaduct(faces,line,scene.ground,scene.year,instance);
  }
  return faces.end();
}
