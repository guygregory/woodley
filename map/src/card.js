import {fresh} from './files.js';
import {surveyBar,overlayLink} from './surveys.js';
import {places,place,picture,trail,story,asset,prefix,nearestPanel,stops,pad,shortPlaces,choices,autoWeather} from './collection.js';
import {esc,icon,bt,control,act,$,put,title,buttonFocus} from './html.js';
import {position,fromPosition,validYear} from './state.js';
import {phone,slab} from './renderer.js';
import {livePlans} from './labels.js';

export const typeName=p=>p.kind==='map'?'OS map':p.kind==='photo'?'Photograph':p.source==='T50'?'Sign in photo':p.style.split(' · ')[0];
export function specimen(p,showModel=true){
  if(p.model&&showModel)return '<span class="model-exhibit"><strong>'+esc(p.text)+'</strong><img src="'+esc(fresh('map/assets/'+p.model+'.webp'))+
    '" width="1230" height="594" alt="'+esc(p.model_alt)+'"><small>'+esc(p.model_year)+' · 3D reconstruction with estimated details</small></span>';
  const a=asset.get(p.asset);
  if(!a)return '<blockquote>'+esc(p.text).replaceAll('\n','<br>')+'</blockquote>';
  return '<img width="'+(a.width_px||512)+'" height="'+(a.height_px||384)+'" src="'+prefix+a.file+'" alt="'+esc(p.alt)+'">';
}

export function card(s,display=true){
  surveyBar(s);
  const p=place.get(s.id),item=picture.get(s.pair),lesson=trail.get(s.trail),line=story(s.id,s.v.year,s.pair);
  const panel=nearestPanel(item,s.v.year),index=item.panels.indexOf(panel);
  const aside=$('story');
  const regain=buttonFocus(document.activeElement,aside);
  const phoneScreen=phone();
  const small=phoneScreen||s.hidden;
  const open=phoneScreen?s.expanded:!s.hidden;
  $('mini').hidden=!small||(s.compare&&phoneScreen);
  aside.hidden=!open;
  const arrows=lesson?
    control('lesson-step','Previous clue','left',-1,'square',s.step===0?'disabled':'')+
    control('lesson-step',s.step===lesson.cards.length-1?'Finish trail':'Next clue','right',1):
    control('cycle','Previous place','left',-1)+control('cycle','Next place','right',1);
  if(display){
    const head=lesson?
      '<button class="eyebrow" '+act('trail-detail',lesson.id)+'>'+icon('trail',17)+'Clue '+(s.step+1)+' of '+lesson.cards.length+'</button>':
      '<button class="eyebrow" '+act('places')+'>'+icon('pin',17)+'Place '+pad(p.number)+' of '+places.length+'</button>';
    const thumbAlt=(panel.kind==='photo'?asset.get(panel.asset).creator:typeName(panel))+' · '+panel.label;
    const prompt=!lesson&&s.pair==='tables'&&s.v.year!==2007?
      (s.v.year>=2016?'Can you find the name of the inn twice?':'Which wall looks out over the river?'):item.question;
    const body='<div class="story-content">'+
      '<h2 class="place-title">'+esc(p.name)+'</h2>'+
      '<p class="excerpt">'+esc(line.text)+'</p>'+
      '<button class="clue-thumb" '+act('zoom-panel',index)+' aria-label="Look closer at '+esc(thumbAlt)+'">'+specimen(panel,false)+'<span class="enlarge">'+icon('zoom',18)+'</span></button>'+
      '<div class="figure-ref"><span>'+esc(thumbAlt)+'</span>'+overlayLink(panel,true)+'<button '+act('teacher')+' title="Teacher notes and credit for this clue">Source</button></div>'+
      '<p class="question">'+icon('chat',21)+'<span>'+esc(prompt)+'</span></p>'+
      '<div class="story-tools"><button class="primary" '+act('pictures')+'>'+icon('picture',19)+'Explore evidence</button>'+
      '<button class="quiet" '+act('scenes')+' title="Compare two 3D scenes from the same spot">'+icon('camera',19)+'Up close</button></div></div>';
    put('story','<div class="topline">'+head+'<div class="grow"></div>'+arrows+'<span class="sep"></span>'+
      control('minimise','Hide story',phoneScreen?'down':'close')+'</div>'+body);
    const badge=lesson?icon('trail'):'<span class="number">'+pad(p.number)+'</span>';
    put('mini','<button '+act('expand')+'>'+badge+
        '<span class="mini-name">'+esc(phoneScreen?shortPlaces[s.id]:p.name)+'</span>'+icon('up',16)+'</button>'+
        '<button class="mini-next" '+act('pictures')+'>'+icon('picture',17)+'<span>Evidence</span></button>');
    regain?.();
  }
  document.body.classList.toggle('story-open',!!open);
  $('compare').setAttribute('aria-pressed',String(s.compare));
  document.body.classList.toggle('comparing',!!s.compare);
  $('split').hidden=!s.compare;
  const compareLabel=(year,side)=>bt('years',String(year),'',side,'date-side','title="Change the '+side+' year" aria-label="Change '+side+' year, '+year+'"') ;
  if(s.compare){
    put('comparison',compareLabel(s.other,'left')+control('swap','Swap sides','compare')+compareLabel(s.v.year,'right')+
      control('compare','Close comparison','close'));
  }
  title($('flat'),s.flat?'Return to the 3D map':'Switch to a flat map');
  $('flat').textContent=s.flat?'3D':'2D';
  const latest=s.v.year===2027||(s.compare&&s.other===2027);
  const status=latest?'Model · evidence to Dec 2026':s.compare?'Same view · estimated details':s.traces?'Reading the outlines':'Reconstruction · estimated details';
  put('status',icon('info',15)+'<span>'+status+'</span>');
  $('layers').setAttribute('aria-pressed',String(s.traces||s.proposals||!s.labels));
  $('angle').hidden=!!s.basic;
  const weather=$('condition');
  const a=s.v.year===1959&&s.id==='fields',b=s.v.year===2007&&['fields','showcase','bridge'].includes(s.id);
  weather.hidden=!(a||b)||s.compare||s.basic;
  if(!weather.hidden){
    const tab=(tag,text)=>bt('weather',text,'',tag,'','aria-pressed="'+String(tag===s.weather)+'"');
    put('condition',a?tab('normal','June · water')+tab('dry','November · dry'):tab('normal','Ordinary water')+tab('flood','July flood'));
  }
  const planList=livePlans(s);
  $('legend').hidden=(!s.traces&&!s.proposals)||s.compare||s.basic;
  if(!$('legend').hidden)put('legend',
    (s.traces?'<button class="sample" '+act('basis')+'>Recorded</button><button class="sample guess" '+act('basis')+'>Estimated</button>':'')+
    (s.proposals?'<button class="sample proposal" '+act('proposals')+'>Plans ('+planList.length+')</button>':''));
}

