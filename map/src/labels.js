import {pieces} from './footprints.js';
import {event,footnotes,places,place,shortPlaces,pad,story} from './collection.js';
import {RAD,clamp} from './geo.js';
import {$,esc,act,put} from './html.js';

const colloquial={
  school:y=>y<1938?'Future school site':y<1939?'School site':y<1944?'Woodley Senior School':y<1970?'Secondary school':y<1973?'School site':'Rivermead Primary',
  companions:y=>y<1956?'Future pub site':'Good Companions',
  fields:()=> 'Triangle Fields',bridge:()=> 'Loddon Bridge',
  showcase:y=>y<1974?'Reading Road':y<1996?'Reading Road roundabout':'Showcase Roundabout',
  road:y=>y<1932?'Future road site':y<1959?'Gravel pit':y<1965?'Rivermead Farm':'Rivermead Road',
  precinct:y=>y<1965?'Future precinct':'Shopping precinct',
  crockhamwell:()=> 'Crockhamwell Road',
  library:y=>y<1986?'Future library site':'Woodley Library',
  oakwood:y=>y<2004?'Future centre site':'Oakwood Centre'
};
const lift={school:8,companions:9,library:7,oakwood:9};
export function anchor(id,y){
  const p=place.get(id);
  if(id==='road'&&y<1965)return y<1959?[758,159,0]:[734,-14,6];
  if(id==='school')return [782,793,y>=1939?7.5:0];
  if(id==='companions')return [575,459,y>=1956?8:0];
  if(id==='precinct')return [140,1200,0];
  if(id==='library')return [255.68,1214.36,y>=1986?6:0];
  if(id==='oakwood')return [221,1359,y>=2004?8:0];
  if(id==='bridge')return [552,-473,3];
  return [p.easting-476000,p.northing-172000,lift[id]||0];
}
// Hand-set reading points. A label links the pupil to a picture question or
// to the relevant year. Labels outside a period cannot leak into that view.
const stops=[
  ['Tennis courts',885.3,798.5,2,1959,1974,'courts'],
  ['Adventure playgrounds',773,741,2,2025,0,'playground'],
  ['Playing field',800,706,0,1939,0,'courts'],
  ['The chapel',668.4,965.64,9.68,1834,1982,'appears'],
  ['Former chapel',668.4,965.64,9.68,1982,0,'appears'],
  ['New Farm',623.78,898.35,8,1871,1898,'appears'],
  ['Lane’s Farm',623.78,898.35,8,1898,1950,'appears'],
  ['Cedar Place',634.5,909.6,7.6,1979,0,'appears'],
  ['Addington',821,838,6,1974,2009,'older'],
  ['Addington Gardens',854,836,3,2013,0,'older'],
  ['Gravel pit',758,159,0,1932,1959,'pit'],
  ['Windpump',706.3,32.6,9,1932,1959,'pit'],
  ['Tank',757.1,62.7,2,1932,1959,'pit'],
  ['Rivermead Farm',734,-14,6,1965,1974,'name'],
  ['Builder’s yard',779,169,6,1959,1974,'gap'],
  ['Timber yard',779,169,5.5,1974,2002,'gap'],
  ['Carpenters Close',780,173,7.51,2002,0,'gap'],
  ['Rivermead Open Space',788,52,1.37,2003,0,'trees'],
  ['Tree symbols',780,109,5,1967,1968,'trees'],
  ['New Road',308,-257,4,1898,1972,'ramps'],
  ['Telephone box',585.4,431.9,2.7,1959,1987,'telephone'],
  ['Tea gardens',581,-610,10,1928,1959,'tea'],
  ['Diving boards',556,-639,3,1939,1959,'tea'],
  ['Changing cubicles',616,-666,3,1942,1959,'tea'],
  ['Plant nursery',656,-724,6,1991,2000,'nursery'],
  ['Winnersh Garden Centre',652,-724,7,2000,0,'nursery'],
  ['House with dormers',636,-623,10,2000,0,'nursery'],
  ['Low arch',562,-341,7,1849,0,'arch'],
  ['Milepost',568.63,-346.04,6.69,1959,0,'arch'],
  ['Railway bridge',634,-361,10,1849,0,'crossings'],
  ['High road',765,-325,14,1974,0,'ramps'],
  ['Reading Road',900,-606,1,1974,0,'circle'],
  ['The Bader Way roundabout',950,-126,1,1995,0,'arrows'],
  ['Winnersh Triangle station',1089,-531,5,1986,0,'platform'],
  ['Ticket office',1178,-559,5.14,1986,0,'platform'],
  ['Farm lane',1190,-590,6,1871,1986,'platform'],
  ['Path under the tracks',1191,-590,5.72,1986,0,'platform'],
  ['The Moor',1039,210,0,1932,0,'pit-or-pond'],
  ['Glowworm Garage',473.5,-452.5,5.9,1939,1965,'tables'],
  ['Filling station',470,-455,5.3,1998,0,'tables'],
  ['Loddon Bridge Farm',1244,-356,7,1871,1939,'pit-or-pond'],
  ['Loddon Stud Farm',1244,-356,7,1939,1973,'pit-or-pond'],
  ['Colemans Moor Farm',1277,482,7,1871,1970,'pit-or-pond'],
  ['Sand and gravel works',1302,399,9,1967,1979,'pit-or-pond'],
  ['Bridge with steps',911.15,-70.8,3.9,1995,0,'steps'],
  ['The Bader Way bridge',991.42,-45.5,6.1,1995,0,'steps'],
  ['Timber footbridge',1505,41,3,1995,0,'timber'],
  ['Mortimers’ Meadow',1285,30,0,1979,0,'meadow'],
  ['Redwood Lake',1538,549,0,1987,0,'meadow'],
  ['Crockham Well area',119,894,5,1871,1959,'well'],
  ['Cottages on the bend',109,885,6,1959,0,'well'],
  ['Cottages by Fosters Lane',318,675,5.5,1871,0,'well'],
  ['North Lake',-39,733,0,1871,1960,'well'],
  ['Methodist church',149,842,5.6,1963,1982,'well'],
  ['Christ Church',136.75,850.65,9.86,1982,0,'well'],
  ['Swimming pool',260,1195,2,1974,1986,'library-site'],
  ['Pool site',260,1195,2,1986,2021,'library-site'],
  ['Former pool',260,1195,2,2021,0,'library-site'],
  ['Printing works',202.7,1233.1,5,1966,1986,'library-site'],
  ['Number 6',195.7,1285.8,6.7,1959,2009,'library-site'],
  ['Shops and homes',196,1274,12.5,2011,0,'library-site'],
  ['Library Parade',201.8,1231,8.8,1986,2026,'library-words'],
  ['Building work',201.8,1231,13.8,2026,0,'library-words'],
  ['East Lodge',77.3,1297.5,6.5,1898,1948,'shops'],
  ['The Chequers',138.14,1274.4,8.5,1847,1965,'shops'],
  ['St John Bosco',69.52,1294.9,10,1948,1967,'shops'],
  ['The Chequers',149,1285,10,1965,0,'shops'],
  ['Clock',144.07,1201.47,8.49,1971,0,'clock'],
  ['Waitrose',114,1179,9.4,1970,1983,'shops'],
  ['Waitrose',150,1108,10,1983,0,'shops'],
  ['Market',145.4,1186.69,4.06,2022,0,'clock'],
  ['Stage',131,1269,4.81,2017,0,'clock'],
  ['Tennis courts',200,1443,2,1932,1959,'oak'],
  ['War memorial',298.86,1342.05,5,2014,0,'oak'],
  ['Play area',206.83,1443.61,8,2022,0,'oak'],
  ['Skate park',234.32,1452.58,2,2011,0,'oak'],
  ['Coronation Hall',346,1386,9,1956,0,'oak'],
  ['Memorial ground',263,1427,0,1919,1964,'oak'],
  ['Woodford Park',261,1437,0,1964,0,'oak']
];

