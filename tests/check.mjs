import {strict as assert} from 'node:assert';
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import * as R from '../map/src/collection.js';
import {project,limits} from '../map/src/projection.js';
import {read,encode,position,fromPosition} from '../map/src/state.js';
import {support} from '../map/src/panels.js';
import {railBed,gradeTerrain} from '../map/src/rail.js';
import {landmarks,evidenceClue} from '../map/src/notes.js';
import {terrain,levels} from '../map/src/geo.js';
import {pictures,projector,teacher,factPage,detail,trailPage} from '../map/src/exhibits.js';
import {OrthographicCamera,Vector3} from 'three';

for(let i=1820;i<=2026;i++)assert.equal(fromPosition(position(i)),i);
assert.equal(read('#year=9999').v.year,2026);
assert.equal(read('#place=__proto__').id,'school');
assert.equal(read('#event=accident').event,undefined);
assert.deepEqual([read('#place=george').id,read('#place=george').pair],['bridge','tables']);
assert.ok(!R.place.has('george')&&!R.place.has('triangle'));
for(const name of ['triangle','showcase']){
  const {id,v}=read('#place='+name);
  assert.deepEqual([id,v.x,v.y,v.year],['showcase',765,-619,2026]);
}
assert.equal(read('#place=george&view=476530,171420,56,0,62').v.x,530);
assert.equal(read('#pair=playground').v.year,2026);
for(const p of R.places){
  let year=0;
  const v=R.asView(R.cameras[p.id]);
  for(const [from,pair,id,text] of R.accounts[p.id]){
    assert.ok(from>year&&from<=2026);year=from;
    assert.equal(R.picture.get(pair).place,p.id);
    assert.ok(R.event.has(id)&&id!=='accident'&&text.length<180);
    assert.equal(R.story(p.id,from).pair,pair);
  }
  assert.equal(R.accounts[p.id][0][0],1820);
  assert.ok(R.choices(p.id).length>0);
  assert.ok(projector(read(),p.id).body.includes('href='));
  for(const heading of [0,13,90,130,227,353])for(const pitch of [17,43,75,90]){
    const state=limits({...v,heading,pitch,level:10});
    const f=project(state,1273,748,303,93);
    const {x,y}=state;
    const camera=new OrthographicCamera(-1,1,1,-1,.01,10200);
    f.frame(camera);
    for(const [e,n,z] of [[x,y,10],[x-31,y+77,14],[x+38,y-37,2]]){
      const [a,b]=f.screen(e,n,z);
      const [u,t]=f.map(a,b,z);
      assert.ok(Math.hypot(e-u,n-t)<1e-6);
      const point=new Vector3(e-800,z,400-n).project(camera);
      assert.ok(Math.abs(a-(point.x+1)*f.W/2)<1e-5&&Math.abs(b-(1-point.y)*f.H/2)<1e-5);
    }
  }
}
for(const item of R.evidence){
  const s=read('#pair='+item.id+'&compare=1872&split=65');
  const h=encode(s);
  assert.equal(encode(read(h)),h);
  assert.equal(s.id,item.place);
  assert.ok(!pictures(s).body.includes(item.reveal));
  for(const q of [pictures(s),teacher(s),detail(s,0),detail(s,1)]){
    assert.ok(!q.body.includes('undefined'));
    assert.ok(q.body.includes('href='));
  }
}
for(const t of R.trails)for(let j=0;j<t.cards.length;j++){
  const s=read('#trail='+t.id+'&step='+(j+1));
  assert.equal(read(encode(s)).pair,t.cards[j]);
  assert.ok(trailPage(s,t.id).body.includes('Start trail'));
}
for(const e of R.history)assert.ok(factPage(read(),e.id).body.includes('Source records'));
console.log('Camera projection, 207 years, 10 histories, 25 picture pairs, seven trails and source records passed');

