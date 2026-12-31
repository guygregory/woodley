import {minPitch} from './projection.js';
import {fresh} from './files.js';
import {esc,icon,act,bt,control,$,put,outbound,option,label,toggle,title} from './html.js';
import {place,places,picture,cameras,shortPlaces,pad,plans,extraViews,repo,event,footnotes,
        story,host,asset,choices,stops,link,timePair,trail,pairCameras} from './collection.js';
import {bookmarks,encode,read} from './state.js';
import {records,factSummary} from './exhibits.js';
import {objectName,evidenceClue} from './notes.js';
import {livePlans} from './labels.js';

const topics={
  road:'A farm, a pit and a new street',school:'From older pupils to younger ones',
  bridge:'The George, the river and the railway',companions:'A call from the corner',
  fields:'Water on the meadow',showcase:'The circle, cinema and Five Guys',precinct:'From an inn to shops',
  crockhamwell:'A lane for carts and cattle',library:'A building for books and games',oakwood:'Two halls in Woodford Park'
};
export function directory(s,keep){
  return {title:'Explore Woodley',over:'Ten places · one landscape',style:'directory',body:
    '<div class="row"><label class="check"><input id="keep" type="checkbox" '+(keep?'checked':'')+'>Keep '+s.v.year+' as I move</label>'+
    bt('overview','See all on map','map','','quiet')+'</div>'+
    '<div class="places">'+places.map(p=>{
      const year=cameras[p.id][5];
      return '<button class="place-link" '+act('place',p.id)+' aria-pressed="'+(s.id===p.id)+'">'+
        '<div class="place-photo"><img src="'+fresh('map/assets/'+p.id+'.webp')+'" alt="Model in '+year+'" loading="lazy"><span class="number">'+pad(p.number)+'</span>'+
        '<span class="choice-year">'+year+'</span></div><div class="place-copy"><b>'+esc(p.name)+'</b><small>'+esc(topics[p.id])+'</small></div></button>';
    }).join('')+'</div><p class="muted">Each picture shows the suggested starting year. Select a place to explore, or use the arrows on its story card to move without changing the year.</p>'};
}

const viewRow=(title,desc,key,id,remove=false)=>'<div class="view-entry">'+
    '<button class="view-item" '+act(key,id)+'><span class="small-icon">'+icon(remove?'save':'target',18)+'</span><span><b>'+esc(title)+'</b><small>'+esc(desc)+'</small></span>'+icon('right',18)+'</button>'+
    (remove?control('remove-view','Remove '+title,'trash',id):'')+'</div>';
export function viewList(s){
  const list=bookmarks();
  return {title:'Saved views',over:'Keep the camera and the year',body:
    '<form id="name-view"><label for="view-title">Save this view on this device</label>'+
      '<div class="row"><input type="text" maxlength="68" required id="view-title" value="'+esc(place.get(s.id).name+' · '+s.v.year)+'">'+
      '<button class="primary" type="submit">'+icon('addSave',18)+'Save</button></div></form>'+
      '<p class="muted" id="saving">Do not enter pupil names. A shared link includes the public map settings only.</p>'+
      (list.length?'<h3>On this device</h3>'+list.map(({title,hash},i)=>{
        const a=read(hash);
        return viewRow(title,place.get(a.id).name+' · '+a.v.year+(a.compare?' and '+a.other:''),'recall',i,true);
      }).join(''):'')+
      '<div class="actions">'+bt('scenes','Compare 3D scenes up close','camera')+'</div>'+
      '<h3>Look from above</h3><p class="muted">Fifteen views face north so you can compare them with an old map.</p>'+
      plans.map(p=>viewRow(p.name,place.get(p.place).name+' · '+p.width_m+' m across','preset',p.id)).join('')+
      '<h3>Look closer</h3>'+extraViews.map(([key,n,p,v],i)=>viewRow(n,place.get(key).name+' · '+(v||pairCameras[p])[5],'extra',i)).join('')};
}
export function sharePage(s,showPic){
  const encoded=host+encode(s,showPic);
  return {title:'Share this view',over:place.get(s.id).name,body:
    '<div class="intro"><div><h3>'+s.v.year+(s.compare?' and '+s.other:'')+' · '+esc(picture.get(s.pair).name)+'</h3>'+
    '<p>The link remembers your camera, year, evidence and trail step. It never reveals an answer or a private view name.</p></div></div>'+
    '<label class="check"><input type="checkbox" id="share-pair" '+(showPic?'checked':'')+'>Open the picture question first</label>'+
    '<input class="share-url" id="share-url" type="text" aria-label="Link to this view" readonly value="'+esc(encoded)+'">'+
    '<div class="actions">'+bt('copy','Copy link','copy','','primary')+bt('saved','Save on device','save')+'</div>'+
    '<div class="muted" role="status" id="copy-status"></div>'};
}

