// Local coordinates in all the flattened arrays are E − 476000 and N − 172000.
import {earlierWay,earlierHome,observedStock} from './surveyed.js';
import {gradeTerrain} from './rail.js';
import {gardens} from './planting.js';
// In the viewer x=e-800, y=m above the 35 m datum, z=400-n.
import {gunzipSync} from 'three/addons/libs/fflate.module.js';
import {interpret} from './periods.js';
export const RAD=Math.PI/180;
export const clamp=(n,lo=0,hi=1)=>Math.max(lo,Math.min(hi,n));
export const mix=(a,b,f)=>a+(b-a)*f;
export const stride=200, tiles=16;
export function hash(v){
  v=(v^v>>>16)*0x45d9f3b;
  v=(v^v>>>16)*0x45d9f3b;
  return ((v^v>>>16)>>>0)/4294967296;
}
export function rng(seed=5727){
  return ()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
}
export const angleDiff=(dest,src)=>((dest-src)%360+540)%360-180;
export const inPeriod=(x,year)=>x.start<=year&&(!x.end||year<x.end);
const asJSON=new TextDecoder();
async function fetchFile(url){
  const r=await fetch(url);
  if(!r.ok)throw new Error(`${r.status} for ${url}`);
  const raw=new Uint8Array(await r.arrayBuffer());
  return raw[0]===31&&raw[1]===139?gunzipSync(raw):raw;
}
export async function dataFiles(){
  const labels=['lines','areas','buildings','trees'];
  const src=labels.map(k=>fetchFile('map/data/'+k+'.json.gz').then(bytes=>JSON.parse(asJSON.decode(bytes))));
  const [relief,inventory,...vectors]=await Promise.all([
    fetchFile('map/data/relief.bin.gz'),fetchFile('map/models/inventory.json').then(s=>JSON.parse(asJSON.decode(s))),...src
  ]);
  const values=new Int16Array(relief.buffer,relief.byteOffset,relief.byteLength/2);
  const size=1025*1025;
  if(values.length!==size*5)throw new Error('Incomplete height field');
  for(let i=size;i<values.length;i++)values[i]+=values[i-size];
  return {values,inventory,...Object.fromEntries(labels.map((k,i)=>[k,vectors[i]]))};
}
export function levels(values,year){
  const band=year<1849?4:year<1932?3:year<1973?2:year<1995?1:0;
  const offset=band*1025*1025;
  return function ground(e,n){
    const x=clamp((e+800)*.32,0,1023.9999),y=clamp((2000-n)*.32,0,1023.9999);
    const i=offset+Math.floor(y)*1025+Math.floor(x),tx=x%1,ty=y%1;
    let z=.05*mix(mix(values[i],values[i+1],tx),mix(values[i+1025],values[i+1026],tx),ty);
    // The first link passed underneath the railway. The main road
    // continuing to Reading waits for the next stage (T06 and T07).
    if(year===1973&&e>762&&n<75&&n> -520){
      const later=offset-1025*1025;
      const road=.05*mix(mix(values[later+i],values[later+i+1],tx),mix(values[later+i+1025],values[later+i+1026],tx),ty);
      z=mix(z,road,clamp((e-762)/31)*clamp((n+520)/46));
    }
    // Blend the short east abutment into the upper road instead of
    // letting the low returns from the route underneath break the deck.
    if(year>=1973&&e>864&&e<988&&n> -331&&n< -192){
      const d=Math.abs(n+280.6-(e-878)*.263);
      const w=clamp((e-864)/13)*clamp((988-e)/44)*clamp((35-d)/13);
      z=mix(z,11.67-(e-878)*.0075,w);
    }
    if(year>=1973&&year<1995&&e>792&&e<833&&n> -448&&n< -374){
      const w=clamp((e-792)*.1)*clamp((833-e)*.11)*clamp((-374-n)/13)*clamp((448+n)/14);
      z=mix(z,3.62-(n+385)*.008,w);
    }
    // The two significant early excavations are schematic depressions.
    if(year>=1932&&year<1965&&e>681&&e<869&&n>0&&n<278){
      const pit=((e-783)/61)**2+((n-123)/106)**2;
      z-=clamp(1-pit)*clamp(1.6-pit)* (year<1959?3.4:1.72);
    }
    if(year>=1939&&e>704&&e<868&&n>737&&n<817){
      z=mix(z,12.18,clamp((63-Math.abs(e-784))*.12)*clamp((31-Math.abs(n-777))*.21)*.87);
    }
    if(year<1974&&e>895&&e<1200&&n>30&&n<340){
      z-=clamp(1-((e-1053)/79)**2-((n-195)/108)**2)*.62;
    }
    return year>=1849?gradeTerrain(e,n,z):z;
  };
}
export function bbox(p,pad=0){
  let l=1e5,b=1e5,r=-1e5,t=-1e5;
  for(let i=0;i<p.length;i+=2){
    const x=p[i],y=p[i+1];l=Math.min(l,x);b=Math.min(b,y);r=Math.max(r,x);t=Math.max(t,y);
  }
  return [l-pad,b-pad,r+pad,t+pad];
}
function chunk(x,y){
  return {x,y,e:x*stride-800,n:2000-y*stride,id:x+y*tiles,lines:[],areas:[],trees:[],homes:[],hedges:[],props:[],sites:[]};
}
export function terrain(data,year,weather){
  const ground=levels(data.values,year);
  const grid=Array.from({length:tiles*tiles},(_,i)=>chunk(i%tiles,i>>4));
  const columns=e=>Math.floor((e+800)/stride),rows=n=>Math.floor((2000-n)/stride);
  function bin(k,item,l,b,r,t){
    for(let v=Math.max(0,rows(t));v<=Math.min(tiles-1,rows(b));v++)
      for(let u=Math.max(0,columns(l));u<=Math.min(tiles-1,columns(r));u++)grid[u+v*tiles][k].push(item);
  }
  const lines=[],areas=[],homes=[],trees=[],hedges=[],props=[];
  const addLine=(k,width,p,flag=0,i=0)=>{
    if(p.length<4)return;
    const a={k,width,p,flag,i};
    lines.push(a);bin('lines',a,...bbox(p,width+8));
  };
  const addArea=(k,p,...holes)=>{
    const a={k,p,holes};
    areas.push(a);bin('areas',a,...bbox(p,4));
  };
  function tree(x,y,h,r,seed=15482,kind){
    if(h<1.5)return;
    const a={x,y,h,r,seed,kind:kind??Math.floor(hash(seed*97)*7.2)};
    trees.push(a);bin('trees',a,x-r*2,y-r*2,x+r*2,y+r*2);
  }
  function home(row,i=0){
    const [x,y,w,d,a,h,from,ty,drive,foot]=row;
    const seed=Math.floor((x*719+y*71)*100)+i;
    const v={x,y,w,d,a,h,from,ty,drive,foot,seed,variant:ty==='shed'?0:Math.floor(hash((x/23|0)*313+(y/26|0)*571)*8)};
    const r=Math.max(w,d)+22;
    homes.push(v);bin('homes',v,x-r,y-r,x+r,y+r);
  }
  function hedge(x,y,x2,y2,h=1.38,type='Hedge'){
    const a={x,y,x2,y2,h,type};
    hedges.push(a);bin('hedges',a,...bbox([x,y,x2,y2],3));
  }
  const prop=(model,x,y,a=0,s=1,z=null,color=null)=>{
    const item={model,x,y,a,s,z,color};
    props.push(item);bin('props',item,x-9,y-9,x+9,y+9);
  };
  const sites=data.inventory.sites.filter(s=>inPeriod(s,year));
  for(const site of sites){
    const [x,y]=site.xy;
    bin('sites',site,x-96,y-96,x+96,y+96);
  }
  for(const [k,from,p,...holes] of data.areas){
    if(year<1987&&k==='parking'&&p[0]>180&&p[0]<370&&p[1]>1200&&p[1]<1330)continue;
    if(from<=year)addArea(k,p,...holes);
  }
  for(const [k,from,flag,w,i,p] of data.lines){
    if(i===153237955&&year>=1974&&year<1997){
      addLine('main',6.32,p,1,i);
      if(year>=1995)addLine('service',4.68,[729,-330.7,810,-324.1],1,153237959);
      continue;
    }
    if(from>year)continue;
    if(i===153237959){addLine(k,w,p,1,i);continue}
    if(earlierWay(year,i,p,k,w,addLine))continue;
    if(i===31680111&&year<1974){addLine('lane',6,p);continue}
    if(k==='rail'&&flag===1&&p[0]>718&&year<1973){addLine(k,w,p,0,i);continue}
    if(k==='service'&&p[0]>560&&p[0]<790&&p[1]<-367&&p[1]>-577&&year<1997)continue;
    addLine(k,w,p,flag,i);
  }
  for(const [i,row] of data.buildings.entries()){
    if(row[6]>year&&!observedStock(row,year))continue;
    if(!earlierHome(row[0],row[1],year))continue;
    home(row,i);
  }
  for(const [i,[x,y,h,r]] of data.trees.entries()){
    const seed=Math.round(x*593+y*337)+i*59;
    const chance=hash(seed);
    let growth=1;
    if(year<2014&&x>705&&x<931&&y>605&&y<869){
      if(y<800&&x<907&&x>737)continue;
      if(y>800&&y<858&&x>754&&h<14)continue;
    }
    if(year<1974&&x>699&&x<846&&y>-49&&y<240)continue;
    if(year<1974&&x>0&&x<855&&y<-173&&y>-334&&chance>.25)continue;
    if(year<1974&&x>564&&x<830&&y< -471&&y> -670&&chance>.18)continue;
    if(year<1939&&x>28&&x<932&&y>720&&y<913&&chance>.22)continue;
    if(year<1987&&x>908&&y<1023&&chance>.39)continue;
    if(year<1974&&x>20&&x<300&&y>1044&&y<1329&&chance>.25)continue;
    if(year<2003){
      if(chance>(year>=1974?.85:year>=1959?.68:year>=1932?.36:.2))continue;
      growth=.63+hash(seed+9)*.42;
    }
    tree(x,y,h*growth,r*growth,seed);
  }
  const scene={year,weather,ground,grid,lines,areas,homes,trees,hedges,props,sites,inventory:data.inventory};
  interpret(scene,{addLine,addArea,hedge,prop,tree,home});
  gardens(scene,tree);
  return scene;
}