const file=n=>readFileSync('map/'+n);
const inventory=JSON.parse(file('models/inventory.json'));
const roads=JSON.parse(file('data/junctions.json'));
assert.equal(Object.values(roads.ways).filter(a=>a.ring).length,13);
assert.equal(Object.values(roads.ways).flatMap(a=>a.fixtures).length,33);
assert.equal(roads.bus.length,2);
const unpack=n=>gunzipSync(file('data/'+n+'.gz'));
const buf=unpack('relief.bin');
const values=new Int16Array(buf.buffer,buf.byteOffset,buf.byteLength/2);
for(let i=1025*1025;i<values.length;i++)values[i]+=values[i-1025*1025];
const data={inventory,values};
for(const k of ['areas','lines','trees','buildings'])data[k]=JSON.parse(unpack(k+'.json'));
for(const p of R.places)for(const year of Array.from({length:207},(_,i)=>1820+i)){
  const clue=evidenceClue({id:p.id,v:{year}});
  assert.ok(clue.includes('data-do="asset"')&&!clue.includes('undefined'));
}
assert.deepEqual(new Set(Object.keys(landmarks)),new Set(inventory.sites.map(s=>s.model)));
for(const site of inventory.sites){
  const note=landmarks[site.model];
  assert.ok(note.body.length>48&&R.asset.has(note.specimen),site.model);
  assert.ok(!note.record||R.link.has(note.record),site.model);
  const s=read('#place='+site.place+'&year='+site.start);
  const body=support(s,{sites:[site]},site.model).body;
  assert.ok(body.includes('data-do="asset"')&&body.includes(site.refs[0])&&!body.includes('undefined'));
}
for(const [id,name,pair,camera] of R.extraViews){
  assert.ok(R.picture.get(pair)?.place===id,name);
  const v=R.asView(camera||R.pairCameras[pair]);
  assert.ok([v.x,v.y,v.span,v.heading,v.pitch,v.year].every(Number.isFinite),name);
}
console.log('All landmark clues and additional views passed');
const ground=levels(values,2026);
assert.ok(ground(784,778)>9&&ground(784,778)<16);
for(const year of [...R.stops,1849,1938,1942,1972,1973,1984,1987,1995,2003,2006,2014,2016,2018,2019,2020,2021,2024,2025]){
  const town=terrain(data,year,year===2007?'flood':'normal');
  assert.equal(town.grid.length,256);
  for(const p of R.places)assert.ok(Number.isFinite(town.ground(p.easting-476000,p.northing-172000)));
  const models=new Set(town.sites.map(i=>i.model));
  assert.equal(models.has('SeniorSchool'),year>=1939);
  assert.ok(!('Goal' in inventory.dimensions)&&!town.props.some(v=>v.model==='Goal'));
  assert.equal(town.props.some(v=>v.model==='PlayFenceEast'),year>=2019);
  assert.equal(town.props.some(v=>v.model==='PlayFenceWest'),year>=2025);
  for(const key of ['ClimbingNet','YellowBar','MiddleGazebo'])assert.equal(models.has(key),year>=2019,key);
  for(const key of ['PlayTunnels','TyreSteps','PlayTower','PlayBoat','FieldShelter','SchoolPanels','EastGazebo','WestGazebo'])assert.equal(models.has(key),year>=2025,key);

  for(const [name,first] of [['TheGeorge',1820],['InnReturn',1932],['RiversideTables',2007],
    ['GardenWillow',2007],['InnNorth',2016],['InnSign',2016],['InnDeck',2019]]){
    assert.equal(models.has(name),year>=first,name);
  }
  for(const [name,first] of [['CrossingRail',2021],['BusStop',2021],['TrafficLights',2016]])
    assert.equal(town.props.some(v=>v.model===name),year>=first,name);
  assert.equal(models.has('BrickRailwayArch'),year>=1849);
  assert.equal(models.has('RivermeadFarm'),year>=1959&&year<1974);
  assert.equal(models.has('TriangleStation'),year>=1986);
  assert.equal(models.has('GoodCompanions'),year>=1956);
  assert.equal(town.areas.some(a=>a.k==='flood'),year===2007);
  assert.ok(!Array.from(models).some(k=>/canopy/i.test(k)));
  for(const [name,a,b] of [['WestBlock',1959,2014],['WestRange',1967,2014],['TwoCourts',1959,2012],
    ['LanesEast',1898,1950],['LanesWest',1910,1950],['Plot416',1898,1959],
    ['PitTank',1932,1959],['LowerHouse',1932,1959],['Windpump',1932,1959],
    ['SwimmingPool',1974,1987],['PrintingWorks',1974,1987],['Library',1987,2027],
    ['RoadsideCottage',1871,1967],['GardenCourt',1932,1959],['SouthCourt',1939,1959],['Cubicles',1942,1959]]){
    assert.equal(models.has(name),year>=a&&year<b,name+' at '+year);
  }
  const ways=new Set(town.lines.map(a=>a.i));
  assert.equal(ways.has(1033061297),year>=1974);
  assert.equal(ways.has(32880819),year>=1974);
  assert.equal(ways.has(8125852),year>=1995);
  assert.equal(ways.has(55338995),year>=2006);
  assert.equal(ways.has(224543235),year>=1995);
  assert.equal(town.homes.some(h=>h.x===328.3&&h.y===-242),year>=1898&&year<1972);
  if(year>=1849){
    assert.ok(railBed(634)-town.ground(634,-361)>7);
    if(year>=1973)assert.ok(railBed(811)-town.ground(811,-415)>4.3);
    for(let x=575;x<845;x++)assert.ok(Math.abs(railBed(x)-railBed(x-1))<.011);
    assert.ok(gradeTerrain(634,-361,2.51)===2.51);
  }
  if(year===1959)assert.ok(!town.homes.some(h=>h.x>716&&h.x<820&&h.y>0&&h.y<130&&h.ty!=='shed'));
  if(year===1967){
    for(const x of [778.4,782.6])assert.ok(town.trees.some(t=>Math.abs(t.x-x)<.001),'tree '+x);
    assert.ok(!town.homes.some(h=>h.x>718&&h.x<765&&h.y>50&&h.y<135));
  }
  const parts=town.lines.filter(a=>a.i===31671357);
  assert.equal(parts.length,year<1965?0:year<1967?1:2);
  for(const prop of town.props)assert.ok(inventory.dimensions[prop.model],prop.model);
}
const pond=scene=>scene.areas.find(a=>a.k==='wet'&&a.p[0]===971);
assert.ok(pond(terrain(data,1959,'normal'))&&!pond(terrain(data,1959,'dry')));
console.log('Dated school, street, railway, water and road geometry passed');