function yearButton(year,side,hint=''){
  return '<button '+act('choose-'+side,year)+' title="'+esc(hint||year)+'">'+year+'</button>';
}
export function yearList(s,side){
  const left=side==='left',year=left?s.other:s.v.year;
  const unique=new Map();
  for(const e of footnotes){
    if(e.start_year<1820||!e.places.includes(s.id)||e.start_year>2027)continue;
    if(!unique.has(e.start_year))unique.set(e.start_year,e);
  }
  return {title:left?'Left year':s.compare?'Right year':'Choose a year',over:'1820 to 2027',body:
    '<form id="pick-year" data-side="'+(left?'left':'right')+'"><label for="year-num">Type any year</label><div class="row">'+
    '<input type="number" required min="1820" max="2027" id="year-num" value="'+year+'"><button type="submit" class="primary">Go to year '+icon('go',18)+'</button></div></form>'+
    '<div class="years">'+stops.map(y=>yearButton(y,left?'left':'right')).join('')+'</div>'+
    '<p class="muted">The 2027 classroom view carries forward the latest evidence available in December 2026.</p>'+
    '<h3>'+esc(place.get(s.id).name)+'</h3>'+
    '<p class="muted">Choose a record to set the year. A date on a plan, map or photo can be different from the day a building opened.</p>'+
    [...unique].map(([year,e])=>'<button class="fact-row" '+act('choose-'+(left?'left':'right'),year)+'><span>'+year+'</span><span>'+esc(e.finding)+'</span>'+icon('right',17)+'</button>').join('')+
    bt('archive','Find earlier notes and all dates','search',s.id)};
}
export function mapOptions(s){
  return {title:'Map layers',over:'Choose what to show',style:'compact-sheet',body:
    '<div class="actions">'+bt('surveys','Lay an old map over the model','layers','','primary')+'</div>'+
    toggle('toggle-labels','Place labels','Select a label to open its clues.',s.labels)+
    toggle('toggle-traces','Evidence outlines','Compare records for this year with estimates.',s.traces)+
    toggle('toggle-proposals','Plans and proposals','Purple rings mark a general area. Purple boxes show the solar panel plan.',s.proposals)+
    '<p class="muted">Outlines and labels are hidden while comparing so you can see both dates clearly.</p>'+
    '<div class="actions">'+bt('basis','Read the key','info')+bt('proposals','Plans for '+s.v.year,'file')+'</div>'+
    '<h3>Map tools</h3><div class="actions">'+bt('measure','Measure distance','measure')+
    bt('flat',s.flat?'Use 3D':'Use 2D',s.flat?'cube':'map')+
    bt('angle','Turn and tilt','turn')+bt('top','Look straight down','target')+'</div>'+
    '<div class="actions">'+bt('high-contrast','High contrast','eye','','quiet','aria-pressed="'+String(document.body.classList.contains('contrast'))+'"')+
    bt('fullscreen','Full screen','max','','quiet')+'</div>'+
    '<div class="actions">'+bt('credits','Credits & data','link','','arrow-text')+bt('help','How to explore','help','','arrow-text')+'</div>'};
}
export function angles(s){
  return {title:'Turn and tilt',style:'compact-sheet',over:'Adjust your view',body:
    '<label class="slider-label">Turn <output id="h-degrees">'+Math.round(s.v.heading)+'°</output>'+
    '<input id="heading" type="range" value="'+Math.round(s.v.heading)+'" min="0" max="360"></label>'+
    (!s.flat?'<label class="slider-label">Look down <output id="p-degrees">'+Math.round(s.v.pitch)+'°</output>'+
     '<input id="pitch" type="range" value="'+Math.round(s.v.pitch)+'" min="'+minPitch+'" max="90"></label>':'')+
     '<p class="muted">Turn by dragging with two fingers, or hold Shift and drag the map. Drag up with Shift to look down.</p>'+
     '<div class="actions">'+bt('north','North up','up')+bt('top','Directly above','target')+
     bt('reset','Reset','repeat')+bt('dismiss','Done','check','','primary')+'</div>'};
}
export function planPage(s){
  const list=livePlans(s);
  return {title:'Plans in '+s.v.year,over:'A proposal is a clue',body:
    '<p>A purple ring marks the general area of a proposal. On the Five Guys roof, purple rectangles show the proposed solar panels. A drawing alone cannot tell us what was built.</p>'+
    (list.length?list.map(e=>'<h3>'+esc(e.places.map(k=>place.get(k).name).join(' · '))+'</h3>'+factSummary(e)).join(''):
    '<div class="intro">No dated proposal is indexed for this year. Try 1961, 1970, 1984 or 2026.</div>')+
    '<div class="actions">'+bt('all-plans','Browse plans for all years','file')+bt('layers','Map layers','layers')+'</div>'};
}
export function support(s,scene,model){
  const e=event.get(story(s.id,s.v.year,s.pair).id);
  const entries=(scene?.sites||[]).filter(a=>a.place===s.id&&(!model||a.model===model));
  const references=entries.flatMap(m=>m.refs);
  const area=entries.map(m=>{
    const seen=m.seen.includes(s.v.year);
    const text='<span><b>'+esc(objectName(m.model))+'</b><small>'+esc(m.refs.join(' · '))+
      (m.seen.length?' · evidence years '+m.seen.join(', '):' · illustrative placement')+'</small></span>'+
      '<span class="sample '+(seen?'':'guess')+'">'+(seen?'Recorded':'Estimated')+'</span>';
    return model?'<div class="object-info">'+text+'</div>':
      '<button class="object-info" '+act('basis',m.model)+'>'+text+icon('right',16)+'</button>';
  }).join('');
  return {title:'How do we know?',over:place.get(s.id).name+' · '+s.v.year,body:
    evidenceClue(s,model)+(model?area:'')+
    '<div class="actions">'+bt('switch-traces',s.traces?'Hide outlines':'Show outlines','layers','','primary')+
    bt('layers','Layers','map')+bt('teacher','Originals','book')+'</div>'+
    (model?'<h3>Model sources</h3>'+records(references):'')+
    '<h3>Reading the outlines</h3>'+
    '<div class="definition"><b class="sample">Recorded</b><p>A record for this year shows or names the feature. The solid outline locates it. Shape, height, materials and use can still be uncertain.</p></div>'+
    '<div class="definition"><b class="sample guess">Estimated</b><p>Hatching marks examples carried across from another year or built from clues. Treat all background houses, planting, vehicles, paths and early ground levels as estimates, even where the hatching is hidden at wide scales.</p></div>'+
    '<div class="definition"><b class="sample proposal">Proposed</b><p>A dotted circle marks an area mentioned in a plan. Building dates need another record. No verified position means no exact outline.</p></div>'+
    '<p class="muted">Outlines are simplified guides. Unknown features are often left out. Open space in this reconstruction cannot prove an area was empty. Blue stripes in 2007 show an illustrative flood area, without a surveyed edge or depth.</p>'+
    '<h3>The clue behind this story</h3>'+factSummary(e)+
    (model?'':area?'<h3>Explore a feature</h3>'+area:'<p>Roads, fields and buildings in the background are interpreted in groups. Use the model notes to check local uncertainties.</p>')+
    '<h3>What is to scale?</h3><p>The ground is a 3.2 km square on the British National Grid. One model unit is one metre. The scale bar measures across the screen. Tilt can make distances look shorter.</p>'+
    '<p class="muted">'+(s.id==='school'&&model!=='SeniorSchool'?'The 1959 map shows a school range about 85 metres across. The model spans 84.6 metres. ':'')+'Elevations start with modern terrain data and an estimated reconstruction of older ground. This is an interpretation for teaching.</p>'+
    '<div class="actions">'+bt('measure','Measure distance','measure')+outbound(repo+'models/evidence.md','Reconstruction notes','quiet')+
      outbound(repo+'research/reconstruction.md','How we measured','quiet')+'</div>'+
    '<h3>Related sources</h3>'+records([...e.sources,...place.get(s.id).sources].filter(id=>!model||!references.includes(id)))};
}
export function credits(){
  return {title:'Credits & data',over:'Woodley through time',body:
    '<p>A local history map for teachers and families in Woodley, Berkshire. The reconstruction covers 1820 to 2027. The 2027 view uses evidence gathered by 31 December 2026. The archive also includes earlier history.</p>'+
    '<h3>Maps, photographs and words</h3><p>Ordnance Survey. Reproduced with the permission of the '+openLink('https://maps.nls.uk/','National Library of Scotland')+
    '. Crops and measurements under '+openLink('https://creativecommons.org/licenses/by/4.0/','CC BY 4.0')+'.</p>'+
    '<p>Photographs have individual credits and licences. Richard Kelly’s two 2025 views use CC BY 4.0. Other photographs use '+
    openLink('https://creativecommons.org/licenses/by-sa/2.0/','CC BY-SA 2.0')+', '+
    openLink('https://creativecommons.org/licenses/by-sa/3.0/','3.0')+' or '+
    openLink('https://creativecommons.org/licenses/by-sa/4.0/','4.0')+'. Open a picture to see its creator, original page and licence. Short text extracts and retellings are labelled.</p>'+
    '<h3>Geography</h3><p>Map data © '+openLink('https://www.openstreetmap.org/copyright','OpenStreetMap contributors')+' via '+openLink('https://download.geofabrik.de/europe/united-kingdom/england/berkshire.html','Geofabrik')+
    ' under the '+openLink('https://opendatacommons.org/licenses/odbl/1-0/','Open Database Licence 1.0')+'. Local extract and interpretation available in the '+openLink(repo+'map/data/README.md','downloadable data and methods')+'.</p>'+
    '<p>© Environment Agency copyright and/or database right 2025. All rights reserved. LIDAR Composite 1 m terrain and surface models used under the '+openLink('https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/','Open Government Licence v3.0')+'.</p>'+
    '<h3>Download a Blender scene</h3><p>Every file includes terrain, buildings and cameras. Use the left and right arrow keys to change views.</p>'+
    '<ul class="model-downloads">'+[
      ['models/Road-2027.blend','Rivermead Road · 2027',12.1],
      ['models/School-2027.blend','Rivermead Primary · 2027',14.3],
      ['models/Loddon-2027.blend','Loddon Bridge and Showcase · 2027',43.0],
      ['models/Centre-2027.blend','Town centre and park · 2027',19.5],
      ['models/Rivermead-1939.blend','Rivermead · 1939',11.4],
      ['models/Rivermead-1967.blend','Rivermead · 1967',15.9],
      ['models/Woodley-1967.blend','The whole map · 1967',47.2],
      ['models/Fields-1974.blend','Triangle Fields · 1974',32.4],
      ['models/Loddon-2007.blend','Loddon flood · 2007',39.1]
    ].map(([url,title,size])=>'<li>'+openLink(url,title)+' <small>'+size+' MiB</small></li>').join('')+'</ul>'+
    '<p>'+openLink(repo+'models/README.md','Blender guide and model library')+' · '+openLink(repo+'research/up-close.md','All the comparisons and evidence')+'</p>'+
    '<h3>Built for the web</h3><p>Exterior models built in Blender. Three.js renders the landscape with the Meshopt decoder and fflate. Type set in Fraunces and DM Sans.</p>'+
    '<div class="actions">'+outbound('https://github.com/guygregory/woodley','Project repository','quiet')+
     outbound(repo+'models/evidence.md','Model notes','quiet')+outbound(repo+'map/NOTICE.md','Licences','quiet')+bt('archive','All records','search','all')+'</div>'};
}
function openLink(url,text){return outbound(url,text,'inline')}
export function guide(){
  return {title:'How to explore',over:'Map guide',body:
    '<div class="intro"><div><h3>Try it at Rivermead</h3><p>Find the school in 1967. Choose Compare years and slide the line. What would you have stood on in 1932?</p></div></div>'+
    '<div class="actions">'+bt('home-compare','Try the comparison','compare','','primary')+bt('class','Teach a lesson','book')+'</div>'+
    '<h3>On the map</h3><p>Drag to move. Pinch or scroll to zoom. Twist with two fingers to turn. Use the turn control to change your angle. Select the compass to put north at the top.</p>'+
    '<p>Choose Places for an area, or select a number on the map. The small map button shows all ten places. Tap a building for evidence where available.</p>'+
    '<h3>Lay the survey over the model</h3><p>Choose Overlay beneath a map or use Layers. The camera looks down. Choose Find a clue to inspect a detail. Read the question, then Reveal the ring. Use See and the year to compare the same spot on the model. Move the slider to show the original ink, modern ground or a blend. The timeline changes the model year only. The cross closes the overlay and restores your earlier view.</p><h3>Up close</h3><p>Use the camera button to see the same spot twice. Drag the line or choose a year. These are views of the models. Choose Evidence to see numbered pins. Choose a name to uncover a hidden feature. The label tells you what the record shows and what we guessed. Open a map, photo or document to check. Use Back to keep your place. Find on map takes you to the same place and dates.</p><h3>Travel through time</h3><p>Choose a date, drag the timeline, or select the large year to type any year. The stops are spaced for teaching, with more in the middle decades. Play shows one still view at a time.</p>'+
    '<p>Compare years keeps the camera still. Change either year at the top. Slide to an edge to see one date alone. Use the central button to swap sides.</p>'+
    '<h3>Keyboard</h3><p>Focus the map to use these controls. Tab moves between buttons. Escape returns from the current panel.</p>'+
    '<dl class="keys">'+[
       ['Arrow keys','Move the map'],['+ and −','Zoom in and out'],['Q / E','Turn left or right'],['W / S','Look down or tilt back'],['Home / N','Return to the place or face north'],[', and .','Earlier and later stops'],['C / M','Compare or switch between 2D and 3D'],['Space','Play or pause'],['?','This guide']
     ].map(([k,v])=>'<dt>'+k+'</dt><dd>'+v+'</dd>').join('')+'</dl>'+
    '<p>Use the arrow keys on the year slider for one year at a time and on the divider for fine control. The layers menu includes higher contrast, a distance tool and a flat map for older devices.</p>'+
    '<div class="actions">'+bt('layers','Map layers','layers')+bt('credits','Credits','info')+bt('share','Share','share')+'</div>'};
}
