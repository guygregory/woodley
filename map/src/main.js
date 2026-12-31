import {sceneById,sceneFromHash,addScene} from './closeups.js';
import {fitSheet,validScan,opacity,clueYear} from './surveys.js';
import {asset} from './collection.js';
import {act,esc,$,hooks,icon,bt,put,say,title,toast,control} from './html.js';
import {validYear,read,encode,bookmarks,writeBookmarks,prevNext} from './state.js';
import {Atlas,pointers,phone,slab} from './renderer.js';
import {card,rail,timeline} from './card.js';
import {Sheets} from './sheets.js';
import {reveal} from './exhibits.js';
import {limits} from './projection.js';
import {places,place,story,cameras,trail,picture,pairCameras,asView,autoWeather,timePair,
        choices,event,view,frameFor,extraViews,maxYear,minYear,displayYear} from './collection.js';

hooks();
// A short #scene= link has no underlying map. Centre it on the landmark.
// Long links retain any map, layer or activity the teacher came from.
function readMap(hash){
  const scene=sceneById.get(sceneFromHash(hash));
  if(!scene||new URLSearchParams(hash.slice(1)).has('place'))return read(hash);
  const args=new URLSearchParams(hash.slice(1));
  const prior=read('#place='+scene.place+'&pair='+scene.pair+'&year='+scene.years[1]+
    (args.get('mode')==='2d'?'&mode=2d':'')+(args.get('labels')==='off'?'&labels=off':''));
  prior.v=asView([...scene.map,scene.years[1]]);
  prior.other=scene.years[0];
  return prior;
}
const s=readMap(location.hash);
let atlas,sheets,beforeScan='',timer=null,playing=false,lastHash=location.hash,tape=null,painted=false;
const requestedPictures=()=>new URLSearchParams(location.hash.slice(1)).get('pictures')==='on';
const firstPic=requestedPictures(),firstScene=sceneFromHash(location.hash);
const touchYear=()=>say(place.get(s.id).name+', '+s.v.year+'. '+story(s.id,s.v.year,s.pair).text);

function write(){
  // A new link changes the address before the browser delivers hashchange.
  // A resize or a late render of the previous view must not overwrite it.
  if(location.hash!==lastHash)return;
  const hash=addScene(encode(s,sheets?.inActivity),sheets?.activeScene);
  if(hash===lastHash)return;
  try{window.history.replaceState({},'',location.pathname+location.search+hash);lastHash=hash}catch{}
}

function afterRender(){
  if(!painted||s.flat!==($('flat').textContent==='3D'))card(s,false);
  $('flat').disabled=atlas.failed;
  $('flat').title=atlas.failed?'This device is using the flat map':s.flat?'Return to the 3D map':'Switch to the flat map';
  document.body.dataset.ready=s.basic?'still':s.flat?'plan':'3d';
  document.body.setAttribute('aria-busy','false');
  painted=true;
  drawTape();
  write();
}

function draw(){
  if(s.scan)s.v.pitch=90;
  limits(s.v);
  atlas.map.dataset.moving='false';
  atlas.set();write();
}

