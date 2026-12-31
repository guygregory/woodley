import {forActivity} from './closeups.js';
import {overlayLink} from './surveys.js';
import {esc,$,act,bt,control,icon,row,outbound,option,label,put} from './html.js';
import {places,place,picture,trail,asset,link,event,story,pad,choices,displayYear,
        evidence,trails,history,footnotes,gallery,catalogue,repo,pack,pdf} from './collection.js';
import {specimen,typeName} from './card.js';

const shapeSheet='research/classroom/shapes.pdf';
const shapeLink=()=>outbound(shapeSheet,'Print the shape cards','quiet','download');
const openExternal=(url,text)=>outbound(url,text,'source-link','link');
const original=(o)=>{
  const s=link.get(o.source);
  const local=[...asset.values()].find(a=>a.download===s.url||a.kind==='photo'&&a.source===s.id);
  const nearby=local?'<div class="actions">'+bt('asset','Enlarge','picture',local.id,'quiet')+
    overlayLink({asset:local.id,label:o.label})+'</div>':'';
  const url=s[o.target||'url']+(o.page?'#page='+o.page:'');
  return '<div class="record"><div>'+label(s.id+' · '+s.kind)+
    '<h3>'+esc(o.label)+'</h3>'+(o.cue?'<p>'+esc(o.cue)+'</p>':'')+
    '<p class="muted">'+esc(s.title)+' · '+esc(s.by)+(o.page?' · page '+o.page:'')+'</p>'+nearby+'</div>'+
    openExternal(url,s.kind.includes('Catalogue')?'Read catalogue':o.page?'Open p. '+o.page:'See original')+'</div>';
};
export function credit(p,full=false){
  const a=asset.get(p.asset),s=link.get(p.source);
  const lead=esc(s.id)+(full?' · '+esc(s.title)+' · '+esc(s.date):'');
  const by=a?esc(a.credit)+' · '+openExternal(a.license_url,a.license):esc(s.by)+' · '+esc(p.style);
  const suffix=a?(full?' '+esc(a.change):a.kind==='map'?' · crop':''):'';
  return '<span class="attribution">'+openExternal(a?.original||s.url+(p.page?'#page='+p.page:''),lead)+' · '+by+suffix+
    (p.model?' · '+openExternal(repo+'map/NOTICE.md','© OpenStreetMap contributors · © Environment Agency 2025'):'')+'</span>';
}
const links=ids=>[...new Set(ids)].map(id=>{
  const s=link.get(id);
  if(!s)return '';
  return '<details class="citation"><summary><span class="code">'+esc(id)+'</span><span>'+esc(s.title)+'</span></summary>'+
    '<p>'+esc(s.by)+' · '+esc(s.date)+' · '+esc(s.kind)+'</p><p>'+esc(s.locator)+'</p>'+
    '<div class="actions">'+openExternal(s.url,s.kind.includes('Catalogue')?'Read the catalogue':'Open original')+
    (s.other_url?openExternal(s.other_url,'Related record'):'')+'</div></details>';
}).join('');
export function records(ids){return '<section class="sources">'+links(ids)+'</section>'}
export function pairList(items,action='pair'){
  return items.map(q=>{
    const p=q.panels.find(p=>p.asset)||q.panels[0];
    const a=asset.get(p.asset);
    return '<button class="pair-row" '+act(action,q.id)+'>'+
      (a?'<img src="research/'+a.file+'" loading="lazy" alt="">':'<span class="letter">'+icon('file',24)+'</span>')+
      '<span class="pair-copy">'+label(pad(q.number)+' · '+q.years.join(' / '))+
      '<b>'+esc(q.name)+'</b><small>'+esc(q.question)+'</small></span>'+icon('right')+'</button>';
  }).join('');
}
function trailsList(){
  return trails.map(t=>'<button class="trail-link" '+act('trail-detail',t.id)+'>'+
    '<span class="trail-icon">'+icon('trail',23)+'</span><span><b>'+esc(t.name)+'</b>'+
    '<small>'+esc(t.time)+' · '+t.cards.length+' clues</small></span>'+icon('right',18)+'</button>').join('');
}
function panel(p,index){
  return '<figure class="panel"><figcaption><span class="letter">'+(index?'B':'A')+'</span>'+
    '<strong>'+esc(p.label)+'</strong><small>'+esc(typeName(p))+'</small></figcaption>'+
    '<button class="specimen" '+act('zoom-panel',index)+' aria-label="Look closer at '+(index?'B':'A')+', '+esc(p.label)+'">'+
    specimen(p)+'<span class="look">'+icon('zoom',16)+' Look closer</span></button>'+
    '<div class="caption">'+credit(p)+'</div>'+overlayLink(p)+'</figure>';
}
export function pictures(s){
  const q=picture.get(s.pair),t=trail.get(s.trail),c=choices(s.id);
  const n=c.findIndex(i=>i.id===s.pair);
  const last=t?s.step===t.cards.length-1:false;
  const nav=t?
    '<div class="row lesson-controls">'+control('lesson-step','Previous clue','left',-1,'square',s.step===0?'disabled':'')+
      '<b>'+(s.step+1)+' / '+t.cards.length+'</b>'+bt('lesson-step',last?'Finish trail':'Next clue','right',1,'primary')+'</div>':
    (c.length>1?'<div class="row lesson-controls">'+control('next-pair','Previous picture pair','left',-1)+
      '<button '+act('clues')+'>'+(n+1)+' of '+c.length+' '+icon('down',15)+'</button>'+
      control('next-pair','Next picture pair','right',1)+'</div>':'');
  const [a,b]=q.panels.map(displayYear);
  return {title:q.question,over:(t?t.name:place.get(s.id).name)+' · Clue '+pad(q.number),style:'evidence',
    body:'<div class="pair">'+q.panels.map(panel).join('')+'</div>'+
      '<div class="picture-tools"><div class="actions">'+
      bt('hint','Help','light','','quiet','aria-expanded="false" aria-controls="answer"')+
      bt('answer','Reveal','eye','','bright','aria-expanded="false" aria-controls="answer"')+'</div>'+
      '<div class="row">'+bt('teacher','Teacher & originals','book','','arrow-text')+nav+'</div></div>'+
      '<div id="answer" hidden aria-live="polite"></div>'+
      '<div class="evidence-links">'+
      bt('dismiss','Back to map','back','','arrow-text')+
      (a!==b?bt('match','Compare '+Math.min(a,b)+' and '+Math.max(a,b)+' in the model','compare','','arrow-text'):bt('match','See '+a+' in the model','cube','','arrow-text'))+
      bt('clues','All clues for this place','list','','arrow-text')+'</div>'};
}
export function reveal(s,button){
  const q=picture.get(s.pair);
  const hint=button.dataset.do==='hint',show=button.getAttribute('aria-expanded')!=='true';
  for(const b of document.querySelectorAll('.picture-tools [aria-expanded]'))b.setAttribute('aria-expanded','false');
  button.setAttribute('aria-expanded',String(show));
  const el=$('answer');
  el.hidden=!show;
  el.innerHTML=show?'<strong>'+esc(hint?q.help:q.reveal)+'</strong>'+(hint?'':'<p>'+esc(q.follow_up)+'</p>'):'';
  if(show)el.scrollIntoView({block:'nearest'});
}
export function detail(s,value,picOnly=false){
  const q=picture.get(s.pair);
  const a=picOnly?asset.get(value):null;
  const p=a?{kind:a.kind,label:a.title||link.get(a.source).date,alt:a.alt,source:a.source,asset:value}:q.panels[+value];
  const pane=+value===0?'A':'B';
  const other=+value===0?1:0;
  return {title:p.label,over:a?(a.title?a.date:'Original map'):(pane+' · Clue '+pad(q.number)),style:'large-picture',
    body:'<div class="zoom-area" id="zoom-area" tabindex="0" aria-label="Enlarged picture. Use the plus and minus keys, then drag to explore.">'+
       '<div class="zoom-image" id="zoom-image">'+specimen(p)+'</div></div>'+
      '<div class="zoom-tools">'+control('magnify','Zoom out','minus',-1)+
      bt('magnify','Fit','','fit','arrow-text','id="fit"')+control('magnify','Zoom in','plus',1)+
      (a?'':bt('switch-picture','Picture '+(other?'B':'A'),other?'right':'left',other,'quiet'))+'</div>'+
      '<div class="caption">'+credit(p,true)+'</div>'+
      '<div class="actions">'+overlayLink(p)+(a?
        '<p class="muted">'+esc(a.alt)+'</p>':
        bt('pictures','See both clues','picture','','quiet')+
        bt('teacher','Teacher & originals','book','','arrow-text')+
        bt('show-date','Show '+displayYear(p)+' in the model','cube',displayYear(p),'arrow-text'))+'</div>'};
}
export function bindEnlarge(){
  const area=$('zoom-area'),img=$('zoom-image');
  let zoom=1,x=0,y=0,grab=null;
  function draw(){
    const dx=area.clientWidth*(zoom-1)*.5,dy=area.clientHeight*(zoom-1)*.5;
    x=Math.max(-dx,Math.min(dx,x));y=Math.max(-dy,Math.min(dy,y));
    img.style.transform='translate('+x+'px,'+y+'px) scale('+zoom+')';
    area.classList.toggle('grab',zoom>1);
    $('fit').textContent=zoom===1?'Fit':Math.round(100*zoom)+'% · Fit';
  }
  const change=v=>{
    zoom=v==='fit'?1:Math.min(5,Math.max(1,zoom*(+v>0?1.4:1/1.4)));
    draw();
  };
  for(const b of document.querySelectorAll('[data-do=magnify]'))b.onclick=()=>change(b.dataset.val);
  area.onkeydown=e=>{
    if(e.key==='+'||e.key==='='||e.key==='-'){e.preventDefault();change(e.key==='-'?-1:1)}
    if(e.key.startsWith('Arrow')){
      e.preventDefault();x+=e.key==='ArrowRight'?-50:e.key==='ArrowLeft'?50:0;
      y+=e.key==='ArrowDown'?-50:e.key==='ArrowUp'?50:0;draw();
    }
  };
  area.onwheel=e=>{
    if(!e.ctrlKey){e.preventDefault();change(e.deltaY>0?-1:1)}
  };
  area.onpointerdown=e=>{
    area.setPointerCapture(e.pointerId);
    grab=[e.clientX,e.clientY,x,y];
  };
  area.onpointermove=e=>{if(grab&&zoom>1){x=grab[2]+e.clientX-grab[0];y=grab[3]+e.clientY-grab[1];draw()}};
  area.onpointerup=e=>{
    if(grab&&Math.abs(e.clientX-grab[0])+Math.abs(e.clientY-grab[1])<4)change(zoom===1?1:'fit');
    grab=null;
  };
  area.onpointercancel=()=>{grab=null};
}
export function teacher(s){
  const q=picture.get(s.pair),line=story(s.id,s.v.year,s.pair),note=event.get(line.id);
  const selected=gallery.filter(g=>g.pair===q.id);
  return {title:q.name,over:'Teacher & originals · '+place.get(s.id).name,body:
    '<div class="intro"><h3>'+esc(q.question)+'</h3><p>'+esc(q.reveal)+'</p></div><p>'+esc(q.teacher_note)+'</p>'+
    (trail.get('shapes').cards.includes(q.id)?'<div class="actions">'+shapeLink()+'</div>':'')+
    '<h3>Compare this place in 3D</h3><div class="actions">'+forActivity(q.id).map(f=>
      bt('scenes',f.title+' · '+f.years.join(' / '),'camera',f.id)).join('')+'</div>'+
    '<h3>Open the originals</h3><p class="muted">Check each external page privately before sharing it. A catalogue tells you where a document is kept.</p>'+
    q.panels.map((p,j)=>{
      const a=asset.get(p.asset),src=link.get(p.source);
      return '<div class="record"><div>'+label((j?'B':'A')+' · '+p.source+' · '+p.label)+'<h3>'+esc(src.title)+'</h3>'+
        '<p>'+esc(p.alt)+'</p><p class="caption">'+credit(p,true)+'</p></div>'+
        openExternal(a?.original||src.url,src.kind.includes('Catalogue')?'Read catalogue':a?.kind==='map'?'Open full map':'See original')+'</div>';
    }).join('')+q.originals.map(original).join('')+
    (selected.length?'<h3>More to look for</h3>'+selected.map(g=>'<p><b>'+esc(g.title)+'</b> · '+esc(g.cue)+'</p>'+
        g.originals.filter(o=>!q.originals.some(p=>p.source===o.source&&p.target===o.target)&&!q.panels.some(p=>p.source===o.source)).map(original).join('')).join(''):'')+
    '<h3>The current map story</h3>'+factSummary(note)+
    '<h3>Source notes</h3>'+records([...q.sources,...note.sources])+
    '<div class="actions">'+bt('pictures','Open the question','picture','','primary')+
     bt('archive','Search this place','search',s.id)+outbound(repo+'research/'+place.get(s.id).chapter,'Full history','quiet')+'</div>'};
}

