// Licensed NLS extracts in their own grid frame. Each historic image remains
// intact. Applying this affine transform to CSS pixels leaves the original file
// untouched. A tilted camera would introduce parallax, so hold the view vertical.
import questions from '../surveys/clues.json' with {type:'json'};
import county from '../surveys/county.json' with {type:'json'};
import grids from '../surveys/sheets.json' with {type:'json'};
import {asset,places,place,link,prefix,pad,repo} from './collection.js';
import {esc,icon,act,bt,control,label,outbound,put,$} from './html.js';

const sheets={...grids,...county};
const names={
  'rose-1959':'Names on the bend','rose-1967':'What joins the roof?',
  'fosters-1959':'Find Crockham Well Cottage','fosters-1967':'Two small squares',
  'islands-1959':'Two islands before the estate','cartmel-1968':'Cartmel Drive',
  'north-lake-1959':'The little wooded island','antrim-1967':'Antrim Road',
  'methodist-1967':'The Methodist church',
  'bosco-1959':'The church and old inn','bosco-1966':'The church and new shops',
  'number-six-1959':'Find the number 6','number-six-1966':'Garages behind number 6',
  'number-six-1974':'A wider number 6',
  'lanes-1871-72':'The lane past New Farm','bridges-1871-72':'Two ways across the Loddon',
  'well-1871-72':'Crockham Well and the bend','land-1898':'Fields between the roads',
  'land-1910':'Plot 393 and a little group of buildings','school-fields-1910':'The farm and the chapel',
  'gravel-1932':'The pit and the windpump','school-fields-1932':'Field 349',
  'power-1959':'Wires across a field','power-1974':'Find the missing line',
  'garage-1959':'A checked patch by the road','garage-1974':'A much wider garage',
  'arch-1959':'A post near New Road','arch-1974':'A wide road above the tracks',
  'boat-house-1910':'The landing beside the bridge','boat-house-1932':'A small building by The George',
  'bridge-phone-1959':'A box across the road',
  'tea-gardens-1932':'A place for tea by the water','tennis-1932':'Courts in the memorial ground',
  'tennis-grounds-1932':'Words on the grass','river-ponds-1959':'Two ponds by the river',
  'tennis-1932-river':'Tennis beside the Loddon','school-1938-additions':'A school mark before opening day',
  'road-1938-additions':'Pits and long gardens','memorial-1938':'New streets near the park',
  'lanes-1910':'Three sides of a yard','lanes-1932':'One range has gone',
  'lanes-1959':'The house and its new neighbours','lanes-1967':'A road opposite the old house',
  'school-1898':'Lane’s Farm next to the chapel','road-1898':'A gravel pit to the north',
  'town-1898':'The lodge and The Chequers','school-1932':'Before the school mark',
  'road-1932':'The tank and The Moor','town-1932':'A lodge and a recreation ground',
  'garage-court-1967':'Count the garage doors','yard-detail-1967':'A yard beside the homes',
  'norton-loop-1959':'A loop in the road',
  'bend-1959':'Find the steps in the outline','bend-1965':'A row like a ladder','bend-1974':'What replaced the sheds?',
  'farm-1959':'Rivermead Farm and the old road','junction-1965':'The new turn',
  'yard-1959':'The yard and an oval','street-1967':'Houses on the eastern side',
  'school-1959':'The school grounds','school-1967':'The changing campus',
  'crossings-1959':'The inn and the two bridges','crossings-1974':'Roads over the river',
  'corner-1959':'The post office and the pub','corner-1967':'Crockhamwell Road junction',
  'trees-1967':'Two tree signs','road-overview-1967-68':'From the bend to Norton Road',
  'railway-1959':'By the railway','ramps-1974':'Ramps and bridges',
  'reading-road-1959':'Reading Road before the circle','roundabout-1974':'A circle on Reading Road',
  'farmyard-1932':'A cross in the farmyard','conveyors-1968':'A belt between two tanks','workings-1968':'Little islands in the pits',
  'pheasantry-1965':'A row of pens','farm-drive-1965':'Follow the farm drive',
  'stud-1959-65':'The stud and the valley','moor-1967-68':'Water and workings at The Moor',
  'chequers-1959':'The Chequers and the church','shops-1966':'The eastern shopping row',
  'shops-1974':'The two shopping rows','posts-1974':'Posts in the precinct',
  'courts-1932':'Two courts at a corner','hall-1959':'A porch by the park',
  'memorial-1959':'The memorial ground','hall-1966':'Coronation Hall',
  'park-1974':'Woodford Park across the road','gardens-1959':'Gardens by Headley Road',
  'pool-1974':'Car park and pool','route-1974':'South along Crockhamwell Road',
  'farm-clue-1959':'Rivermead on the farm','road-clue-1965':'Rivermead on the road',
  'courts-1959':'Inside the school outline','courts-1967':'The school and tennis courts',
  'post-1959':'Telephone box and post office','new-road-1959':'The row beside the railway',
  'new-road-1965':'New neighbours on the map','new-road-1974':'After New Road'
};
export const registered=[...asset.values()].filter(a=>sheets[a.source]&&a.kind==='map');
export const validScan=id=>!!sheets[asset.get(id)?.source];
export const dateLabel=source=>({'M01':'1871–72','M07':'1938*','M14':'1967–68','M18':'1959–65'}[source]||String(sheets[source]?.year||''));
export const scanTitle=id=>names[id]||asset.get(id)?.alt||'';
export const byPlace=id=>registered.filter(a=>a.places.includes(id));
export function sheetFrame(id,hunt=false){
  const img=asset.get(id),s=sheets[img.source];
  const [a,b,c]=s.x,[d,e,f]=s.y;
  const [x,y,w,h]=hunt?questions[id].region_px:img.region_px;
  function at(u,v){
    const i=x+u*w,j=y+v*h;
    return [s.origin[0]-476000+100*(i-b*j-c)/a,
            s.origin[1]-172000-100*(j-e*i-f)/d];
  }
  const [cx,cy]=at(.5,.5);
  return {s,img,at,x:cx,y:cy,w:w*100/a,h:h*100/d};
}
// Each clue refers to a feature drawn in the scan. It stays aligned
// with the historical ink even if the model year or camera changes.
export const clueYear=id=>questions[id].year;
export function extent(id,hunt){
  const f=sheetFrame(id,hunt);
  return hunt?[f.w*1.045,f.h*1.06]:[f.w*1.13,f.h*1.17];
}
export function fitSheet(id,hunt=false){
  const f=sheetFrame(id,hunt);
  const [w,h]=extent(id,hunt);
  return [f.x,f.y,Math.max(w,h*1.62),0,90,f.s.year];
}
export function overlayLink(panel,small=false){
  const id=panel.asset;
  if(!validScan(id))return '';
  return bt('overlay',small?'Overlay':'Lay over model',small?'':'layers',id,'arrow-text',
    'aria-label="Lay the '+esc(panel.label)+' map over the model" title="Line the historic map up with the model"');
}