function refresh(){
  if(s.expanded&&!phone())s.expanded=false;
  card(s);timeline(s.v.year);
  draw();
}
function home(compare=false){
  resetSource(read());s.compare=compare;s.expanded=false;
  refresh();touchYear();
}
function resetSource(fresh){
  beforeScan='';endTape();
  const basic=s.basic||fresh.basic;
  Object.assign(s,fresh,{expanded:false,basic});
  if(basic){s.scan='';s.compare=false}
  if(atlas.failed)s.flat=true;
}
function openHash(hash){
  stop();sheets.dismiss(false);
  const next=readMap(hash);
  resetSource(next);refresh();
  const scene=sceneFromHash(hash);
  if(scene)sheets.open('scenes',scene);
  else if(new URLSearchParams(hash.slice(1)).get('pictures')==='on')sheets.open('pictures');
}
function yearFor(year,holdPair=false){
  const next=validYear(year);
  if(next!==s.v.year){
    s.v.year=next;
    s.weather=autoWeather(s.id,next);
    if(!holdPair&&!s.trail&&!(['cinema','five-guys'].includes(s.pair)&&next>=1996))s.pair=story(s.id,next).pair;
    s.event=undefined;
  }
}
function setYear(year,side='',holdPair=false){
  sheets.dismiss(false);
  if(side==='left')s.other=validYear(year);
  else yearFor(year,holdPair);
  refresh();touchYear();
}
function full(){
  if(document.fullscreenElement)document.exitFullscreen().catch(()=>toast('Exit full screen with Escape.'));
  else if(document.documentElement.requestFullscreen)document.documentElement.requestFullscreen().catch(()=>toast('Full screen is unavailable in this browser.'));
  else toast('Use your browser’s full screen option.');
}
function playback(on){
  playing=on;
  clearTimeout(timer);
  put('play',icon(on?'pause':'play'));
  title($('play'),on?'Pause timeline':'Play timeline');
  $('play').setAttribute('aria-pressed',String(on));
  if(!on)return;
  if(s.v.year>=maxYear)setYear(minYear);
  const tick=()=>{
    if(!playing)return;
    if(document.visibilityState!=='visible'||s.v.year>=maxYear||sheets.live){stop();return}
    if(!atlas.ready||atlas.pending||atlas.busy||atlas.map.dataset.moving==='true'){timer=setTimeout(tick,450);return}
    setYear(prevNext(s.v.year,1));timer=setTimeout(tick,4400);
  };
  timer=setTimeout(tick,3900);
}
function stop(){if(playing)playback(false)}
function visit(id,camera=cameras[id],options={}){
  s.scan='';s.hunt=s.found=false;beforeScan='';endTape();
  const {keep=false,pair='',same=false,lesson='',index=0,split=0,expanded=false}=options;
  const year=s.v.year;
  if(!same)s.v=asView(camera);
  if(keep)s.v.year=year;
  s.id=id;
  s.pair=pair||story(id,s.v.year).pair;
  s.trail=lesson;s.step=index;s.event=undefined;
  s.other=pair&&camera[6]!=null?camera[6]:timePair(id,s.v.year);
  s.compare=split>0&&split<100;s.portion=s.compare?split:50;
  s.weather=autoWeather(id,s.v.year);
  s.hidden=false;s.expanded=expanded;
  refresh();touchYear();
}
function goPair(id,lesson='',index=0,keep=false){
  const q=picture.get(id);
  if(!q)return;
  sheets.dismiss(false);
  visit(q.place,pairCameras[id],{pair:id,lesson,index,keep,same:keep});
  sheets.open('pictures');
}
function stepLesson(index){
  const t=trail.get(s.trail);
  if(!t)return;
  if(index>=t.cards.length){sheets.open('finish',s.trail);return}
  if(index<0)return;
  goPair(t.cards[index],s.trail,index);
}
function selectModel(model){
  if(!model){draw();return}
  stop();
  if(model.place!==s.id)visit(model.place,undefined,{keep:true,same:true});
  s.expanded=false;
  sheets.open('basis',model.model);
}
function compare(){
  if(!s.compare){
    if(s.v.year===s.other)s.other=timePair(s.id,s.v.year,s.pair);
    if(s.other===s.v.year)s.other=s.v.year===1932?1967:1932;
    s.portion=50;
    s.expanded=false;endTape();
  }
  s.compare=!s.compare;
  refresh();
}
function modelMatch(){
  const q=picture.get(s.pair);
  const [first,second]=q.panels.map(displayYear).sort((a,b)=>a-b);
  s.v=asView(pairCameras[s.pair]);
  s.v.year=second;s.weather=autoWeather(s.id,second);
  s.other=first;s.portion=50;s.compare=first!==second;s.hidden=false;s.expanded=false;
  endTape();refresh();
}

function startOverlay(id,area,returnToClue){
  if(!validScan(id)||s.basic){toast('This map is available in the picture collection.');return}
  if(!s.scan)beforeScan={hash:encode(s),inActivity:returnToClue,expanded:s.expanded};
  const a=asset.get(id);
  endTape();
  s.id=area||(a.places.includes(s.id)?s.id:a.places[0]);
  s.scan=id;s.hunt=false;s.found=false;s.fade=60;s.compare=false;s.expanded=false;s.event=undefined;
  s.v=asView(fitSheet(id));
  if(picture.get(s.pair)?.place!==s.id||s.trail){
    s.pair=story(s.id,s.v.year).pair;s.trail='';s.step=0;
  }
  s.weather=autoWeather(s.id,s.v.year);
  $('sheet-scan').hidden=true;
  refresh();
  $('opacity')?.focus({preventScroll:true});
  say('Historic map over the model. Adjust the slider to compare the two.');
}
function finishScan(repaint=true){
  if(!s.scan)return;
  const was=beforeScan,flat=s.flat;
  resetSource(was?read(was.hash):read('#place='+s.id+'&year='+s.v.year));
  s.flat=flat;
  if(repaint){
    s.expanded=!!was?.expanded;
    refresh();
    if(was?.inActivity)sheets.open('pictures');
    else ($('story').querySelector('[data-do=overlay]')||$('map')).focus({preventScroll:true});
  }
}