// Use only lines whose names and direction can be supported under the label.
const lines=[
  ['The Bader Way',1995,0,[[1149,127,1271,179],[1411,284,1508,398]],false],
  ['River Loddon',1820,1974,[[574,-435,618,-381],[682,-300,725,-272]],true],
  ['River Loddon',1974,0,[[566,-433,589,-376],[776,-234,877,-178]],true],
  ['Loddon Bridge Road',1834,0,[[654,671,659,762],[659,812,665,897],[596,405,607,484]]],
  ['Colemans Moor Road',1932,0,[[749,-104,806,-48]]],
  ['Norton Road',1950,0,[[696,282,804,232]]],
  ['Crockhamwell Road',1871,0,[[87,910,104,1014],[138,818,223,740],[255,714,361,622]]],
  ['Headley Road',1932,0,[[218,1313,297,1334]]]
];

function labelLine(a,g,f){
  const [x,y,u,v]=a,start=f.screen(x,y,g(x,y)),end=f.screen(u,v,g(u,v));
  let d=Math.atan2(end[1]-start[1],end[0]-start[0])*180/Math.PI;
  if(Math.abs(d)>90)d+=d>90?-180:180;
  return [(start[0]+end[0])/2,(start[1]+end[1])/2,d];
}
function blocked(frame){
  const origin=$('map').getBoundingClientRect();
  const rects=[];
  for(const id of ['story','mini','features','tools','condition','legend','timeline','mapnote']){
    const el=$(id);
    if(el.hidden)continue;
    const r=el.getBoundingClientRect();
    if(!r.height)continue;
    rects.push([r.left-origin.left-5,r.top-origin.top-5,r.right-origin.left+5,r.bottom-origin.top+5]);
  }
  return (x,y,w,h,free=false)=>{
    if(x-w/2<5||y-h/2<4||x+w/2>frame.W-5||y+h/2>frame.H-2)return false;
    if(rects.some(([l,b,r,t])=>x+w/2>=l&&x-w/2<=r&&y+h/2>=b&&y-h/2<=t))return false;
    if(!free)rects.push([x-w/2-5,y-h/2-5,x+w/2+5,y+h/2+4]);
    return true;
  };
}