export function surveyMenu(s,all=false){
  const here=place.get(s.id);
  const list=all?[...places]:[here];
  const sections=list.map(p=>{
    const group=byPlace(p.id).sort((a,b)=>sheets[a.source].year-sheets[b.source].year);
    return '<section><h3>'+pad(p.number)+' · '+esc(p.name)+'</h3><div class="grid-sheets">'+group.map(a=>{
      return '<button class="map-choice" '+act('overlay',a.id)+' data-area="'+p.id+'" aria-label="Show '+esc(scanTitle(a.id))+' · '+dateLabel(a.source)+'">'+
      '<img src="'+prefix+a.file+'" alt="" loading="lazy"><span>'+label(dateLabel(a.source)+' · '+sheets[a.source].grid)+
      '<b>'+esc(scanTitle(a.id))+'</b><small>'+esc(a.source)+' · '+esc(link.get(a.source).title.split('·').pop())+'</small></span>'+icon('right',17)+'</button>';
    }).join('')+'</div></section>';
  }).join('');
  return {title:'Lay an old map over the model',over:'Ordnance Survey · 1871 to 1974',style:'archive',body:
    '<p>Choose an extract. Slide between the old ink and the roofs, then change the model year. Which shapes still line up?</p>'+
    '<p class="muted">Earlier maps use matching landmarks. Later ones have a printed grid. * The 1938 additions are on a 1932 map.</p>'+
    '<div class="actions">'+bt(all?'surveys':'all-surveys',all?'Just this place':'All ten places','map')+
      bt('registration','How the maps fit','info','','arrow-text')+'</div>'+sections+
    '<p class="caption">Ordnance Survey. Reproduced with the permission of the National Library of Scotland · '+
     outbound('https://creativecommons.org/licenses/by/4.0/','CC BY 4.0','inline')+' · cropped and reduced.</p>'};
}
export function registration(s){
  const a=validScan(s.scan)?asset.get(s.scan):byPlace(s.id)[0];
  const sheet=sheets[a.source],src=link.get(a.source);
  const early=sheet.kind==='county';
  const detail=early?
    '<p>These older county sheets have no printed National Grid. We matched features such as road junctions, buildings or railway crossings to later Ordnance Survey maps. The whole sheet moves, turns and changes size together.</p>':
    '<p>Map makers printed a numbered grid on these sheets. We measured the printed lines in two directions, allowing for slightly different scales and a small rotation. We kept the middle readings separate to check the fit.</p>';
  const check=early?
    '<p>'+sheet.fit+' pairs of landmarks set the fit. We compared '+sheet.checks+' other features. The largest gap was about '+sheet.max_m.toFixed(1)+' m'+
      (a.source==='M01'?' at the road bridge over the Loddon':'')+'.</p>'+
    '<p><b>Use this to find an area.</b> The two maps may show changed features. The gap also includes our choice of where to point. It can be larger elsewhere, especially near the edges.</p>':
    '<p>'+sheet.fit+' line readings set the fit. Across '+sheet.checks+' separate checks the largest mismatch with a printed line was about '+sheet.max_m.toFixed(1)+' m.</p>'+
    '<p><b>Allow several metres for individual features.</b> This test measures only the printed grid. Line widths, scan distortion, later mapping, roof overhang and approximate 3D shapes can move a feature. The source picture may include a margin or a neighbouring parish.</p>';
  return {title:'How the maps fit',over:'A guide to the evidence',body:
    '<div class="intro"><div><h3>Try the corners</h3><p>Place a finger over a corner of the old school, a crossing or a bend. Slide from the survey to the model. Does that corner move?</p></div></div>'+
    detail+'<h3>'+esc(scanTitle(a.id))+'</h3><p>'+esc(a.alt)+'</p>'+
    '<p>'+esc(a.source)+' · '+esc(src.title)+' · '+esc(src.date)+'.</p>'+
    (a.source==='M07'?'<p><b>* This is a 1932 map with later additions.</b> The school symbol is a clue to what map makers knew. A visit on 5 June and opening on 6 June 1939 are recorded in the '+outbound(link.get('S01').url,'school log','inline')+'.</p>':'')+
    (s.hunt?'<p>This question uses a closer extract from the same sheet. The ring is a teaching aid. It follows a mark in the original survey and is separate from the reconstruction.</p><p>'+
      outbound(questions[s.scan].download,'Original detail · NLS','inline')+'</p>':'')+
    check+'<p>The original map keeps its own date even when you move the timeline.</p>'+
    '<div class="actions">'+outbound(a.original,'Full OS sheet','primary')+outbound(repo+'map/surveys/README.md','Method and checks','quiet')+
     bt('asset','Inspect the crop','zoom',a.id)+'</div>'+
    '<p class="muted">Ordnance Survey. Reproduced with the permission of the National Library of Scotland. '+
    outbound(a.license_url,a.license,'inline')+' · selected region, reduced and aligned to the model.</p>'};
}
function prompt(s){
  if(!s.hunt)return bt('find-ink','Find a clue','zoom','','ink-find');
  const {year,question,answer}=questions[s.scan];
  return '<div class="ink-question paper" role="group" aria-label="Map detective">'+
     '<p id="ink-text">'+esc(s.found?answer:question)+'</p><div>'+
     (s.found?bt('see-ink',s.fade===0?'See map':'See '+year,'','','ink-find')+
       bt('reveal-ink','Hide','','','ink-again','aria-label="Hide answer"'):
       bt('reveal-ink','Reveal','','','ink-find','aria-describedby="ink-text"'))+
     control('close-ink','End this question','close')+'</div></div>';
}

