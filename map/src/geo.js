import {channel} from './banks.js';
import {tieIn} from './viaduct.js';
import {parkLine,underpass} from './loddonpark.js';
import {garageGrade} from './garage.js';
import {fresh} from './files.js';
// Local coordinates in all the flattened arrays are E − 476000 and N − 172000.
import {roadFurniture,section,pavedWidth} from './junctions.js';
import {earlierWay,earlierHome,observedStock} from './surveyed.js';
import {greenLevel,greenCrown} from './green.js';
import {terrace,thresholds} from './estate.js';
import {valleyGrade} from './meadow.js';
import {lakeGrade} from './northlake.js';
import {changeAtStation,parkingGrade,plazaGrade} from './wharfedale.js';
import {stationLine,stationGrade} from './station.js';
import {gradeTerrain} from './rail.js';
import {cinemaWays,cinemaParcel,laterParking,forecourtHeight,cinemaApproach} from './forecourt.js';
import {markParking} from './parking.js';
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
// A seed belongs to one physical object. A change in the number or order
// of features elsewhere must not re-roll a persistent tree, house or hedge.
export const atGrid=(x,y,salt=0)=>Math.imul(Math.round(x*100),73856093)^Math.imul(Math.round(y*100),19349663)^salt;
export const inPeriod=(x,year)=>x.start<=year&&(!x.end||year<x.end);
const asJSON=new TextDecoder();
async function fetchFile(url){
  const r=await fetch(fresh(url));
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
export function levels(values,year,weather='normal',lines){
  const river=channel(lines,year);
  const band=year<1849?4:year<1932?3:year<1973?2:year<1995?1:0;
  const offset=band*1025*1025;
  return function ground(e,n){
    const x=clamp((e+800)*.32,0,1023.9999),y=clamp((2000-n)*.32,0,1023.9999);
    const i=offset+Math.floor(y)*1025+Math.floor(x),tx=x%1,ty=y%1;
    let z=.05*mix(mix(values[i],values[i+1],tx),mix(values[i+1025],values[i+1026],tx),ty);
    // The five relief grids remove different earthworks. At the edges
    // of a smoothed area, a new grid could lift a surviving wall. Hold
    // each small plot to the same interwar surface, with a soft outer
    // margin so that adjacent earthworks can still change independently.
    if((year<1932&&e>50&&e<720&&n>2&&n<1320) ||
       (year===1973&&n>770&&n<828&&e>855&&e<916) ||
       (year>=1973&&year<1987&&n> -474&&n< -460&&e>517&&e<532)){
      const margin=(u,v,w,d,t)=>clamp(Math.min(w-Math.abs(e-u),d-Math.abs(n-v))/t);
      const keep=year<1932?Math.max(
        margin(673.35,965.35,17,22,8),  // Chapel and rails
        margin(632.4,864.7,32,26,10),   // Lane's Farm ranges
        margin(694.7,26,17,23,8),        // plot 416
        margin(138.14,1274.4,28,26,9),  // Chequers
        margin(77.3,1297.5,19,22,7)) :  // east lodge
        n>0?margin(885.3,798.5,29,29,8):margin(524.53,-466.86,6,6,4);
      if(keep>0){
        const j=i-offset+2*1025*1025;
        const prior=.05*mix(mix(values[j],values[j+1],tx),mix(values[j+1025],values[j+1026],tx),ty);
        z=mix(z,prior,keep);
      }
    }
    if(river&&e>513&&n> -830&&n<739&&e<1930)z=river(e,n,z);
    if(year>=1973&&e>1182&&e<1352&&n> -521&&n< -315)z=plazaGrade(e,n,z,year);
    if(year>=2021&&e>990&&e<1198&&n> -554&&n< -408)z=parkingGrade(e,n,z,year);
    if(year>=1849&&e>1083&&e<1214&&n< -492&&n> -633)z=stationGrade(e,n,z,year);
    if(year>=1939&&e>422&&e<535&&n> -528&&n< -421)z=garageGrade(e,n,z,year);
    if(year>=1947&&e>887&&n> -128&&e<1611&&n<550)z=valleyGrade(e,n,z,year,weather);
    // The current elevation grid includes the banks of the 2011 skate park.
    // Restore the lawn in earlier years. The later concrete obstacles are meshes.
    if(e>210&&e<259&&n>1441&&n<1465)z=mix(z,18.531,clamp((23-Math.abs(e-234.3))/4)*clamp((10-Math.abs(n-1452.6))/4));
    // The first link passed underneath the railway. The main road
    // continuing to Reading waits for the next stage (T06 and T07).
    if(year<1967&&e<225&&n>615&&n<925)z=lakeGrade(e,n,z,year);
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
    // In M05 the worked edge is longer on the west. At M09 the hollow
    // is remade. The maps give plan extents, not surveyed pit depths.
    if(year>=1932&&year<1965&&e>582&&e<917&&n>0&&n<603){
      if(year<1959){
        const long=((e-758+.19*(n-158))/48)**2+((n-159)/96)**2;
        const lip=((e-779)/65)**2+((n-193)/42)**2;
        const small=((e-652)/43)**2+((n-302)/38)**2;
        const north=((e-821)/64)**2+((n-551)/32)**2;
        z-=clamp((1-Math.min(long,lip))*1.31)*3.35;
        z-=clamp(1-small)*1.45+clamp(1-north)*1.65;
      }else{
        const pit=((e-783)/61)**2+((n-123)/106)**2;
        z-=clamp(1-pit)*clamp(1.6-pit)*1.72;
      }
    }
    if(year>=1959&&e>743&&e<819&&n>135&&n<206)z=terrace(e,n,z);
    if(year>=1974&&e>695&&e<761&&n>86&&n<179)z=greenLevel(e,n,z);
    if(year>=1965&&e>733&&e<806&&n> -44&&n<41)z=thresholds(e,n,z,year);
    if(year>=1932&&Math.abs(e-734)<17&&Math.abs(n+12.65)<17){
      const x=(e-734.1)*.77051+(n+12.65)*.63742,y=-(e-734.1)*.63742+(n+12.65)*.77051;
      z=mix(z,8.46,clamp((10-Math.abs(x))*.3)*clamp((10.5-Math.abs(y))*.29));
    }
    // Level only the former lawn and the two sides of 658. The
    // individual sight lines use one datum even when a band changes.
    if(e>548&&e<640&&n< -512&&n> -721){
      if(year>=1932&&year<1959){
        const x=(e-594)*.983255+(n+646.5)*.182236,y=(n+646.5)*.983255-(e-594)*.182236;
        z=mix(z,3.408+.00201*y,clamp((14.72-Math.abs(x))*.21)*clamp((39.68-Math.abs(y+19.64))*.25));
        z=mix(z,3.451,clamp((5.48-Math.abs(x-17.79))*.36)*clamp((26-Math.abs(y+24.35))*.26));
      }
      if(year>=1898&&year<2001){
        const x=(e-580.72)*.798636-(n+610.72)*.601815,y=(n+610.72)*.798636+(e-580.72)*.601815;
        z=mix(z,3.516+.055*clamp(y*.15),clamp((14-Math.abs(x))*.17)*clamp((26-Math.abs(y-10))*.18));
      }
      if(year>=1928&&year<2009)z=mix(z,3.81,clamp((9-Math.abs(e-586.12))*.26)*clamp((10-Math.abs(n+541.23))*.24));
    }
    if(e>510&&e<592&&n> -505&&n< -425){
      const x=(e-552)*.84805-(n+473)*.52992;
      const y=(n+473)*.84805+(e-552)*.52992+(year<1918?3.5:year<1938?2.35:.28);
      // Grade just the abutments. Preserve the valley beneath the deck.
      const deck=year<1918?5.56-.002516*x*x-.009*x:4.696-.005*x-.00054*x*x;
      const w=clamp((Math.abs(x)-16)*.285)*clamp((30-Math.abs(x))*.19)*clamp(((year<1938?6:10)-Math.abs(y))*.54);
      z=mix(z,deck-.08,w);
    }
    if(year>=1999&&e>504&&e<598&&n> -479&&n< -382){
      // The 1 m DTM has been downsampled across the bank. Keep the pub
      // terrace level. P03 documents water at table height only in the
      // July scene. The water surface and amount of rise are illustrative.
      const x=(e-539.1)*.85717-(n+441.5)*.51504,y=(n+441.5)*.85717+(e-539.1)*.51504;
      const strip=(l,r,b,t)=>clamp((x-l)*.43)*clamp((r-x)*.43)*clamp((y-b)*.43)*clamp((t-y)*.43);
      z=mix(z,3.455,strip(-1,12.76,1.1,28));
      z=mix(z,3.673,strip(-13,9.42,-13.71,3.94));
      if(year===2007&&weather==='flood'){
        const wet=clamp((x-1.19)*.4)*clamp((39-x)*.19)*clamp((y+19)*.14)*clamp((52-y)*.052);
        z=mix(z,Math.max(3.89,z),wet);
      }
    }
    if(year>=1956&&e>551&&e<592&&n>435&&n<486){
      const x=(e-575)*.173648+(n-458)*.984808,y=-(e-575)*.984808+(n-458)*.173648;
      z=mix(z,13.83,clamp((21-Math.abs(x-2))*.25)*clamp((13-Math.abs(y-1))*.26));
    }
    if(e>574&&e<704&&n< -526&&n> -842){
      const area=(x,y,w,d)=>clamp((w-Math.abs(e-x))*.268)*clamp((d-Math.abs(n-y))*.268);
      if(year>=1991)z=mix(z,3.412,area(654,-753,47,79));
      if(year>=2000){
        z=mix(z,3.844,area(607,-692,15,21));
        z=mix(z,3.604,area(637,-618,15,28));
        if(year===2007&&weather==='flood'){
          z=mix(z,3.817,area(637,-619,21,27));
          z=mix(z,3.687,area(651,-693,45,35));
        }
      }
      if(year>=2009)z=mix(z,3.967,area(584,-553,11,12));
    }
    if(year>=1996&&e>619&&e<759&&n> -523&&n< -446)z=cinemaApproach(e,n,z);
    if(year>=2025&&e>660&&e<754&&n> -592&&n< -516)z=forecourtHeight(e,n,z);
    // The 2006 school survey records 45–46 m around Ash, and 47 m
    // on the eastern platform. Blend to the existing terrain at the bank.
    if(year>=1974&&year<2012&&e>710&&e<945&&n>736&&n<875){
      const side=clamp((e-710)*.072)*clamp((945-e)*.064);
      const lower=10.68-clamp((e-829)/38)*.501;
      z=mix(z,lower,side*clamp((n-804.5)/13.46)*clamp((875-n)/13));
      z=mix(z,12.117,clamp((e-854)*.089)*clamp((937-e)*.081)*clamp((n-739)/13)*clamp((817.4-n)/6.8));
    }
    if(year>=1939&&e>704&&e<868&&n>737&&n<817){
      z=mix(z,12.18,clamp((63-Math.abs(e-784))*.12)*clamp((31-Math.abs(n-777))*.21)*.87);
    }
    z=underpass(e,n,z,year);
    if(year>=1849&&e>538&&e<586&&n> -364&&n< -318){
      const v=(n+341.064)*.96825+(e-562.464)*.25002;
      const u=Math.abs((e-562.464)*.96825-(n+341.064)*.25002);
      const road=6.314+.011*v+.008*u;
      const bank=Math.max(0,5.156-Math.max(0,Math.abs(v)-3.72)*.44);
      const h=road+bank*clamp((u-4.19-Math.max(0,Math.abs(v)-4.36)*.579)/3.01);
      // Only blend back to the sampled bank beyond the ends of the
      // splayed masonry. The 2027 surface rises sharply to the flyover.
      const w=clamp((18.65-u)/4.65)*clamp((16.4-Math.abs(v))/3.76);
      z=mix(z,h,w);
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
  const ground=levels(data.values,year,weather,data.lines);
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
    return a;
  };
  function tree(x,y,h,r,seed=15482,kind){
    if(h<1.5)return;
    if(year>=1849&&Math.abs(x-1189.92)<4.82+r*.89&&Math.abs(y+590.84)<18.7)return;
    const a={x,y,h,r,seed,kind:kind??Math.floor(hash(seed*97)*7.2)};
    trees.push(a);bin('trees',a,x-r*2,y-r*2,x+r*2,y+r*2);
  }
  function home(row,i=0){
    // The long and short sides differ by just 20 cm. A longest-edge
    // choice here puts the front garden across the flyover. The lane
    // is on the east and D61 puts the ridge just north of this bank.
    if(row[0]===563.1&&row[1]===-274.9){
      row=[563.1,-274.9,7.9,7.7,1.2976,7.216,1974,'home',11.53];
    }
    const [x,y,w,d,a,h,from,ty,drive,foot]=row;
    const seed=Math.floor((x*719+y*71)*100)+i;
    const v={x,y,w,d,a,h,from,ty,drive,foot,seed,variant:ty==='shed'?0:from>0&&from<=1871?8:from===1932?9:Math.floor(hash((x/23|0)*313+(y/26|0)*571)*8)};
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
    const [dx,dy]=site.bounds||[0,0],a=site.yaw*RAD;
    const ex=x+dx*Math.cos(a)-dy*Math.sin(a),ny=y+dx*Math.sin(a)+dy*Math.cos(a);
    const [w,d]=data.inventory.dimensions[site.model];
    const r=Math.hypot(w,d)*.5+28;
    bin('sites',site,ex-r,ny-r,ex+r,ny+r);
  }
  for(const [k,from,p,...holes] of data.areas){
    // The park opening, earlier trust land, tennis courts, play equipment
    // and skatepark are distinct. Do not paint an OSM 'pitch' under them.
    if((k==='park'&&((p[0]===192.6&&p[1]===1390.6&&year<1964)||(p[0]===179.9&&p[1]===1453.7)))||
       (k==='pitch'&&p[0]===220.4&&p[1]===1455.5)||(k==='parking'&&p[0]===329.9&&p[1]===1354.5))continue;
    // M14 shows marsh and different pits here, before the park.
    if(year<1979&&((k==='lake'&&p[0]===921)||(k==='park'&&p[0]===1029.7)))continue;
    if(k==='parking'&&year>=2016&&p[0]===130.6&&p[1]===1230.9)continue; // D32, highstreet.js
    if(k==='parking'&&p[0]===725.1&&p[1]===-297.2)continue;
    if(year>=2021&&k==='parking'&&p[0]===932.2&&p[1]===-441.3)continue;
    if(k==='parking'&&p[0]===613.7&&p[1]===-678.1)continue; // nursery.js
    if(year<1974&&k==='park'&&p[0]===785.5&&p[1]===69.8)continue;
    if(k==='parking'&&p[0]===749.6&&p[1]===854.9){
      if(year>=2013)addArea(k,p,...holes);
      continue;
    }
    if((k==='park'&&p[0]===149.8&&p[1]===1198.2)||
       (k==='parking'&&p[0]===151.5&&p[1]===1008.3&&year<1983))continue;
    if(year<1986&&k==='parking'&&p[0]>180&&p[0]<370&&p[1]>1200&&p[1]<1330)continue;
    // The T24 opening advert fixes the cinema season. Do not put a
    // modern developed parcel here on the date of outline permission.
    if((k==='parking'||k==='retail')&&cinemaParcel(p)){
      if(year>=1996)addArea(k,p,...holes);
      continue;
    }
    if(from<=year)addArea(k,p,...holes);
  }
  for(const [k,from,flag,w,i,p] of data.lines){
    if(tieIn(i,p,year,addLine)||parkLine(i,p,year,addLine)||changeAtStation(i,year))continue;
    if(stationLine(i,k,p,year,addLine))continue;
    if(i===125541307||i===125541380)continue; // drives drawn from the corner plan
    if(i===153237955&&year>=1974&&year<1997){
      addLine('main',6.32,p,1,i);
      if(year>=1995)addLine('service',4.68,[729,-330.7,810,-324.1],1,153237959);
      continue;
    }
    const cinemaDrive=cinemaWays.has(i);
    const nextToLibrary=year===1986&&k==='service'&&from===1987&&
      [79872147,95437270,95437272,95437274,95437278,95437281,95437282,682736222,682736224,905913871,905913872,905913873].includes(i);
    const crescent=year>=1959&&i===31683476; // M28 and M30
    const addington=year===2013&&[31671789,232055988,232056022,232056023].includes(i);
    if(from>year&&!crescent&&!addington&&!nextToLibrary&&!(cinemaDrive&&from===1997&&year===1996))continue;
    // V06 describes phase one as complete in April 2021. Do not
    // apply the modern paved width throughout the life of Bader Way.
    if(i===104111567){addLine(k,year<2021?1.24:2.83,p,flag,i);continue}
    if(i===492098411&&year>=1995){
      // A narrow cut lies beneath the centre of the short timber walk.
      const pts=p.slice(),j=pts.indexOf(988.6);
      if(j>=0)pts.splice(j,2,989.59,-75.13,990.25,-73.75);
      addLine(k,w,pts,flag,i);continue;
    }
    if(i===31672179){addLine(k,2.46,p,flag,i);continue}
    if(i===153237959){addLine(k,w,p,1,i);continue}
    if(earlierWay(year,i,p,k,w,addLine))continue;
    if((i===31680109||i===414438727)&&year<1974)continue;
    if(i===31680111&&year<1974){addLine('lane',6,p);continue}
    // M15 and T06. Up to 1972 keep the embankment continuous
    // across the future A3290. The stud farm lane is further east.
    if(k==='rail'&&flag===1&&p[0]>718&&year<1973&&i!==56693999&&i!==234920760){addLine(k,w,p,0,i);continue}
    if(cinemaDrive&&year<1996)continue;
    if(year>=2025&&laterParking(i,p,addLine))continue;
    addLine(k,pavedWidth(section(i,year),w),p,flag,i);
  }
  for(const [i,row] of data.buildings.entries()){
    if(row[6]>year&&!observedStock(row,year))continue;
    if(!earlierHome(row[0],row[1],year))continue;
    if(Math.hypot(row[0]-1154.27,row[1]+550.77)<.16)continue; // V68, OSM 56452219
    if(Math.abs(row[0]-1178.1)<.1&&Math.abs(row[1]+559)<.1)continue; // station ticket office
    if([1246.4,1245.3,1284.7,1319.4,1316.9].includes(row[0])&&row[1]>-470&&row[1]<-350)continue; // piazza.py
    // OSM way 56419133 is the cinema. Replace the generic building
    // envelope with the separately dated atrium, screens and signs.
    if(row[7]==='block'&&Math.hypot(row[0]-694.3,row[1]+445.2)<.4)continue;
    home(row,i);
  }
  for(const [i,[x,y,h,r]] of data.trees.entries()){
    if(year>=1974&&greenCrown(x,y))continue;
    if(x>181&&x<254&&y>1430&&y<1470)continue;
    if(x>211&&x<370&&y>1317+.207*(x-211)&&y<1351+.207*(x-211))continue;
    // The open yard in M06 and the separate garden plots on M10.
    if(year<1959&&x>611&&x<653&&y>839&&y<912)continue;
    const seed=Math.round(x*593+y*337)+i*59;
    const chance=hash(seed);
    let growth=1;
    if(year<2013&&x>705&&x<931&&y>605&&y<869){
      if(y<800&&x<907&&x>737)continue;
      if(y>800&&y<858&&x>754&&h<14)continue;
    }
    if(year<2002&&x>754&&x<806&&y>142&&y<208)continue;
    if(year<1997&&x>708&&x<769&&y>170&&y<250)continue;
    if(year<1974&&x>699&&x<846&&y>-49&&y<240)continue;
    if(year<1974&&x>0&&x<855&&y<-173&&y>-334&&chance>.25)continue;
    if(year<1974&&x>564&&x<830&&y< -471&&y> -670&&chance>.18)continue;
    if(year<1967&&x>104&&x<485&&y>735&&y<1000&&chance>.19)continue;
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
  roadFurniture(year,lines,prop);
  gardens(scene,tree);
  markParking(scene,prop);
  return scene;
}