export function labels(state,scene,f){
  if(!scene||!state.labels||state.compare){put('pins','');return}
  const g=scene.ground,y=state.v.year;
  const canPlace=blocked(f);
  const primary=place.get(state.id);
  const cutoff=f.W<740?860:1550,wide=state.v.span>cutoff;
  let html='';
  for(const p of [primary,...places.filter(i=>i!==primary)]){
    const active=primary===p;
    const [e,n,z]=anchor(p.id,y);
    const [x,t]=f.screen(e,n,g(e,n)+z);
    const name=colloquial[p.id](y);
    if(x<0||x>f.W||t<0||t>f.H)continue;
    const h=active?42:36;
    let mark='';
    for(const compact of [false,true]){
      if(!active&&compact===false&&wide&&f.W<780)continue;
      const w=compact?h:name.length*(active?8.3:7.45)+59;
      for(const l of (wide?[9,37,68]:active?[36,19,62]:[23,9,49])){
        if(!canPlace(x,t-l-h*.5,w,h))continue;
        const k=active?'current':'',cl=compact?' compact':'';
        mark='<button class="pin '+k+cl+'" style="left:'+x+'px;top:'+t+'px;--leader:'+l+'px" '+act('pin',p.id)+' aria-label="'+esc(p.name)+'" title="'+esc(p.name)+'">'+
            '<span class="number">'+pad(p.number)+'</span>'+(compact?'':esc(name))+'</button>';
        break;
      }
      if(mark)break;
    }
    html+=mark;
  }
  // Landmarks have close views within their own numbered places.
  if(!wide){
    for(const [name,x,y0,z,action,w] of [
      ['The George',539,-442,9,'inn-view',108],
      ['Five Guys',696.58,-551.79,7.4,'five-view',98],
      ['Showcase Cinema',689,-469,17,'cinema-view',154]
    ]){
      if(action==='five-view'&&(y<2025||state.v.span<71||(state.pair==='five-guys'&&state.v.span<115)))continue;
      if(action==='cinema-view'&&(y<1996||state.v.span<80))continue;
      const [u,v]=f.screen(x,y0,g(x,y0)+z);
      for(const lead of [21,51,81,109]){
        if(!canPlace(u,v-lead-16,w,32))continue;
        html+='<button class="pin minor" style="left:'+u+'px;top:'+v+'px;--leader:'+lead+'px" '+act(action)+' title="Look closer at '+name+'">'+name+'</button>';
        break;
      }
    }
    function cluePin(name,e,n,z,action){
      const [x,t]=f.screen(e,n,z);
      const l=f.px>5?17:13;
      if(!canPlace(x,t-15-l,name.length*7.25+26,32))return;
      html+='<button class="pin minor" style="left:'+x+'px;top:'+t+'px;--leader:'+l+'px" '+action+' title="Look for clues in the records">'+esc(name)+'</button>';
    }
    const shed=scene.sites.find(s=>s.model==='BoatHouse');
    if(shed)cluePin('Boat house',...shed.xy,shed.level+shed.bounds[3],act('asset',y>=1932?'boat-house-1932':'boat-house-1910'));
    for(const [name,e,n,z,from,to,id] of stops){
      if(from>y||(to&&y>=to))continue;
      if(name==='Gravel pit'&&y<1959||name==='Reading Road'&&state.v.span>900)continue;
      cluePin(name,e,n,g(e,n)+z,act('clue',id));
    }
    if(f.px>1.6)for(const [name,from,to,at,water] of lines){
      if(from>y||(to&&y>=to))continue;
      for(const seg of at){
        const [x,t,d]=labelLine(seg,g,f),a=d*RAD;
        const span=7.9*name.length,w=Math.abs(Math.cos(a)*span)+18,h=Math.abs(Math.sin(a)*span)+16;
        if(!canPlace(x,t,w,h))continue;
        html+='<span class="road-label'+(water?' water':'')+'" style="left:'+x+'px;top:'+t+'px;transform:translate(-50%,-50%) rotate('+d+'deg)">'+esc(name)+'</span>';
        break;
      }
    }
  }
  put('pins',html);
}

