// Perspective pairs, authored in Blender and rendered with the same scene
// graph as the live map. These are illustrations. Only the separate assets
// and original documents underneath are treated as evidence.
import scenes from '../../research/data/scenes.json' with {type:'json'};
import {place,places,asset,prefix,link,host,pad} from './collection.js';
import {$,act,esc,bt,control,icon,option,outbound} from './html.js';
import {fresh} from './files.js';
import {bindPins,pinLayer,pinControl,pinGuide} from './scene-pins.js';

export const sceneById=new Map(scenes.map(s=>[s.id,s]));
const forPair=(f,pair)=>f.pair===pair||f.related?.includes(pair);
export const forActivity=pair=>scenes.filter(f=>forPair(f,pair));
export function sceneFor(s){
  const local=scenes.filter(f=>f.place===s.id);
  const score=f=>{
    const [a,b]=f.years, y=s.v.year;
    return (forPair(f,s.pair)?0:40)+Math.min(Math.abs(y-a),Math.abs(y-b),25);
  };
  return local.sort((a,b)=>score(a)-score(b))[0].id;
}
export function sceneFromHash(hash){
  const id=new URLSearchParams(hash.replace(/^#/,'')).get('scene');
  return sceneById.has(id)?id:'';
}
export const addScene=(hash,scene)=>hash+(scene?'&scene='+scene.id:'');

function evidenceButton([id,name]){
  const a=asset.get(id);
  return '<button class="scene-source" '+act('asset',id)+'>'+
    '<img loading="lazy" src="'+esc(prefix+a.file)+'" width="74" height="51" alt="">'+
    '<span>'+esc(name)+'<small>'+esc(a.kind==='photo'?a.creator:'Ordnance Survey · NLS')+'</small></span>'+icon('zoom',17)+'</button>';
}
function sources(f){
  return f.refs.map(k=>{
    const doc=link.get(k);
    return '<li>'+outbound(doc.url,k+' · '+doc.title,'source-link')+'</li>';
  }).join('');
}
function nav(f,index){
  const n=scenes.length;
  return '<div class="scene-nav">'+
    control('switch-scene','Previous scene','left',scenes[(index+n-1)%n].id)+
    '<label><span aria-hidden="true">'+icon('list',16)+'All '+n+' scenes</span><select id="pick-scene" aria-label="Choose a 3D scene">'+places.map(p=>
      '<optgroup label="'+esc(p.name)+'">'+scenes.filter(t=>t.place===p.id).map(t=>
        option(t.id,t.title+' · '+t.years.join(' / '),t===f)).join('')+'</optgroup>').join('')+
    '</select></label>'+control('switch-scene','Next scene','right',scenes[(index+1)%n].id)+'</div>';
}
function controls(f){
  const [a,b]=f.years;
  const label=(year,pct)=>'<button type="button" data-show="'+pct+'" aria-pressed="false">'+year+'</button>';
  return '<div class="scene-tools">'+
    '<div role="group" aria-label="Show a whole year or split the picture">'+label(a,100)+
    '<button type="button" data-show="50" aria-pressed="true">'+icon('compare',16)+'Split</button>'+label(b,0)+'</div>'+
    pinControl()+'<span class="scene-hint">Drag to compare</span>'+
    '<button id="big-scene" class="square" aria-label="Larger picture" title="Larger picture" aria-pressed="false">'+icon('max')+'</button></div>';
}
function photo(f){
  const pic=i=>'<img src="'+esc(fresh('map/views/'+f.id+'-'+f.years[i]+'.webp'))+
    '" draggable="false" width="1485" height="900" alt="'+esc(f.years[i]+' model. '+f.alt[i])+'">';
  return '<figure class="scene-pair">'+
    '<div class="scene-frame" id="scene-frame">'+pic(1)+pic(0)+
      '<span class="scene-year" aria-hidden="true">'+f.years[0]+'</span><span class="scene-year" aria-hidden="true">'+f.years[1]+'</span>'+
      '<i aria-hidden="true" class="scene-wipe">'+icon('grip',23)+'</i>'+
      '<input type="range" min="0" max="100" step="1" id="scene-split" aria-label="How much of '+f.years[0]+' to show" value="50">'+
    pinLayer(f)+'</div>'+controls(f)+pinGuide(f)+
    '<figcaption>3D reconstruction · estimated details'+(f.years[1]===2027?' · 2027 uses evidence to Dec 2026':'')+
      '<span>© OpenStreetMap contributors · © Environment Agency · <button '+act('credits')+'>Credits</button></span></figcaption></figure>';
}

export function comparison(id){
  const f=sceneById.get(id),idx=scenes.indexOf(f);
  return {style:'scenes',over:place.get(f.place).name+' · Scene '+pad(idx+1)+' of '+scenes.length,
    title:f.title,body:'<div class="scene-layout">'+photo(f)+
    '<div class="scene-notes">'+nav(f,idx)+
    '<div class="ask-scene"><p>'+esc(f.question)+'</p>'+
    '<details id="scene-answer"><summary>Show a clue</summary><p>'+esc(f.answer)+'</p></details></div>'+
    '<h3>Look at the evidence</h3>'+f.assets.map(evidenceButton).join('')+
    '<details class="scene-docs" id="scene-docs"><summary>Teacher notes &amp; originals</summary><p>'+esc(f.detail)+'</p>'+
    '<ul>'+sources(f)+'</ul></details>'+
    bt('scene-map','Find on map','map',id,'primary')+'</div></div>'};
}

// The visible grip is near the bottom of the picture, away from the
// browser's native range thumb. Use the picture itself for pointer input.
function bindSplitDrag(frame,field,change){
  let drag=null;
  function position(x){
    const percent=100*(x-drag.origin)/drag.width;
    change(Math.max(0,Math.min(100,percent)));
  }
  frame.onpointerdown=e=>{
    if(drag||!e.isPrimary||e.button!==0||e.target.closest('[data-pin]'))return;
    const grip=e.target.closest('.scene-wipe')?.getBoundingClientRect();
    const {left,width}=frame.getBoundingClientRect();
    // Keep the original grab point, even on the edge of the round handle.
    const offset=grip?e.clientX-(grip.left+grip.width/2):0;
    drag={id:e.pointerId,x:e.clientX,y:e.clientY,origin:left+offset,width,
      active:!!grip||e.pointerType!=='touch'};
    frame.setPointerCapture(e.pointerId);
    if(e.pointerType!=='touch'){
      e.preventDefault();
      field.focus({preventScroll:true});
    }
    if(drag.active&&!grip)position(e.clientX);
  };
  frame.onpointermove=e=>{
    if(e.pointerId!==drag?.id)return;
    // Away from the grip, leave vertical swipes to the scrolling notes.
    if(!drag.active){
      const dx=Math.abs(e.clientX-drag.x);
      if(dx<5||dx<Math.abs(e.clientY-drag.y))return;
      drag.active=true;
    }
    position(e.clientX);
  };
  frame.onpointerup=e=>{
    if(e.pointerId!==drag?.id)return;
    if(drag.active||Math.abs(e.clientY-drag.y)<5)position(e.clientX);
    drag=null;
  };
  frame.onpointercancel=frame.onlostpointercapture=e=>{
    if(e.pointerId===drag?.id)drag=null;
  };
}

export function bindComparison(page,swap){
  const f=sceneById.get(page.value),[a,b]=f.years;
  const field=$('scene-split'),frame=$('scene-frame'),big=$('big-scene');
  const years=frame.querySelectorAll('.scene-year');
  const choices=$('sheetBody').querySelectorAll('[data-show]');
  let shown,pins;
  function change(percent){
    // Draw at pointer precision. Keyboard steps and spoken values use whole percentages.
    const n=Math.round(percent);
    page.split=n===0||n===100?n:percent;
    frame.style.setProperty('--split',page.split+'%');
    if(shown===n){pins?.update();return}
    shown=n;
    field.value=n;
    frame.classList.toggle('scene-full',n===0||n===100);
    years[0].hidden=n<21;years[1].hidden=n>79;
    pins?.update();
    field.setAttribute('aria-valuetext',n+' percent '+a+', '+(100-n)+' percent '+b);
    for(const choice of choices){
      const percent=+choice.dataset.show;
      choice.setAttribute('aria-pressed',String(percent===50?n>0&&n<100:n===percent));
    }
  }
  function enlarge(on){
    page.big=on;
    $('sheet').classList.toggle('project-scene',on);
    pins?.layout();
    big.innerHTML=icon(on?'min':'max');
    big.setAttribute('aria-pressed',String(on));
    big.setAttribute('aria-label',big.title=on?'Back to notes':'Larger picture');
  }
  change(page.split??50);
  pins=bindPins(f,page,frame,change);
  field.oninput=()=>change(+field.value);
  bindSplitDrag(frame,field,change);
  for(const button of choices)button.onclick=()=>change(+button.dataset.show);
  $('pick-scene').onchange=e=>swap(e.target.value);
  for(const key of ['scene-answer','scene-docs']){
    const el=$(key);
    el.open=!!page[key];el.ontoggle=()=>{page[key]=el.open};
  }
  big.onclick=()=>{enlarge(!page.big);$('sheetBody').scrollTop=0};
  enlarge(!!page.big);
  for(const img of frame.querySelectorAll('img')){
    function missing(){
      if(!frame.querySelector('.missing-scene'))frame.insertAdjacentHTML('beforeend',
        '<p class="missing-scene" role="alert">One picture did not load. Try again or use Find on map.</p>');
    }
    img.onerror=missing;
    if(img.complete&&!img.naturalWidth)missing();
  }
  const resize=new ResizeObserver(pins.layout);
  resize.observe(frame);
  return resize;
}

export function shareScene(scene,hash){
  return {title:'Share this scene',over:place.get(scene.place).name,body:
    '<div class="intro"><div><h3>'+esc(scene.title)+' · '+scene.years.join(' and ')+'</h3>'+
    '<p>The link opens this 3D comparison with the clue hidden.</p></div></div>'+
    '<input class="share-url" id="share-url" aria-label="Link to this scene" readonly value="'+esc(host+addScene(hash,scene))+'">'+
    '<div class="actions">'+bt('copy','Copy link','copy','','primary')+'</div>'+
    '<div class="muted" role="status" id="copy-status"></div>'};
}