export function timeline(year,changing=false){
  $('yearText').textContent=year;
  $('year').value=year;
  $('year').setAttribute('aria-valuetext',year+' in Woodley'+(year===2027?', based on evidence to December 2026':''));
  $('choose-year').setAttribute('aria-label','Choose a year. Current year '+year);
  $('track').style.setProperty('--position',position(year)*100+'%');
  $('timeline').classList.toggle('scrubbing',changing);
  for(const el of $('ticks').children){
    const n=+el.dataset.val;
    el.classList.toggle('done',n<=year);
    el.classList.toggle('here',n===year);
    n===year?el.setAttribute('aria-current','date'):el.removeAttribute('aria-current');
  }
}

export function rail(s,setYear,stop){
  const el=$('year');
  let dragging=false,temp;
  put('ticks',stops.map(y=>'<button class="tick" style="left:'+position(y)*100+'%" '+act('year',y)+' tabindex="-1" title="Go to '+y+'"><b></b><span>'+y+'</span></button>').join(''));
  function move(e){
    const r=$('track').getBoundingClientRect();
    const f=(e.clientX-r.left)/r.width;
    const nearest=Math.round(f*(stops.length-1))/(stops.length-1);
    temp=fromPosition(Math.abs(nearest-f)*r.width<6?nearest:f);
    timeline(temp,true);
  }
  el.addEventListener('pointerdown',e=>{
    e.preventDefault();
    stop();dragging=true;el.focus({preventScroll:true});el.setPointerCapture(e.pointerId);
    move(e);
  });
  el.addEventListener('pointermove',e=>{if(dragging){e.preventDefault();move(e)}});
  el.addEventListener('pointerup',e=>{if(dragging){e.preventDefault();move(e);dragging=false;setYear(temp)}});
  el.addEventListener('pointercancel',()=>{dragging=false;timeline(s.v.year)});
  el.addEventListener('input',e=>{
    if(dragging)return;
    temp=validYear(el.value);
    timeline(temp,true);
  });
  el.addEventListener('change',()=>{if(!dragging){stop();setYear(validYear(el.value))}});
  el.addEventListener('keydown',e=>{
    const moves={ArrowLeft:-1,ArrowRight:1,ArrowUp:1,ArrowDown:-1,PageUp:10,PageDown:-10,Home:-500,End:500};
    if(e.key in moves){
      e.preventDefault();stop();setYear(validYear(s.v.year+moves[e.key]));
    }
  });
  timeline(s.v.year);
}