export function classroom(s){
  return {title:'Classroom',over:'Key Stage 1 · teacher led',style:'classroom',body:
    '<div class="intro">'+icon('chat',27)+'<div><h3>Start with a picture</h3><p>Read the question aloud. Ask the class to point to a clue. Try Help, then Reveal when everyone has had a go.</p></div></div>'+
    '<div class="actions">'+bt('pictures','Try this question','picture','','primary')+bt('all-pairs','All '+evidence.length+' activities','book')+
    bt('scenes','3D scenes up close','camera')+
    bt('archive','Find a record','search','all')+bt('all-surveys','Historic overlays','layers')+'</div>'+
    '<h3>Take a short trail</h3><div class="trails">'+trailsList()+'</div>'+
    '<h3>Plan a lesson</h3><p>Each trail sets the map at a useful viewpoint. Choose Teacher & originals to preview the external records. You can return to the map without losing your place.</p>'+
    '<div class="actions">'+bt('gallery','Originals for the projector','picture','all')+bt('basis','How certain are we?','info')+'</div>'+
    '<h3>Away from the internet</h3><p>Save the picture pack on the classroom computer. It includes the local pictures, extracts, questions and source notes. Full archive links and the live map need a connection.</p>'+
    '<div class="actions"><a href="'+pack+'" download="woodley-pictures.html" class="primary">'+icon('download',18)+' Offline pack</a>'+
    outbound(pdf,'Printable PDF · '+(4+2*evidence.length)+' pages','quiet')+outbound(pack,'Open picture pack','quiet')+shapeLink()+'</div>'+
    '<p class="muted">No pupil profiles, names or answers are collected. Saved views stay on this device. The public link contains only map settings and clue IDs.</p>'};
}
export function trailPage(s,id,finish=false){
  const t=trail.get(id);
  return {title:t.name,over:'Class trail · '+t.time,body:
    '<div class="intro"><div><h3>'+(finish?'One last question':'For the teacher')+'</h3><p>'+esc(finish?t.finish:t.aim)+'</p></div></div>'+
    '<div class="actions">'+bt('start-trail',finish?'Try again':'Start trail','play',id,'primary')+
    (id==='shapes'?shapeLink():'')+
    (s.trail?bt('end-trail','Leave trail','close'):'')+bt('class','All trails','trail')+'</div>'+
    '<h3>'+t.cards.length+' clues</h3>'+t.cards.map((k,j)=>pairList([picture.get(k)],'trail-'+id)).join('')};
}
export function listPairs(s,all=false){
  const ids=all?places.map(p=>p.id):[s.id];
  return {title:all?'All picture questions':place.get(s.id).name,over:'Choose a clue',body:
    ids.map(id=>(all?'<h3>'+pad(place.get(id).number)+' · '+esc(place.get(id).name)+'</h3>':'')+
      '<div class="pair-list">'+pairList(choices(id))+'</div>').join('')+
    '<div class="actions">'+bt('gallery','Projector originals','picture',all?'all':s.id)+bt('archive','Search the records','search',all?'all':s.id)+'</div>'};
}
export function projector(s,id){
  const groups=gallery.filter(g=>id==='all'||g.place===id);
  return {title:'Originals for the projector',over:'Check privately before sharing',body:
    '<p>Look for these details in the original records online. A picture, a plan and a catalogue description can tell us different things.</p>'+
    groups.map(g=>'<section><h3>'+esc(g.title)+'</h3><p>'+esc(g.cue)+'</p>'+g.originals.map(original).join('')+
      bt('pair','Try the local activity','picture',g.pair,'arrow-text')+'</section>').join('')};
}