function beginTape(){
  if(s.basic)return;
  s.compare=false;s.expanded=false;s.hidden=true;
  tape=[];
  $('map').classList.add('measuring');
  const el=document.createElement('div');
  el.id='tape';el.className='paper';
  el.innerHTML='<span id="tape-text" role="status">Choose two points on the ground</span>'+control('clear-measure','Measure again','repeat')+control('stop-measure','Stop measuring','close');
  $('explorer').append(el);
  refresh();
}
function endTape(){
  if(!tape)return;
  tape=null;
  $('tape')?.remove();$('tape-line')?.remove();
  $('map').classList.remove('measuring');
}
function drawTape(){
  if(!tape||!atlas.frame)return;
  $('tape-line')?.remove();
  if(!tape.length){$('tape-text').textContent='Choose two points on the ground';return}
  const path=tape.map(([x,y])=>atlas.frame.screen(x,y,atlas.ground(x,y)));
  let line='';
  if(tape.length===2){
    const [[x,y],[x2,y2]]=tape;
    const metres=Math.hypot(x2-x,y2-y);
    $('tape-text').textContent='About '+(metres<1000?Math.round(metres)+' m':(metres/1000).toFixed(2)+' km')+' across the ground';
    const a='x1="'+path[0][0]+'" y1="'+path[0][1]+'" x2="'+path[1][0]+'" y2="'+path[1][1]+'"';
    line='<line '+a+' stroke="#032e25" stroke-width="6"/><line '+a+' stroke="#fff2bf" stroke-width="3" stroke-dasharray="6 6"/>';
  }else $('tape-text').textContent='Choose the second point';
  const marks=path.map(([x,y])=>'<circle cx="'+x+'" cy="'+y+'" r="7" fill="#ffcd62" stroke="#17362d" stroke-width="3"/>').join('');
  $('field').insertAdjacentHTML('beforeend','<svg id="tape-line" aria-hidden="true">'+line+marks+'</svg>');
}
function measure(e,x,y){
  if(!tape||e.shiftKey||e.button!==0)return false;
  if(tape.length>1)tape=[];
  tape.push(atlas.frame.ground(x,y,atlas.ground));drawTape();
  return true;
}

atlas=new Atlas(s,afterRender);
sheets=new Sheets(s,atlas,{setYear,draw,refresh,write,stop});
const sheetPages=new Set(['scenes','places','saved','share','class','help','credits','layers','angle','years','basis','proposals',
  'pictures','teacher','zoom-panel','asset','trail-detail','clues','all-pairs','surveys','all-surveys','registration','archive','gallery','fact','all-plans']);