export function livePlans(state){
  // Keep the final documented plans available in the 2027 classroom view.
  // The dated records and their associated 3D buildings remain separate.
  const year=Math.min(state.v.year,2026);
  return footnotes.filter(a=>a.basis==='proposal'&&a.start_year<=year&&
    (a.end_year>=year||a.id==='restaurant-solar'));
}

function polygon(f,g,x,y,w,d,yaw,z=0){
  const s=Math.sin(yaw*RAD),c=Math.cos(yaw*RAD);
  return [[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>{
    const u=x+.5*(i*w*c-j*d*s),v=y+.5*(i*w*s+j*d*c);
    return f.screen(u,v,g(x,y)+z).map(n=>n.toFixed(1)).join(',');
  }).join(' ');
}

export function traces(state,scene,f){
  if(state.compare||!scene||(!state.traces&&!state.proposals)){put('traces','');return}
  let out='<defs><pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(34)"><path d="M1 0V9" stroke="#ffe394" stroke-width="3"/></pattern></defs>';
  const g=scene.ground;
  const outline=(p,color,fill='none',dash='',width=2.8)=>{
    out+='<polygon points="'+p+'" stroke="#262f2a88" stroke-width="'+(width+2.2)+'" fill="none"/><polygon points="'+p+'" fill="'+fill+'" fill-opacity=".36" stroke="'+color+'" stroke-linejoin="round" stroke-width="'+width+'" stroke-dasharray="'+dash+'"/>';
  };
  if(state.traces){
    // These outlines locate a feature, not a surveyed footprint. A solid line
    // concerns the subject of the record, not all details of the 3D model.
    for(const a of scene.sites){
      const known=a.seen.includes(state.v.year);
      for(const {x,y,w,d,yaw} of pieces(a,scene.inventory.dimensions)){
        if(!f.visible(x,y,g(x,y),Math.max(w,d)+20)||f.px*Math.max(w,d)<12)continue;
        const p=polygon(f,g,x,y,w+.7,d+.7,yaw,.45);
        if(known)outline(p,'#c3fff4');
        else outline(p,'#ffd569','url(#hatch)','7 4',2.4);
      }
    }
    for(const a of scene.homes){
      const {x,y,w,d,a:yaw,h}=a;
      if(!f.visible(x,y,g(x,y),Math.max(w,d)+4)||Math.min(w,d)*f.px<20)continue;
      const p=polygon(f,g,x,y,w,d,yaw/RAD,h*.82);
      out+='<polygon points="'+p+'" fill="url(#hatch)" opacity=".35" stroke="#ffd261" stroke-width="1.6" stroke-dasharray="5 3"/>';
    }
  }
  if(state.proposals)for(const a of livePlans(state)){
    if(a.id==='restaurant-solar'){
      // Only the plan layer shows this proposed four-by-six array. Its
      // lower edge is on the restaurant roof, not at the roundabout pin.
      const h=state.flat?0:10.08;
      if(!f.visible(696.58,-551.79,h,24))continue;
      for(let r=0;r<4;r++)for(let j=0;j<6;j++){
        const u=7.8-j*1.786,v=2.73-r*1.716;
        const e=696.58+.9547*u+.2976*v,n=-551.79-.2976*u+.9547*v;
        outline(polygon(f,()=>h,e,n,1.713,1.221,-17.314),'#a957a3','#71377488','',1.6);
      }
      continue;
    }
    for(const id of a.places){
      const [x,y]=anchor(id,state.v.year);
      const [cx,cy]=f.screen(x,y,g(x,y));
      if(!f.visible(x,y,g(x,y),100))continue;
      const r=clamp(25*f.px,28,142);
      out+='<ellipse cx="'+cx+'" cy="'+cy+'" rx="'+r+'" ry="'+(r*f.sin)+'" fill="none" stroke="#fff" stroke-width="5"/>'+
        '<ellipse cx="'+cx+'" cy="'+cy+'" rx="'+r+'" ry="'+(r*f.sin)+'" fill="none" stroke="#81376f" stroke-width="4" stroke-dasharray="4 6"/>';
    }
  }
  put('traces',out);
}
export function positionInfo(state,f){
  $('needle').setAttribute('transform','rotate('+state.v.heading+' 29 29)');
  const w=f.W<540?43:85;
  const metres=[.5,1,2,5,10,20,25,50,100,200,250,500,1000,2000].filter(x=>x*f.px<=w).pop()||.5;
  $('ruler').style.width=metres*f.px+'px';
  $('distance').textContent=metres>=1000?(metres/1000)+' km':metres+' m';
  $('key').title='Horizontal scale in the model. Distances towards the top of a tilted view are foreshortened.';
  $('map').setAttribute('aria-label',(state.flat?'Flat map':'3D map')+' of Woodley in '+state.v.year+'. '+place.get(state.id).name+'. '+story(state.id,state.v.year).text);
}
