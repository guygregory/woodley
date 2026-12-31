// Anchors in the original 33:20 picture, never the surrounding dialog.
// Each statement has its own source and only belongs to its specified year.
import catalogue from '../../research/data/scene-pins.json' with {type:'json'};
import {asset,prefix,link} from './collection.js';
import {$,act,esc,icon,outbound} from './html.js';

const labels={record:'In the evidence',estimate:'Our best guess',artist:'An artist’s choice'};
export const scenePins=f=>catalogue[f.id];

// The tip must touch the feature, even if two clues share a very small
// area. Try the four directions in order, choosing the most labels that
// fit. There are at most four pins, with many behind the other photograph.
const directions=[[0,-22,0],[0,22,180],[-22,0,-90],[22,0,90]];
export function arrange(f,split,w,h,tabs){
  const line=w*split/100,full=split===0||split===100;
  const choices=scenePins(f).map(pin=>{
    const x=pin.x*w/100,y=pin.y*h/100,left=pin.year===f.years[0];
    if(left?x>=line:x<=line)return [];
    const result=[];
    for(const [dx,dy,angle] of directions){
      const u=x+dx,v=y+dy;
      if(u<22||u>w-22||v<22||v>h-22)continue;
      if(!full){
        const gap=(u-line)*(left?-1:1);
        if(gap<24||gap<47&&Math.abs(v-h*.81)<45)continue;
      }
      if(tabs.some(t=>u+22>t.x&&u-22<t.x+t.w&&v+22>t.y&&v-22<t.y+t.h))continue;
      result.push({u,v,angle});
    }
    return result;
  });
  let best=[],score=-1;
  const selected=[],possible=choices.filter(q=>q.length).length;
  function fit(i,n){
    if(score===possible||n+choices.length-i<=score)return;
    if(i===choices.length){best=selected.slice();score=n;return}
    for(const c of choices[i]){
      if(selected.some(s=>s&&Math.abs(s.u-c.u)<43.99&&Math.abs(s.v-c.v)<43.99))continue;
      selected.push(c);fit(i+1,n+1);selected.pop();
    }
    selected.push(null);fit(i+1,n);selected.pop();
  }
  fit(0,0);
  return best;
}

export function pinControl(){
  return '<button type="button" id="pin-toggle" aria-label="Show evidence pins" title="Show evidence pins" '+
    'aria-controls="scene-pins pin-guide" aria-expanded="false">'+icon('pin',18)+'<span>Evidence</span></button>';
}

export function pinLayer(f){
  return '<div id="scene-pins" hidden>'+scenePins(f).map(({x,y,year,title},i)=>
    '<button type="button" class="scene-pin" data-pin="'+i+'" style="left:'+x+'%;top:'+y+'%" '+
    'aria-label="'+esc('Evidence '+(i+1)+', '+year+', '+title)+'" aria-controls="pin-reading" aria-pressed="false">'+
    '<b>'+(i+1)+'</b></button>').join('')+'</div>';
}

export function pinGuide(f){
  return '<div id="pin-guide" hidden><div class="pin-choices" role="group" aria-label="Choose a feature and show its year">'+
    scenePins(f).map(({title,year},i)=>'<button type="button" data-pin="'+i+'" aria-controls="pin-reading" aria-pressed="false">'+
      '<b>'+(i+1)+'</b><span>'+esc(title)+' <small>'+year+'</small></span></button>').join('')+
    '</div><div id="pin-reading" aria-live="polite" aria-atomic="true"></div></div>';
}