import {sheetFrame,fitSheet,registered,byPlace,scanTitle,registration,surveyMenu} from '../map/src/surveys.js';
assert.equal(registered.length,56);
for(const p of R.places){
  assert.ok(byPlace(p.id).length>0,p.id);
  assert.ok(!surveyMenu(read('#place='+p.id)).body.includes('undefined'));
}
assert.equal(read('#sheet=__proto__').scan,'');
for(const img of registered){
  const frame=sheetFrame(img.id);
  const s=read('#sheet='+img.id+'&fade=11&compare=1898');
  assert.equal(s.scan,img.id);
  assert.equal(s.v.pitch,90);
  assert.equal(s.compare,false);
  assert.equal(s.fade,11);
  assert.equal(s.v.year,fitSheet(img.id)[5]);
  assert.equal(encode(s),encode(read(encode(s))));
  assert.ok(img.places.includes(s.id)&&scanTitle(img.id).length>0);
  assert.ok(!registration(s).body.includes('undefined'));
  assert.ok(registration(s).body.includes(img.original));
  const p=frame.at(0,0),q=frame.at(1,1);
  assert.ok(p[0]<q[0]&&p[1]>q[1]);
  assert.ok(Math.abs(p[0]+q[0]-frame.x*2)<1e-7);
  assert.ok(Math.abs(p[1]+q[1]-frame.y*2)<1e-7);
  assert.ok(frame.s.max_m<(frame.s.kind==='county'?11.3:1.1));
  assert.ok(registration(s).body.includes(frame.s.kind==='county'?'pairs of landmarks':'line readings'));
  assert.ok(!registration(s).body.includes('href=""'));
}
const [ex,ny]=sheetFrame('courts-1967').at(.5,.5);
assert.ok(Math.hypot(ex-813.84,ny-777.46)<.05);
const [sx,sy]=sheetFrame('school-1938-additions').at(240/469,271/513);
assert.ok(Math.hypot(sx-784,sy-779)<20);
console.log('56 source-aligned overlays and permanent links passed');