async function copy(){
  const url=$('share-url');
  try{
    await navigator.clipboard.writeText(url.value);
    if($('copy-status'))$('copy-status').textContent='Link copied. Open it on another device or paste it into your lesson notes.';
  }catch{
    url.focus();url.select();
    let ok=false;
    try{ok=document.execCommand('copy')}catch{}
    if($('copy-status'))$('copy-status').textContent=ok?'Link copied.':'Select Copy to copy the highlighted link.';
  }
}
function changeView(action,tag){
  if(s.scan&&['overview','home','compare','match','reset','switch-traces','end-trail','measure','home-compare'].includes(action))finishScan(false);
  const v=s.v;
  switch(action){
    case 'end-overlay':finishScan();return;
    case 'fit-scan':case 'close-ink':
      if(s.hunt)s.fade=60;
      s.hunt=s.found=false;
      s.v={...asView(fitSheet(s.scan)),year:v.year};
      refresh();$('survey-ui').querySelector('[data-do=find-ink]').focus({preventScroll:true});return;
    case 'find-ink':case 'reveal-ink':case 'see-ink':{
      if(action==='find-ink'){
        s.hunt=true;s.found=false;s.fade=100;
        s.v={...asView(fitSheet(s.scan,true)),year:v.year};
      }else if(action==='see-ink'){
        s.fade=s.fade===0?100:0;
        if(!s.fade)yearFor(clueYear(s.scan),true);
      }else {
        s.found=!s.found;s.fade=100;
        if(s.found)s.v={...asView(fitSheet(s.scan,true)),year:v.year};
      }
      refresh();
      const focus=s.found&&action!=='reveal-ink'?'see-ink':'reveal-ink';
      $('survey-ui').querySelector('[data-do='+focus+']').focus({preventScroll:true});
      say(action==='see-ink'?(s.fade?'Historic map':'Model in '+s.v.year):$('ink-text').innerText);
      return;
    }
    case 'blend':s.fade=Number(tag);opacity(s);write();return;
    case 'home':home();return;
    case 'home-compare':home(true);return;
    case 'expand':s.hidden=false;s.expanded=true;break;
    case 'minimise':s.hidden=true;s.expanded=false;break;
    case 'toggle-card':s.hidden=!s.hidden;break;
    case 'pin':
      if(tag===s.id){s.expanded=phone();s.hidden=false}
      else {visit(tag,undefined,{keep:true});return}
      break;
    case 'five-view':
      visit('showcase',[...pairCameras['five-guys'].slice(0,5),v.year,2017],{pair:'five-guys'});return;
    case 'cinema-view':
      visit('showcase',[...pairCameras.cinema.slice(0,5),v.year,v.year>=2015?1996:2027],{pair:'cinema'});return;
    case 'inn-view':
      visit('bridge',[537,-446,36,282,18,v.year,v.year===2007?2016:2007],{pair:'tables'});return;
    case 'place':visit(tag,undefined,{keep:sheets.keep});return;
    case 'cycle':{
      const next=(place.get(s.id).number-1+Number(tag)+places.length)%places.length;
      visit(places[next].id,undefined,{keep:true,expanded:s.expanded});
      return;
    }
    case 'preset':{
      const a=view.get(tag);
      visit(a.place,frameFor(a),{pair:a.pair});return;
    }
    case 'extra':{
      const [id,n,pair,camera]=extraViews[+tag];
      visit(id,camera||pairCameras[pair],{pair});return;
    }
    case 'overview':s.hidden=true;s.expanded=false;s.compare=false;s.labels=true;endTape();
      card(s);atlas.overview();break;
    case 'north':s.v.heading=0;break;
    case 'top':s.v.pitch=90;s.v.heading=0;break;
    case 'reset':s.v={...asView(cameras[s.id]),year:v.year};s.expanded=false;break;
    case 'zoom':atlas.zoom(tag==='in'?.72:1/.72);draw();return;
    case 'weather':s.weather=tag;break;
    case 'flat':
      if(atlas.failed){toast('3D needs a browser with WebGL 2 and the model files.');return}
      s.flat=!s.flat;break;
    case 'switch-traces':s.traces=!s.traces;s.compare=false;break;
    case 'compare':compare();return;
    case 'swap':{
      const a=s.other;s.other=v.year;yearFor(a);s.portion=100-s.portion;break;
    }
    case 'year':case 'choose-right':setYear(+tag);return;
    case 'choose-left':setYear(+tag,'left');return;
    case 'step':setYear(prevNext(v.year,+tag));return;
    case 'show-date':setYear(+tag,'',true);return;
    case 'match':modelMatch();return;
    case 'visit-event':{
      const e=event.get(tag),id=e.places.includes(s.id)?s.id:e.places[0];
      const q=e.pairs.map(k=>picture.get(k)).find(q=>q?.place===id);
      visit(id,q?pairCameras[q.id]:cameras[id]);
      yearFor(e.start_year);
      if(q)s.pair=q.id;
      s.event=e.id;
      if(e.basis==='proposal'||e.id==='hub')s.proposals=true;
      break;
    }
    case 'measure':if(!tape)beginTape();return;
    case 'stop-measure':endTape();break;
    case 'clear-measure':tape=[];drawTape();return;
    case 'end-trail':s.trail='';s.step=0;break;
    case 'fullscreen':full();return;
    case 'high-contrast':document.body.classList.toggle('contrast');return;
    default:return;
  }
  refresh();
}

