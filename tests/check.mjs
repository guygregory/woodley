import {strict as assert} from 'node:assert';
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import * as R from '../map/src/collection.js';
import {forActivity,sceneFor} from '../map/src/closeups.js';
import {scenePins,reading,arrange} from '../map/src/scene-pins.js';
import pins from '../research/data/scene-pins.json' with {type:'json'};
import {livePlans} from '../map/src/labels.js';
import {project,limits} from '../map/src/projection.js';
import {read,encode,position,fromPosition} from '../map/src/state.js';
import {support} from '../map/src/panels.js';
import {railBed,gradeTerrain} from '../map/src/rail.js';
import {archGrid} from '../map/src/arch-grid.js';
import {suspension,roadLevel} from '../map/src/traffic.js';
import scenes from '../research/data/scenes.json' with {type:'json'};
import {landmarks,evidenceClue} from '../map/src/notes.js';
import {terrain,levels} from '../map/src/geo.js';
import {greenPoint} from '../map/src/green.js';
import green from '../map/data/rivermead-green.json' with {type:'json'};
import {pictures,projector,teacher,factPage,detail,trailPage} from '../map/src/exhibits.js';
import {OrthographicCamera,Vector3} from 'three';

for(let i=1820;i<=2027;i++)assert.equal(fromPosition(position(i)),i);
assert.equal(read('#year=2026').v.year,2026);
assert.equal(read('#year=9999').v.year,2027);
assert.equal(read('#place=__proto__').id,'school');
assert.equal(read('#event=accident').event,undefined);
assert.deepEqual([read('#place=george').id,read('#place=george').pair],['bridge','tables']);
assert.ok(!R.place.has('george')&&!R.place.has('triangle'));
for(const name of ['triangle','showcase']){
  const {id,v}=read('#place='+name);
  assert.deepEqual([id,v.x,v.y,v.year],['showcase',765,-619,2027]);
}
assert.equal(read('#place=george&view=476530,171420,56,0,62').v.x,530);
assert.equal(read('#pair=playground').v.year,2027);
assert.equal(read('#pair=playground').other,1967);
assert.equal(read('#pair=cinema').other,2027);
assert.equal(read('#pair=cinema&year=2027').other,1996);
assert.equal(read('#pair=cinema').v.year,1996);
assert.equal(read('#pair=five-guys').v.year,2027);
assert.equal(read('#pair=five-guys').other,2017);
assert.equal(read('#pair=five-guys&year=2017').other,2027);
assert.equal(R.story('showcase',2025,'five-guys').id,'restaurant-shell');
assert.equal(R.story('showcase',2026,'five-guys').id,'drive-opens');
assert.equal(R.story('showcase',2027,'five-guys').id,'drive-opens');
assert.deepEqual(R.picture.get('five-guys').panels.map(R.displayYear),[2017,2027]);
assert.equal(R.event.get('drive-opens').start_year,2026);
assert.equal(R.event.get('play-letter').start_year,2026);
assert.ok(R.history.every(h=>h.start_year<=2026));
assert.ok(R.evidence.filter(q=>q.years.includes(2026)).every(q=>q.years.includes(2027)));
for(const key of ['cinema','five-guys','playground']){
  const html=pictures(read('#pair='+key)).body;
  for(const p of R.picture.get(key).panels){
    if(!p.model)continue;
    assert.ok(html.includes(p.model+'.webp'));
    assert.ok(R.picture.has(p.model_pair||p.model));
    assert.equal(readFileSync('map/assets/'+p.model+'.webp').toString('ascii',8,12),'WEBP');
  }
}
for(const p of R.places){
  let year=0;
  const v=R.asView(R.cameras[p.id]);
  for(const [from,pair,id,text] of R.accounts[p.id]){
    assert.ok(from>year&&from<=2027);year=from;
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
assert.equal(R.trails.length,8);
assert.deepEqual(R.trails.find(t=>t.id==='shapes').cards,['circle','cinema','five-guys']);
assert.ok(trailPage(read('#trail=shapes'),'shapes').body.includes('classroom/shapes.pdf'));
for(const t of R.trails)for(let j=0;j<t.cards.length;j++){
  const s=read('#trail='+t.id+'&step='+(j+1));
  assert.equal(read(encode(s)).pair,t.cards[j]);
  assert.ok(trailPage(s,t.id).body.includes('Start trail'));
}
for(const e of R.history)assert.ok(factPage(read(),e.id).body.includes('Source records'));
console.log(`Camera projection, 208 years, 10 histories, ${R.picture.size} picture pairs, eight trails and source records passed`);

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
for(const p of R.places)for(const year of Array.from({length:R.maxYear-R.minYear+1},(_,i)=>1820+i)){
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
const ground=levels(values,2027);
// D77 has a six and a five facing across one yard. The older court
// across the road has different divisions and starts in another year.
const {WestGarages,SouthTerrace,NorthTerrace,GreenFront,SouthAddition}=green.groups;
const [west,east]=WestGarages.plots;
assert.deepEqual(WestGarages.plots.map(p=>[p[2],p[8]]),[[90,6],[-90,5]]);
assert.ok(east[0]-west[0]-(east[6]+west[6])/2>6);
for(const [u,v,rot,level,,w,d,,count] of WestGarages.plots){
  assert.ok(Math.abs(v-w/2-49.26)<.01);
  for(let i=0;i<count;i++){
    const threshold=greenPoint(u+Math.sign(rot)*(d/2+.28),v-w/2+w*(i+.5)/count);
    assert.ok(Math.abs(ground(...threshold)-level)<.13,'garage threshold above or below yard');
  }
}
assert.deepEqual(SouthTerrace.plots.map(p=>[p[2],p[8]]),[[180,4],[180,2]]);
assert.deepEqual(NorthTerrace.plots.map(p=>[p[2],p[8]]),[[0,3],[0,2]]);
for(const {plots:[a,b]} of [SouthTerrace,NorthTerrace]){
  assert.ok(Math.abs(b[1]-a[1]-4)<.2,'stagger in R25');
  assert.ok(Math.abs(a[0]+a[5]/2-b[0]+b[5]/2)<.01,'shared party wall');
}
const [[blockX,blockY,,,,,depth],[pairX,,,,,pairWidth]]=SouthTerrace.plots;
const [[frontX,frontY,,,,,projection]]=GreenFront.plots;
const [[wingX,,,,,wingWidth]]=SouthAddition.plots;
// A neighbouring consent did not result in building work. Keep the
// third original doorway clear between the projected front rooms.
for(const {plots} of Object.values(green.groups))for(const [x,y,,,kind,w] of plots){
  if(kind==='front'&&y<10)assert.ok(Math.abs(x-2.45)>w/2,'unchanged frontage beside the rooflights');
}
assert.ok(frontX>blockX&&Math.abs(frontY-projection/2-blockY-depth/2)<.05);
assert.ok(Math.abs(wingX-wingWidth/2-pairX-pairWidth/2)<.05);
assert.deepEqual(Object.keys(pins),scenes.map(s=>s.id));
const kinds=new Set();
for(const f of scenes){
  const points=scenePins(f);
  assert.ok(points.length<=4,'Keep the picture uncluttered');
  for(const w of [282,320,352,630,974]){
    const height=Math.round(w/1.65);
    for(const split of [0,15,35,50,63,88,100]){
      const tabs=[{x:9,y:9,w:54,h:28},{x:w-63,y:9,w:54,h:28}].filter((t,i)=>i?split<80:split>20);
      const spots=arrange(f,split,w,height,tabs);
      if(split===50)assert.ok(spots.some(Boolean),f.id+' no pins in the starting split');
      for(const [i,spot] of spots.entries()){
        const earlier=points[i].year===f.years[0];
        if(split===0||split===100)assert.equal(Boolean(spot),earlier===(split===100),f.id+' missing in whole-year view');
        if(!spot)continue;
        assert.ok(earlier?points[i].x<split:points[i].x>split);
        assert.ok(spot.u>=22&&spot.u<=w-22&&spot.v>=22&&spot.v<=height-22);
        for(const q of spots.slice(0,i).filter(Boolean))
          assert.ok(Math.abs(q.u-spot.u)>=43.99||Math.abs(q.v-spot.v)>=43.99,f.id+' overlapping touch targets');
      }
    }
  }
  assert.deepEqual(new Set(points.map(p=>p.year)),new Set(f.years),f.id);
  assert.equal(new Set(points.map(p=>p.title)).size,points.length,f.id);
  for(const [i,pin] of points.entries()){
    assert.ok(pin.x>=9&&pin.x<=91&&pin.y>=16&&pin.y<=87,f.id);
    assert.ok(pin.title&&pin.text.length>30&&pin.text.length<=180,f.id);
    assert.ok(['record','estimate','artist'].includes(pin.kind),f.id);
    kinds.add(pin.kind);
    const doc=R.link.get(pin.source);
    assert.ok(doc?.url.startsWith('https://')||doc?.url.startsWith('http://'),pin.source);
    assert.ok(f.refs.includes(pin.source)||f.assets.some(([k])=>R.asset.get(k).source===pin.source),f.id+' '+pin.source);
    if(pin.image)assert.ok(f.assets.some(([k])=>k===pin.image),pin.image);
    const text=reading(f,i);
    assert.ok(!text.includes('undefined')&&text.includes(pin.source),pin.title);
  }
}
assert.equal(kinds.size,3);
console.log(Object.values(pins).flat().length+' picture anchors linked to both dates and their sources');
assert.ok(ground(784,778)>9&&ground(784,778)<16);
// Both resolutions of the Blender exporter use this web terrain patch.
// No cracks, duplicate corners, reversed triangles or hanging edge vertices.
const tile={e:400,n:-200};
assert.equal(archGrid(tile,64,1848),null);
for(const rows of [32,64]){
  const {positions:p,indices:q}=archGrid(tile,rows,1959);
  const edges=new Map();
  let area=0;
  for(let i=0;i<q.length;i+=3){
    const [a,b,c]=q.slice(i,i+3).map(k=>2*k);
    const w=(p[b+1]-p[a+1])*(p[c]-p[a])-(p[b]-p[a])*(p[c+1]-p[a+1]);
    assert.ok(w>0);area+=w/2;
    for(const [l,r] of [[a,b],[b,c],[c,a]]){
      const edge=[Math.min(l,r),Math.max(l,r)].join(',');
      edges.set(edge,(edges.get(edge)||0)+1);
    }
  }
  assert.equal(area,1);
  let boundary=0;
  for(const [key,count] of edges){
    if(count===2)continue;
    assert.equal(count,1);
    const [a,b]=key.split(',').map(Number);
    assert.ok([0,1].some(i=>p[a+i]===p[b+i]&&[0,1].includes(p[a+i])));
    boundary++;
  }
  assert.equal(boundary,4*rows);
  for(const year of [1849,1959,2027]){
    const g=levels(values,year);
    // Check every triangle touching the usable road and splayed verges.
    for(let i=0;i<q.length;i+=3){
      const pts=q.slice(i,i+3).map(k=>{
        const x=400+200*p[2*k],y=-200-200*p[2*k+1],e=x-562.464,n=y+341.064;
        const u=Math.abs(.96825*e-.25002*n),v=.96825*n+.25002*e;
        const inside=Math.abs(v)<11.4&&u<3.72+.579*Math.max(0,Math.abs(v)-4.6);
        return {inside,rise:g(x,y)-(6.314+.011*v+.008*u)};
      });
      if(pts.some(t=>t.inside))assert.ok(pts.every(t=>t.rise<.13),'terrain in the low arch');
    }
  }
}
for(const [year,x,y,angle] of [[1965,761.17,-14.56,138.46],[1974,777.33,23.36,-120.56]]){
  const g=levels(values,year),a=(angle+90)*Math.PI/180,scale=.943;
  const fit=suspension(year<1974?'SaloonDetail':'EstateDetail',x,y,a,scale,scale,g);
  assert.ok(fit);
  for(const s of [-1,1])for(const t of [-1,1]){
    const u=s*(year<1974?1.429:1.492)*scale,v=t*(year<1974?.751:.801)*scale;
    const z=roadLevel(g,x+u*Math.cos(a)-v*Math.sin(a),y+u*Math.sin(a)+v*Math.cos(a));
    assert.ok(Math.abs(z-fit.z-u*Math.sin(fit.pitch)-v*Math.sin(fit.roll)*Math.cos(fit.pitch))<.04);
  }
}
assert.equal(suspension('Car',0,0,0,1,1,(x,y)=>4+x*.39),null);
console.log('Arch, stitched terrain, contact with sloping drives and steep bank exclusion passed');
for(const pair of R.evidence){
  const candidates=forActivity(pair.id);
  assert.ok(candidates.length>=1&&candidates.every(f=>f.place===pair.place),pair.id);
  const chosen=sceneFor(read('#pair='+pair.id));
  assert.ok(candidates.some(f=>f.id===chosen),pair.id+' → '+chosen);
}
// Project the exported bounds on the axis across the bridge. The landing
// extends past the roof, so the mesh centre differs from its grid origin.
function bankClearance(deck,site){
  const a=deck.yaw*Math.PI/180,b=(site.yaw-deck.yaw)*Math.PI/180;
  const [e,n]=deck.xy,[x,y]=site.xy,[dx,dy]=site.bounds;
  const [w,d]=inventory.dimensions[site.model];
  const centre=(y-n)*Math.cos(a)-(x-e)*Math.sin(a)+dx*Math.sin(b)+dy*Math.cos(b);
  const half=(w*Math.abs(Math.sin(b))+d*Math.abs(Math.cos(b)))/2;
  return centre-half-deck.bounds[1]-inventory.dimensions[deck.model][1]/2;
}
function checkGreen(town){
  const spines=town.lines.filter(l=>l.k==='greenPath');
  const doors=town.lines.filter(l=>l.k==='doorPath'||l.k==='brickPath');
  const trunks=town.trees.filter(t=>t.kind===8||t.kind===9);
  const lamps=town.props.filter(t=>t.model==='PathLight');
  const built=town.year>=1974;
  assert.deepEqual([spines.length,doors.length,trunks.length,lamps.length],
    built?[1,11,2,1]:[0,0,0,0],town.year+' path and frontages');
  // A pair on different building lines. Keep the modern colours off the
  // earlier stages and clear of the other nine front doors.
  for(const [model,u,v,path] of [
    ['RedEntry',6.2,7.54,'brickPath'],['CharcoalEntry',3.796,4.54,'doorPath']
  ]){
    const entries=town.props.filter(p=>p.model===model);
    assert.equal(entries.length,town.year===2027?1:0,model+' in '+town.year);
    for(const entry of entries){
      const [x,y]=greenPoint(u,v);
      assert.ok(Math.hypot(x-entry.x,y-entry.y)<.005,model+' must sit on the brick face');
      assert.equal(entry.z,10.57);
      assert.ok(doors.some(l=>l.k===path&&Math.hypot(x-l.p[0],y-l.p[1])<.16),
        model+' needs the matching entrance path');
    }
  }
  if(!built)return;
  const [main]=spines;
  // Distance and side of the closest segment, including the kink at the lamp.
  function offset({p},x,y){
    let best=Infinity;
    for(let i=2;i<p.length;i+=2){
      const dx=p[i]-p[i-2],dy=p[i+1]-p[i-1],a=x-p[i-2],b=y-p[i-1];
      const t=Math.max(0,Math.min(1,(a*dx+b*dy)/(dx*dx+dy*dy)));
      const dist=Math.hypot(a-t*dx,b-t*dy);
      if(dist<Math.abs(best))best=(dx*b-dy*a<0?-1:1)*dist;
    }
    return best;
  }
  assert.ok(offset(main,trunks[0].x,trunks[0].y)*offset(main,trunks[1].x,trunks[1].y)<0,
    'the shared path must pass between the two trunks');
  // Exclude the former perimeter loop even if it returns as a normal walk.
  const centre=greenPoint(5,16.5);
  assert.ok(!town.lines.some(l=>l.k==='walk'&&Math.abs(offset(l,...centre))<8),
    'no parallel perimeter path through the green');
  for(const {p} of doors){
    assert.ok(Math.abs(offset(main,p.at(-2),p.at(-1)))<.01,'a door path stops short');
  }
  for(const {x,y,kind} of [...trunks,...lamps])for(const line of [main,...doors]){
    assert.ok(Math.abs(offset(line,x,y))>line.width/2+(kind ? .44 : .11),
      'keep trunks and lamp off the path in '+town.year);
  }
}

const previous=new Map();
let continuity=0;
for(let year=1820;year<=2027;year++){
  const town=terrain(data,year,year===2007?'flood':'normal');
  for(const {id,camera,years} of scenes)if(years.includes(year)){
    const [x,y,z]=camera.eye;
    assert.ok(z-town.ground(x,y)>.5,id+' lens below ground in '+year);
  }
  assert.equal(town.grid.length,256);
  for(const p of R.places)assert.ok(Number.isFinite(town.ground(p.easting-476000,p.northing-172000)));
  checkGreen(town);
  const models=new Set(town.sites.map(i=>i.model));
  assert.equal(models.size,town.sites.length,'Duplicate landmark in '+year);
  const expected=inventory.sites.filter(v=>year>=v.start&&year<(v.end||2028));
  assert.deepEqual(models,new Set(expected.map(s=>s.model)),year+' landmark set');
  for(const s of town.sites){
    const level=s.level??town.ground(...s.xy);
    const current=[...s.xy,level,s.yaw,...town.inventory.dimensions[s.model]];
    assert.ok(current.every(Number.isFinite),s.model);
    if(previous.has(s.model)){
      assert.deepEqual(previous.get(s.model),current,s.model+' changed without a new phase in '+year);
      continuity++;
    }
    previous.set(s.model,current);
  }
  assert.equal(models.has('SeniorSchool'),year>=1939);
  if(year>=1974)for(const [x,y] of [[710.6,154.8],[721.6,157.5]]){
    assert.ok(!town.homes.some(h=>Math.hypot(h.x-x,h.y-y)<.6),'duplicate garage block');
  }
  assert.equal(models.has('StationForecourt'),year>=2023);
  assert.equal(models.has('LinesideRange'),year>=1987);
  assert.equal(models.has('BedShrubs'),year>=2024);
  for(const key of ['Refill','ParadeBoards','OakwoodBeds','EastBox','WestBox','RightSeat','LeftSeat','LowTable'])
    assert.equal(models.has(key),year>=2025,key+' at '+year);
  assert.equal(models.has('Cinema'),year>=1996);
  for(const part of ['FiveGuys','RestaurantPole','HeightBar','OrderLanes'])
    assert.equal(models.has(part),year>=2025,part+' at '+year);
  assert.equal(models.has('DinerFence'),year===2025);
  assert.equal(models.has('DriveGuide'),year>=2026);
  assert.equal(models.has('DinerBins'),year>=2026);
  assert.equal(town.lines.some(l=>l.i===72625271),year>=1996&&year<2025);
  assert.equal(town.lines.some(l=>l.i===443654374),year>=1997&&year<2025);
  assert.equal(livePlans({v:{year}}).some(q=>q.id==='restaurant-solar'),year>=2025);
  if(year>=2025){
    const unit=town.sites.find(q=>q.model==='FiveGuys');
    assert.deepEqual(unit.xy,[696.58,-551.79]);
    assert.equal(unit.level,4.955);
    assert.ok(Math.abs(town.ground(694.31,-562.44)-4.725)<.012);
    assert.ok(Math.abs(town.ground(707.47,-546.43)-3.83)<.012);
    const cars=town.props.filter(p=>p.model==='Car');
    assert.equal(cars.some(p=>Math.hypot(p.x-691.4,p.y+559.1)<1),year>=2026);
    for(const car of cars){
      const theta=unit.yaw*Math.PI/180;
      const x=car.x-unit.xy[0],y=car.y-unit.xy[1];
      const u=x*Math.cos(theta)+y*Math.sin(theta),v=y*Math.cos(theta)-x*Math.sin(theta);
      assert.ok(Math.abs(u)>13.5||Math.abs(v)>6.26,'vehicle inside the restaurant');
    }
  }
  assert.equal(models.has('OriginalLetters'),year>=1996&&year<2015);
  assert.equal(models.has('UpperScreens'),year>=2002);
  assert.equal(models.has('CinemaLetters'),year>=2015);
  assert.equal(models.has('SideSigns'),year>=2022);
  assert.ok(!town.homes.some(b=>Math.hypot(b.x-694.3,b.y+445.2)<1));
  assert.equal(town.lines.some(l=>l.i===72625259),year>=1996);
  assert.equal(town.areas.some(a=>a.k==='parking'&&Math.hypot(a.p[0]-600.1,a.p[1]+429.5)<1),year>=1996);
  assert.ok(!('Goal' in inventory.dimensions)&&!town.props.some(v=>v.model==='Goal'));
  assert.equal(town.props.some(v=>v.model==='PlayFenceEast'),year>=2019);
  assert.equal(town.props.some(v=>v.model==='PlayFenceWest'),year>=2025);
  for(const key of ['ClimbingNet','YellowBar','MiddleGazebo'])assert.equal(models.has(key),year>=2019,key);
  for(const key of ['PlayTunnels','TyreSteps','PlayTower','PlayBoat','FieldShelter','SchoolPanels','EastGazebo','WestGazebo'])assert.equal(models.has(key),year>=2025,key);

  for(const [name,first] of [['TheGeorge',1820],['InnReturn',1820],['InnPorch',2010],
    ['GardenWillow',2000],['InnNorth',1999],['InnSign',2015],['TimberScreen',2022],['Courtyard',2023],['InnDeck',2019]]){
    assert.equal(models.has(name),year>=first,name);
  }
  for(const [name,first] of [['CrossingRail',2021],['BusStop',2021],['TrafficLights',2007],['SignalArm',2007],['ParkLight',1996],['KeepLeft',2016],['WarningPlate',2022]])
    assert.equal(town.props.some(v=>v.model===name&&(name!=='BusStop'||v.x>875&&v.x<905&&v.y< -600)),year>=first,name);
  // Different stops on the Reading Road and station sites.
  assert.equal(town.props.some(v=>v.model==='BusStop'&&v.x>1160&&v.y< -480),year>=2015&&year<2021||year>=2023);
  assert.equal(town.props.some(v=>v.model==='TownBus'),year>=2015&&year<2021||year>=2024);
  assert.equal(models.has('LowArch'),year>=1849);
  assert.equal(models.has('QuarterPost'),year>=1959);
  assert.equal(models.has('ArchPlates'),year>=2017);
  assert.equal(models.has('RailOverRoad'),year>=1973);
  assert.equal(models.has('WharfedaleBridge'),year>=2011);
  assert.equal(models.has('DeckWorks'),year>=2021&&year<2023);
  assert.equal(models.has('UpperDeck'),year>=2023);
  assert.equal(models.has('BusShelter'),year>=2023);
  assert.equal(town.props.some(v=>v.model==='CarDetail'&&v.z===7.293),year>=2024);
  assert.equal(models.has('RiversideTables'),year>=2007&&year<2023);
  assert.equal(models.has('RiverFence'),year>=2000&&year<2019);
  assert.equal(models.has('Stable'),year>=1871&&year<1999);
  const decks=['Turnpike','FirstWidening','WideCrossing','GreenRail','LoddonBridge'];
  assert.deepEqual(decks.filter(m=>models.has(m)),[decks[[1918,1938,2007,2014].filter(t=>t<=year).length]]);
  const deck=town.sites.find(s=>decks.includes(s.model));
  for(const name of ['BoatHouse','RowingBoat']){
    const site=town.sites.find(s=>s.model===name);
    assert.equal(!!site,year>=1871&&year<1938,name+' at '+year);
    if(site)assert.ok(bankClearance(deck,site)>0,name+' overlaps '+deck.model+' in '+year);
  }
  assert.equal(models.has('BrickRailwayArch'),year>=1849);
  assert.equal(models.has('RivermeadFarm'),year>=1959&&year<1974);
  assert.equal(models.has('TriangleStation'),year>=1986);
  assert.equal(models.has('GoodCompanions'),year>=1956);
  assert.equal(town.areas.some(a=>a.k==='flood'),year===2007);
  assert.ok(!Array.from(models).some(k=>/canopy/i.test(k)));
  for(const [name,a,b] of [['WestBlock',1959,2014],['WestRange',1967,2000],['TwoCourts',1959,1974],
    ['GarageCourts',1967,2028],['WestGarages',1974,2028],['NorthTerrace',1974,2028],
    ['SouthTerrace',1974,2028],['EarlierFronts',2013,2028],['GreenFront',2018,2028],
    ['NorthAddition',2018,2028],['OldLeanTo',2016,2025],['SouthAddition',2025,2028],
    ['GardenRoom',2025,2028],
    ['SmallHall',2000,2028],['EarlierFront',1939,2005],['SouthExtensions',2005,2028],
    ['AddingtonEast',1974,2012],['AddingtonNorth',1974,2012],['EastPortable',2006,2012],
    ['LinkedRoom',2006,2012],['GlassRoof',2025,2028],['PlayHouse',2025,2028],
    ['LanesEast',1871,1950],['LanesWest',1871,1950],['LanesSouth',1871,1932],['Plot416',1898,1959],
    ['PitTank',1932,1959],['LowerHouse',1932,1959],['Windpump',1932,1959],
    ['SwimmingPool',1974,2028],['PrintingWorks',1966,1986],['Library',1986,2028],
    ['PoolWater',1974,1986],['FormerBasin',2021,2028],['RoofPanels',2022,2028],
    ['Cooperative',1959,1974],['WiderShop',1974,2009],['GarageRow',1966,2009],
    ['MarketStore',2011,2028],['ParadeHip',1986,2026],['ParadeWorks',2026,2028],
    ['CornerFrames',1956,2023],['PubGarden',2019,2028],['CornerRefit',2023,2028],
    ['RoadsideCottage',1871,2028],['FostersPair',1871,2028],['CottageWing',1967,2028],['FostersPorch',2019,2028],['GardenCourt',1932,1959],['SouthCourt',1939,1959],['Cubicles',1942,1959]]){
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
assert.equal(previous.size,inventory.sites.length);
console.log(continuity,'year-to-year landmark placements and dimensions matched');
const pond=scene=>scene.areas.find(a=>a.k==='wet'&&a.p[0]===1007);
assert.ok(pond(terrain(data,1959,'normal'))&&!pond(terrain(data,1959,'dry')));
console.log('Dated school, street, railway, water and road geometry passed');

import {sheetFrame,fitSheet,registered,byPlace,scanTitle,registration,surveyMenu} from '../map/src/surveys.js';
const questions=JSON.parse(file('surveys/clues.json'));
assert.equal(registered.length,Object.keys(questions).length);
assert.ok(registered.length>=59);
assert.equal(read('#clue=on').hunt,false);
for(const p of R.places){
  assert.ok(byPlace(p.id).length>0,p.id);
  assert.ok(!surveyMenu(read('#place='+p.id)).body.includes('undefined'));
}
assert.equal(read('#sheet=__proto__').scan,'');
for(const img of registered){
  const frame=sheetFrame(img.id);
  const close=sheetFrame(img.id,true),crop=questions[img.id];
  const ask=read('#sheet='+img.id+'&clue=on&found=on');
  assert.ok(ask.hunt&&!ask.found&&ask.fade===100);
  assert.ok(read(encode({...ask,found:true})).hunt&&!read(encode({...ask,found:true})).found);
  assert.equal(ask.v.pitch,90);
  assert.ok(registration(ask).body.includes(crop.download));
  const [u,v,sw,sh]=img.region_px,[a,b,w,h]=crop.region_px;
  for(const [r,t] of [[0,0],[.5,.5],[1,1]]){
    const [x,y]=close.at(r,t),[e,n]=frame.at((a+r*w-u)/sw,(b+t*h-v)/sh);
    assert.ok(Math.hypot(x-e,y-n)<1e-6);
  }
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
console.log(registered.length,'source-aligned overlays and permanent links passed');