export function factSummary(e){
  return '<div class="fact"><span class="brow">'+esc(e.date)+' · '+esc(e.basis)+'</span><p>'+esc(e.finding)+'</p>'+
    '<p class="limit"><b>What is uncertain?</b> '+esc(e.limit)+'</p>'+
    '<div class="actions">'+bt('fact','Source records','book',e.id,'arrow-text')+'</div></div>';
}
export function factPage(s,id){
  const e=event.get(id);
  const related=e.pairs.map(k=>picture.get(k)).filter(Boolean);
  const show=e.end_year>=1820&&e.id!=='accident';
  return {title:e.date,over:e.places.map(i=>place.get(i).name).join(' · '),body:
    '<div class="intro"><div>'+label(e.basis)+'<h3>'+esc(e.finding)+'</h3></div></div>'+
    '<p><b>What is uncertain?</b> '+esc(e.limit)+'</p>'+
    (show?'<div class="actions">'+bt('visit-event','See this time on the map','cube',id,'primary')+
     bt('archive','Search related records','search',e.places.includes(s.id)?s.id:e.places[0])+'</div>':
     '<p class="muted">This background note is outside the pupil timeline.</p>')+
    '<h3>Source records</h3>'+records(e.sources)+(related.length?'<h3>Questions to try</h3>'+pairList(related):'')};
}
export function archivePage(s,id,query){
  const a=query||{id:id==='all'?'':id,word:'',kind:'events'};
  return {title:'Search the records',over:'Teacher collection · '+history.length+' findings · '+catalogue.length+' sources',style:'archive',body:
    '<div class="search-filters"><label>Place<select id="area">'+option('','All ten places')+
    places.map(p=>option(p.id,p.name,p.id===a.id)).join('')+'</select></label>'+
    '<label>Look in<select id="kind">'+[['events','Dated findings'],['assets',asset.size+' pictures'],['sources','Source register'],['proposals','Plans and proposals']].map(([k,n])=>option(k,n,k===a.kind)).join('')+'</select></label>'+
    '<label>Search<input id="query" type="search" placeholder="Year, word or code" value="'+esc(a.word)+'" autocomplete="off"></label></div>'+
    '<p role="status" class="muted" id="resultsCount"></p><div id="results"></div>'};
}
export function bindSearch(onEdit){
  const draw=()=>{
    const id=$('area').value,kind=$('kind').value,word=$('query').value;
    onEdit({id,kind,word});
    const words=word.toLowerCase().trim().split(/\s+/);
    const includes=v=>!id||v.places?.includes(id);
    const matches=str=>words.every(w=>str.toLowerCase().includes(w));
    const area=history.filter(includes),media=[...asset.values()].filter(includes);
    let found,body;
    if(kind==='sources'){
      const codes=new Set([...area.flatMap(e=>e.sources),...media.map(a=>a.source),
        ...choices(id).flatMap(q=>q.sources),...(place.get(id)?.sources||[]),
        ...gallery.filter(g=>g.place===id).flatMap(g=>g.originals.map(o=>o.source))]);
      found=catalogue.filter(i=>(!id||codes.has(i.id))&&matches([i.id,i.title,i.by,i.date,i.kind,i.locator].join(' ')));
      body=records(found.map(i=>i.id));
    }else if(kind==='assets'){
      found=media.filter(i=>matches([i.id,i.title,i.source,link.get(i.source).date,i.alt,i.credit].join(' ')));
      body='<div class="asset-grid">'+found.map(i=>'<button '+act('asset',i.id)+'><img loading="lazy" src="research/'+i.file+'" alt="'+esc(i.alt)+'"><span>'+
        esc(i.source)+' · '+esc(i.date||link.get(i.source).date)+'<small>'+esc(i.credit)+' · '+esc(i.license)+(i.kind==='map'?' · crop':'')+'</small></span></button>').join('')+'</div>';
    }else{
      found=area.filter(e=>(kind!=='proposals'||e.basis==='proposal'||e.id==='hub')&&matches([e.date,e.finding,e.limit,e.basis,...e.sources,...e.sources.map(k=>link.get(k).title)].join(' ')));
      body=found.map(e=>'<button class="fact-row" '+act('fact',e.id)+'><span>'+esc(e.date)+'</span><span>'+
        (e.id==='accident'?'<b>Teacher only · sensitive record</b>':esc(e.finding))+'<small>'+esc(e.basis)+' · '+esc(e.sources.join(' · '))+'</small></span>'+icon('right')+'</button>').join('');
    }
    $('resultsCount').textContent=found.length+' '+(found.length===1?'result':'results')+(found.length===0?' · Try a shorter phrase or choose all places.':'');
    put('results',body);
  };
  $('query').oninput=draw;$('area').onchange=draw;$('kind').onchange=draw;
  draw();
}