document.addEventListener('click',e=>{
  const b=e.target.closest('button[data-do]');
  if(!b||b.disabled)return;
  const {do:action,val:tag=''}=b.dataset;
  if(action==='overlay'){
    const activity=sheets.inActivity;
    stop();sheets.dismiss(false);
    startOverlay(tag,b.dataset.area,activity);return;
  }
  if(action==='play'){playback(!playing);return}
  if(action==='magnify')return;
  stop();
  if(action==='basis'&&s.basic){location.reload();return}
  if(sheetPages.has(action)){
    if(action==='pictures'&&sheets.live?.name==='zoom-panel'&&sheets.stack.at(-2)?.name==='pictures'){sheets.back();return}
    sheets.open(action,tag);
    return;
  }
  switch(action){
    case 'dismiss':sheets.dismiss();return;
    case 'back':sheets.back();return;
    case 'answer':case 'hint':reveal(s,b);return;
    case 'copy':copy();return;
    case 'switch-scene':sheets.open('scenes',tag,true);return;
    case 'scene-map':{
      const frame=sceneById.get(tag),split=Math.round(sheets.live.split);
      const [earlier,later]=frame.years;
      sheets.dismiss(false);
      visit(frame.place,[...frame.map,...(split===100?[earlier,later]:[later,earlier])],{pair:frame.pair,split});
      return;
    }
    case 'switch-picture':sheets.open('zoom-panel',tag,true);return;
    case 'clue':goPair(tag,'',0,true);return;
    case 'pair':goPair(tag);return;
    case 'next-pair':{
      const ids=choices(s.id).map(p=>p.id);
      goPair(ids[(ids.indexOf(s.pair)+Number(tag)+ids.length)%ids.length]);return;
    }
    case 'start-trail':s.trail=tag;stepLesson(0);return;
    case 'lesson-step':stepLesson(s.step+Number(tag));return;
    case 'recall':{const hash=bookmarks()[tag]?.hash;if(hash)openHash(hash);return}
    case 'remove-view':sheets.open('exit-view',tag);return;
    case 'delete-view':{
      const list=bookmarks();
      list.splice(+tag,1);
      writeBookmarks(list);sheets.back();return;
    }
  }
  if(action.startsWith('trail-')){
    const t=trail.get(action.slice(6));
    if(t){s.trail=t.id;stepLesson(t.cards.indexOf(tag))}
    return;
  }
  if(sheets.live)sheets.dismiss(false);
  changeView(action,tag);
});
document.addEventListener('fullscreenchange',()=>{
  const yes=!!document.fullscreenElement;
  put('fullscreen',icon(yes?'min':'max'));
  title($('fullscreen'),yes?'Exit full screen':'Full screen');
});
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
window.addEventListener('hashchange',()=>{
  if(location.hash===lastHash)return;
  lastHash=location.hash;
  openHash(lastHash);
});
window.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey||sheets.live)return;
  if(e.key!=='Escape'&&/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))return;
  if(e.key==='Escape'){
    if(playing)stop();
    else if(tape){endTape();refresh()}
    else if(s.scan)finishScan();
    else if(s.compare)compare();
    else if(s.expanded){s.expanded=false;refresh()}
    return;
  }
  if(e.key==='?'||e.key==='F1'){e.preventDefault();sheets.open('help');return}
  if(e.target!==$('map')&&e.target!==document.body)return;
  if(e.key===' '){e.preventDefault();playback(!playing);return}
  stop();
  const f=atlas.project(),v=s.v;
  const dx=e.key==='ArrowLeft'?-1:e.key==='ArrowRight'?1:0;
  const dy=e.key==='ArrowUp'?-1:e.key==='ArrowDown'?1:0;
  if(dx||dy){
    e.preventDefault();
    if(e.shiftKey){v.heading+=dx*10;if(!s.flat)v.pitch-=dy*6}
    else [v.x,v.y]=f.map(f.cx+dx*60,f.cy+dy*60);
    draw();return;
  }
  const code=e.key.toLowerCase();
  const keymap={'+':['zoom','in'],'=':['zoom','in'],'-':['zoom','out'],home:['reset'],n:['north'],m:['flat'],
    c:['compare'],',':['step','-1'],'.':['step','1'],f:['fullscreen']};
  if(Object.hasOwn(keymap,code)){e.preventDefault();changeView(...keymap[code]);return}
  if(code==='q'||code==='e')v.heading+=code==='q'?-12:12;
  else if((code==='w'||code==='s')&&!s.flat)v.pitch+=code==='s'?-7:7;
  else return;
  e.preventDefault();draw();
});
$('survey-ui').addEventListener('input',write);
$('wipe').oninput=e=>{s.portion=Number(e.target.value);atlas.wipe();write()};
let sizeFrame;
window.addEventListener('resize',()=>{
  clearTimeout(sizeFrame);
  sizeFrame=setTimeout(refresh,115);
});
pointers(atlas,stop,selectModel,measure);
rail(s,setYear,stop);
card(s);
if(firstScene)sheets.open('scenes',firstScene);
else if(firstPic)sheets.open('pictures');
document.body.setAttribute('aria-busy','true');
atlas.init();
