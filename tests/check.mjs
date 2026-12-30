import {strict as assert} from 'node:assert';
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import * as R from '../map/src/collection.js';
import {project,limits} from '../map/src/projection.js';
import {read,encode,position,fromPosition} from '../map/src/state.js';
import {terrain,levels} from '../map/src/geo.js';
import {pictures,projector,teacher,factPage,detail,trailPage} from '../map/src/exhibits.js';
import {OrthographicCamera,Vector3} from 'three';

for(let i=1820;i<=2026;i++)assert.equal(fromPosition(position(i)),i);
assert.equal(read('#year=9999').v.year,2026);
assert.equal(read('#place=__proto__').id,'school');
assert.equal(read('#event=accident').event,undefined);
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
console.log('Camera projection, 207 years, 11 histories, 24 picture pairs, seven trails and source records passed');

const file=n=>readFileSync('map/'+n);
const inventory=JSON.parse(file('models/inventory.json'));
const unpack=n=>gunzipSync(file('data/'+n+'.gz'));
const buf=unpack('relief.bin');
const values=new Int16Array(buf.buffer,buf.byteOffset,buf.byteLength/2);
for(let i=1025*1025;i<values.length;i++)values[i]+=values[i-1025*1025];
const data={inventory,values};
for(const k of ['areas','lines','trees','buildings'])data[k]=JSON.parse(unpack(k+'.json'));
const ground=levels(values,2026);
assert.ok(ground(784,778)>9&&ground(784,778)<16);
for(const year of [...R.stops,1849,1938,1972,1973,1984,2003,2014]){
  const town=terrain(data,year,year===2007?'flood':'normal');
  assert.equal(town.grid.length,256);
  for(const p of R.places)assert.ok(Number.isFinite(town.ground(p.easting-476000,p.northing-172000)));
  const models=new Set(town.sites.map(i=>i.model));
  assert.equal(models.has('SeniorSchool'),year>=1939);
  assert.equal(models.has('BrickRailwayArch'),year>=1849);
  assert.equal(models.has('RivermeadFarm'),year>=1959&&year<1974);
  assert.equal(models.has('TriangleStation'),year>=1986);
  assert.equal(models.has('GoodCompanions'),year>=1956);
  assert.equal(town.areas.some(a=>a.k==='flood'),year===2007);
  assert.ok(!Array.from(models).some(k=>/canopy/i.test(k)));
  const parts=town.lines.filter(a=>a.i===31671357);
  assert.equal(parts.length,year<1965?0:year<1967?1:2);
  for(const prop of town.props)assert.ok(inventory.dimensions[prop.model],prop.model);
}
const pond=scene=>scene.areas.find(a=>a.k==='wet'&&a.p[0]===971);
assert.ok(pond(terrain(data,1959,'normal'))&&!pond(terrain(data,1959,'dry')));
console.log('Dated school, street, railway, water and road geometry passed');

import {sheetFrame,fitSheet,registered,byPlace,scanTitle,registration,surveyMenu} from '../map/src/surveys.js';
assert.equal(registered.length,36);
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
  assert.ok(frame.s.max_m<1.1);
}
const [ex,ny]=sheetFrame('courts-1967').at(.5,.5);
assert.ok(Math.hypot(ex-813.84,ny-777.46)<.05);
console.log('36 source-aligned overlays and permanent links passed');