export function surveyBar(s){
  document.body.classList.toggle('surveying',!!s.scan);
  const wrap=$('survey-ui');
  wrap.hidden=!s.scan;
  const node=$('sheet-scan');
  $('ink-ring').hidden=!s.scan||!s.hunt||!s.found;
  if(!s.scan){node.hidden=true;wrap.replaceChildren();return}
  const {img}=sheetFrame(s.scan);
  const mode=s.hunt?'clue':'full';
  if(node.dataset.id!==s.scan||node.dataset.crop!==mode){
    node.onerror=()=>{if(s.scan===node.dataset.id){
      node.hidden=true;
      $('survey-ui').querySelector('.sheet-origin').textContent='This extract could not load. Close to return to the map.';
    }};
    node.dataset.id=s.scan;node.dataset.crop=mode;
    node.src=s.hunt?'map/surveys/clues/'+s.scan+'.jpg':prefix+img.file;
    node.alt=s.hunt?'Detail from the Ordnance Survey map. '+questions[s.scan].question:img.alt;
  }
  put('survey-ui','<div class="survey-controls paper">'+
      '<button class="which-sheet" aria-label="Choose an old map. Showing '+esc(scanTitle(s.scan))+' from '+dateLabel(img.source)+'" '+act('surveys')+' title="'+esc(scanTitle(s.scan))+'"><span>OS '+dateLabel(img.source)+'</span>'+icon('down',15)+'</button>'+
      '<div class="blend"><button '+act('blend',0)+'>Model</button><input id="opacity" type="range" min="0" max="100" step="1" value="'+s.fade+'" aria-label="Opacity of historic map">'+
      '<button '+act('blend',100)+'>Map</button></div>'+
      control('fit-scan','Fit this sheet','max')+control('end-overlay','Return to previous view','close')+'</div>'+
      '<div class="ink-row"><div class="sheet-origin"><button '+act('registration')+'>'+icon('info',14)+(img.source==='M07'?' *1932 + additions':county[img.source]?' Landmark fit':' Approximate fit')+'</button> · '+
      outbound(img.original,'OS / NLS '+img.source,'inline')+' · '+outbound(img.license_url,'CC BY 4.0','inline')+'</div>'+
      (s.hunt?'':prompt(s))+'</div>'+(s.hunt?prompt(s):''));
  $('opacity').oninput=e=>{s.fade=+e.target.value;opacity(s)};
  opacity(s);
}
export function opacity(s){
  $('sheet-scan').style.opacity=s.fade/100;
  $('ink-mat').style.opacity=Math.max(0,(s.fade-63)/37);
  const jump=$('survey-ui').querySelector('[data-do=see-ink]');
  if(jump)jump.textContent=s.fade===0?'See map':'See '+clueYear(s.scan);
  $('opacity').value=s.fade;
  $('opacity').setAttribute('aria-valuetext',s.fade+'% map, '+(100-s.fade)+'% model');
}
export function layOver(s,f){
  const node=$('sheet-scan');
  const ring=$('ink-ring');
  ring.hidden=!s.scan||s.basic||!s.hunt||!s.found;
  if(!s.scan||s.basic){node.hidden=true;return}
  const {at}=sheetFrame(s.scan,s.hunt);
  const corner=(u,v)=>f.screen(...at(u,v));
  const [x,y]=corner(0,0),[u,v]=corner(1,0),[a,b]=corner(0,1);
  // A square CSS box with image coordinates in [0,1] is mapped by two
  // independent vectors. This avoids rounding the original crop to a ratio.
  node.style.transform='matrix('+[(u-x)/1000,(v-y)/1000,(a-x)/1000,(b-y)/1000,x,y].join(',')+')';
  node.hidden=node.complete&&node.naturalWidth===0;
  if(node.hidden){ring.hidden=true;return}
  if(ring.hidden)return;
  // Normalised axes give an affine ellipse with a constant screen stroke.
  const [cx,cy,rx,ry]=questions[s.scan].target;
  const source=sheetFrame(s.scan);
  const [tx,ty]=f.screen(...source.at(cx/300,cy/300));
  const w=Math.hypot(u-x,v-y),h=Math.hypot(a-x,b-y);
  ring.style.width=2*rx*source.w*f.px/300+'px';
  ring.style.height=2*ry*source.h*f.px/300+'px';
  ring.style.transform='matrix('+[(u-x)/w,(v-y)/w,(a-x)/h,(b-y)/h,tx,ty].join(',')+') translate(-50%,-50%)';
}