export function reading(f,i){
  if(i==null)return '<p class="pin-intro">Pick a number on the picture or choose a clue above.</p>';
  const pin=scenePins(f)[i],doc=link.get(pin.source);
  const a=asset.get(pin.image);
  const image=a?'<button class="pin-source" '+act('asset',pin.image)+'>'+
    '<img src="'+esc(prefix+a.file)+'" alt="" width="81" height="63">'+icon('zoom',17)+
    '<span>'+(pin.source===a.source?'Enlarge':'Compare')+' '+(a.kind==='photo'?'photo':'map')+
    ' · '+esc(f.assets.find(([k])=>k===a.id)[1].split(' · ').at(-1))+'</span></button>':'';
  const type=/photo/i.test(doc.kind)?'photo':/map/i.test(doc.kind)?'map':/planning/i.test(doc.kind)?'plan':'record';
  const label=pin.source==='J30'?'Teacher link':'Open '+type;
  return '<div class="pin-reading pin-'+pin.kind+'"><div class="pin-caption">'+
    '<span>'+icon(pin.kind==='record'?'eye':pin.kind==='estimate'?'help':'light',16)+labels[pin.kind]+'</span>'+
    '<strong>'+pin.year+' · '+esc(pin.title)+'</strong></div>'+
    '<p>'+esc(pin.text)+'</p><div class="pin-sources">'+image+
    outbound(doc.url,label+' · '+doc.id,'pin-original')+'</div>'+
    '<small>'+esc(doc.by)+' · '+esc(doc.date)+'</small></div>';
}

export function bindPins(f,page,frame,change){
  const pins=scenePins(f),layer=$('scene-pins'),guide=$('pin-guide'),toggle=$('pin-toggle');
  const dots=[...layer.querySelectorAll('[data-pin]')];
  const controls=[...dots,...guide.querySelectorAll('[data-pin]')];
  const readingBox=$('pin-reading');
  function layout(){
    if(!page.pins)return;
    const layout=frame.closest('.scene-layout');
    const side=getComputedStyle(layout).display==='grid';
    const before=layout.querySelector(side?'.ask-scene':'figcaption');
    if(guide.nextElementSibling!==before)before.before(guide);
    const tabs=[...frame.querySelectorAll('.scene-year:not([hidden])')].map(el=>({
      x:el.offsetLeft,y:el.offsetTop,w:el.offsetWidth,h:el.offsetHeight
    }));
    const placed=arrange(f,page.split,frame.clientWidth,frame.clientHeight,tabs);
    for(const [i,dot] of dots.entries()){
      const spot=placed[i];
      dot.hidden=!spot;
      if(spot)dot.style.setProperty('--angle',spot.angle+'deg');
    }
  }
  function refresh(){
    const on=!!page.pins;
    guide.hidden=layer.hidden=!on;
    toggle.setAttribute('aria-expanded',String(on));
    toggle.setAttribute('aria-label',toggle.title=(on?'Hide':'Show')+' evidence pins');
    for(const el of controls)el.setAttribute('aria-pressed',String(+el.dataset.pin===page.pin));
    readingBox.innerHTML=on?reading(f,page.pin):'';
    layout();
  }
  toggle.onclick=()=>{
    page.pins=!page.pins;
    if(!page.pins)page.pin=null;
    refresh();
  };
  for(const button of controls)button.onclick=()=>{
    const index=+button.dataset.pin,pin=pins[index];
    const left=pin.year===f.years[0];
    // A label can reach a point behind the other year, even in a very
    // narrow split. A visible marker never changes the chosen split.
    const covered=left?pin.x>=page.split:pin.x<=page.split;
    if(covered||dots[index].hidden&&page.split!==0&&page.split!==100)change(left?100:0);
    page.pin=index===page.pin&&!covered?null:index;
    refresh();
    if(page.pin!=null){
      const body=$('sheetBody'),box=body.getBoundingClientRect(),card=readingBox.getBoundingClientRect();
      if(card.bottom>box.bottom)body.scrollTop+=Math.min(card.bottom-box.bottom+8,card.top-box.top);
      else if(card.top<box.top)body.scrollTop+=card.top-box.top-8;
    }
  };
  refresh();
  return {
    layout,
    update(){
      if(!page.pins)return;
      const pin=pins[page.pin];
      if(pin&&(pin.year===f.years[0]?pin.x>=page.split:pin.x<=page.split)){
        page.pin=null;
        refresh();
      }else layout();
    }
  };
}
