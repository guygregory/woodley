import {fresh} from './files.js';
import {layOver,extent} from './surveys.js';
import {Town} from './town.js';
import {Plan} from './flat.js';
import {dataFiles,levels,clamp,terrain,inPeriod} from './geo.js';
import {project,limits} from './projection.js';
import {autoWeather,place,cameras} from './collection.js';
import {labels,traces,positionInfo} from './labels.js';
import {$,toast,put,title} from './html.js';

const onScreen=el=>el.hidden?0:el.getBoundingClientRect().height;
export const phone=()=>matchMedia('(max-width: 740px), (max-height: 565px)').matches;
export const slab=()=>matchMedia('(max-height: 565px) and (orientation: landscape)').matches;

// Keep rendering and annotations in a single projection. Photographs belong
// in a separate window. Their perspective is not a substitute for a survey.
export class Atlas{
  constructor(state,onDraw){
    this.s=state;
    this.onDraw=onDraw;
    this.map=$('map');
    this.surface=$('field');
    this.v3=$('world');
    this.plan=$('plan');
    this.prior=$('earlier');
    this.drawn='';
    this.comparison='';
    this.pending=0;
    this.started=false;
    this.failed=false;
    this.ready=false;
  }
  async init(){
    try{
      const data=this.data=await dataFiles();
      this.levels=levels(data.values,2027);
      this.planMode=new Plan(this.plan,data);
      this.workerViews=new Map();
      this.started=true;
      if(this.s.flat)this.set();
      if(typeof Worker==='function'&&typeof OffscreenCanvas==='function'&&OffscreenCanvas.prototype.transferToImageBitmap){
        try{
          const w=this.worker=new Worker(import.meta.url,{type:'module',name:'Woodley'});
          w.onmessage=({data:msg})=>{
            if(w!==this.worker){msg.frame?.close();return}
            if(msg.kind==='lost'||msg.kind==='error'){this.local(msg.reason||'Drawing context lost');return}
            if(msg.kind==='ready'){
              this.workerReady=true;
            }else if(msg.kind==='frame'){
              this.busy=false;
              this.workerViews.set(msg.key,msg.frame);
              this.workerStats=msg.stats;
              this.map.dataset.assets=msg.stats.models;
              this.map.dataset.backend='worker';
              let pixels=0,kept=0;
              for(const [k,img] of [...this.workerViews.entries()].reverse()){
                pixels+=img.width*img.height;kept++;
                if((pixels>12500000||kept>9)&&k!==this.drawn&&k!==this.comparison){
                  this.workerViews.delete(k);img.close();
                }
              }
            }
            this.set();
          };
          w.onerror=e=>{if(this.worker===w){e.preventDefault();this.local(e.message||'Rendering worker unavailable')}};
          w.postMessage({kind:'init',data,base:document.baseURI});
          return;
        }catch(error){await this.local(error);return}
      }
      await this.local();
    }catch(e){
      console.warn('Local relief could not be loaded.',e);
      this.fallback();
    }
  }
  async local(reason){
    if(this.switching)return;
    this.switching=true;
    if(reason)console.info('Using direct rendering.',String(reason));
    this.worker?.terminate();this.worker=null;this.workerReady=false;this.busy=false;
    this.workerViews?.forEach(img=>img.close());
    this.workerViews?.clear();
    this.comparison='';this.drawn='';
    const next=document.createElement('canvas');
    next.id='world';next.setAttribute('aria-hidden','true');next.hidden=true;
    this.v3.replaceWith(next);
    this.v3=next;
    const gl=next.getContext('webgl2',{antialias:true,alpha:true,powerPreference:'high-performance',preserveDrawingBuffer:true});
    if(gl){
      try{
        this.town=await Town.create(next,this.data);
        this.map.dataset.assets=this.town.models.size;this.map.dataset.backend='direct';
        next.addEventListener('webglcontextlost',e=>{e.preventDefault();this.usePlan('3D paused. You can keep exploring on the flat map.')});
        next.addEventListener('webglcontextrestored',()=>{this.drawn='';this.comparison='';this.failed=false;toast('3D is available again. Choose 3D to return.')});
      }catch(e){console.warn('3D models could not be read.',e);this.usePlan('The 3D models could not load. The map is available in 2D.')}
    }else this.usePlan('This browser is showing the flat map. 3D needs WebGL 2.');
    this.switching=false;
    this.set();
  }
  bitmap(frame,key,year,weather){
    const ready=this.workerViews.get(key);
    if(ready){
      this.workerViews.delete(key);this.workerViews.set(key,ready);
      return ready;
    }
    if(this.workerReady&&!this.busy){
      this.busy=true;
      const {W:w,H:h,cx,cy,v}=frame;
      this.worker.postMessage({kind:'paint',key,w,h,left:2*cx-w,bottom:h-2*cy,
        v:{...v,year},weather,dpr:window.devicePixelRatio||1});
    }
    document.body.setAttribute('aria-busy','true');
    $('working').hidden=!this.ready;
    $('working').textContent='Drawing '+year+'…';
    return null;
  }
  paintWorker(f,primary,other){
    const {s}=this;
    const fresh=primary!==this.drawn;
    const second=s.compare&&other!==this.comparison;
    const main=fresh?this.bitmap(f,primary,s.v.year,s.weather):true;
    if(!main)return false;
    const left=second?this.bitmap(f,other,s.other,autoWeather(s.id,s.other)):true;
    if(!left)return false;
    const copy=(dest,bitmap)=>{
      dest.width=bitmap.width;dest.height=bitmap.height;
      dest.getContext('2d').drawImage(bitmap,0,0);
    };
    if(fresh){copy(this.v3,main);this.drawn=primary}
    if(second){copy(this.prior,left);this.comparison=other}
    const y=s.v.year;
    if(!this.light||this.light.basis.year!==y||this.light.basis.weather!==s.weather||(s.traces&&!this.light.full)){
      this.light={full:s.traces,basis:s.traces?terrain(this.data,y,s.weather):{
        year:y,weather:s.weather,ground:levels(this.data.values,y,s.weather),
        sites:this.data.inventory.sites.filter(a=>inPeriod(a,y)),homes:[],inventory:this.data.inventory
      }};
    }
    return true;
  }

  usePlan(msg){
    this.failed=true;
    this.s.flat=true;
    this.drawn='';this.comparison='';
    if(this.started)this.set();
    if(msg)toast(msg,7000);
  }
  fallback(){
    $('working').hidden=true;
    this.s.basic=true;this.s.scan='';
    $('survey-ui').hidden=true;$('sheet-scan').hidden=true;$('ink-ring').hidden=true;
    document.body.classList.remove('surveying');
    this.started=true;
    this.s.compare=false;
    this.ready=true;
    this.displayBasic();
    toast('The landscape could not load. You can still use the pictures and original records.',7500);
  }
  displayBasic(){
    const id=this.s.id;
    $('poster').src=fresh('map/assets/'+id+'.webp');
    $('poster').alt='Reconstruction of '+place.get(id).name+' in '+cameras[id][5];
    $('poster').hidden=false;
    this.plan.hidden=true;this.v3.hidden=true;this.prior.hidden=true;
    put('pins','');put('traces','');
    $('loading').hidden=true;
    $('status').textContent='Still reconstruction · '+cameras[id][5]+' · Retry';
    for(const id of ['features','tools','key','split'])$(id).hidden=true;
    this.map.setAttribute('aria-label',$('poster').alt);
    this.onDraw();
  }
  get ground(){return this.current?.basis?.ground||this.levels||(()=>0)}
  get current(){return this.s.flat?this.planMode:this.worker?this.light:this.town}
  project(){
    const s=this.s;
    const W=this.map.clientWidth,H=this.map.clientHeight;
    const v={...s.v};
    v.level=this.levels?this.levels(v.x,v.y):0;
    let left=0,bottom=H-($('timeline').getBoundingClientRect().top-this.map.getBoundingClientRect().top)+18;
    if(!phone()&&!s.hidden)left=Math.min($('story').offsetWidth+6,W*.41);
    else if(phone()&&!slab())bottom+=Math.max(50,onScreen($('mini')))+20;
    if(s.compare&&phone()&&!slab())bottom+=Math.max(0,77-onScreen($('mini')));
    bottom=clamp(bottom,0,H*.56);
    if(s.scan){
      left=W>600?0:-38;
      const top=$('survey-ui').getBoundingClientRect().bottom-this.map.getBoundingClientRect().top+9;
      const base=H-($('timeline').getBoundingClientRect().top-this.map.getBoundingClientRect().top)+44;
      bottom=base-top;
      // Derive scale from the actual work area, including portrait tablets.
      const [w,h]=extent(s.scan,s.hunt);
      const areaW=Math.max(164,W-(W>600?153:86)),areaH=Math.max(80,H-base-top);
      const available=Math.min(areaW/w,areaH/h)*Math.max(w,h*1.62);
      v.span*=Math.min(W-left,(H-bottom)*1.62)/available;
      v.pitch=90;
    }
    return project(v,Math.max(1,W),Math.max(1,H),left,bottom,s.flat);
  }
  // Account for the smaller working area of a booking on a narrow screen.
  overview(){
    const f=this.project();
    Object.assign(this.s.v,{x:751,y:447,heading:0,pitch:82,span:clamp(Math.max(1930,2190*(f.W*2-f.cx*2)/(f.cy*2)),1950,3600)});
  }
  wipe(){
    const f=this.frame||this.project();
    const lo=2*f.cx-f.W,hi=f.W;
    const px=lo+(hi-lo)*this.s.portion/100;
    const pct=px/f.W*100;
    $('split').style.setProperty('--wipe',pct+'%');
    $('split').style.setProperty('--centre',f.cx+'px');
    const b=$('wipe');b.value=this.s.portion;
    // The actual range input matches the usable width next to the story.
    b.style.width='calc('+(hi-lo)+'px + 48px)';
    b.style.left=lo-24+'px';
    this.prior.style.clipPath='inset(0 '+(100-pct)+'% 0 0)';
    b.setAttribute('aria-valuetext',this.s.portion+' percent '+this.s.other+', '+(100-this.s.portion)+' percent '+this.s.v.year);
  }
  set(){
    if(this.s.basic){this.displayBasic();return}
    if(!this.started||(this.switching&&!this.s.flat))return;
    if(this.failed)this.s.flat=true;
    cancelAnimationFrame(this.pending);
    this.pending=requestAnimationFrame(()=>{
      this.pending=0;
      try{this.paint()}
      catch(error){
        console.warn('The drawing surface stopped responding.',error);
        if(this.worker&&!this.s.flat)this.local(error);
        else if(!this.s.flat)this.usePlan('Switched to the flat map. All the pictures are still available.');
        else this.fallback();
      }
    });
  }
  paint(){
    const state=this.s;
    limits(state.v);
    const f=this.project(),{W,H,v,cx,cy}=f;
    const engine=this.current;
    const common=[W,H,cx,cy,v.x,v.y,v.span,v.heading,v.pitch,+state.flat].join('/');
    const primary=common+'/'+v.year+'/'+state.weather;
    const other=common+'/'+state.other+'/'+autoWeather(state.id,state.other);
    if(this.worker&&!state.flat){
      if(!this.paintWorker(f,primary,other))return;
    }else{
    const active=engine.canvas;
    let overwrite=false;
    const refresh=state.compare&&this.comparison!==other;
    // Cache the alternate frame. Both sides use the same distance, height
    // datum, orientation and pixel scale, including when the divider moves.
    if(refresh){
      const frame={...f,v:{...v,year:state.other}};
      if(this.drawn!==other){
        engine.change(state.other,autoWeather(state.id,state.other));
        engine.draw(frame);overwrite=true;
      }
      const prior=this.prior;
      prior.width=active.width;prior.height=active.height;
      prior.getContext('2d').drawImage(active,0,0);
      this.comparison=other;
    }
    if(this.drawn!==primary||overwrite){
      engine.change(v.year,state.weather);
      engine.draw(f);this.drawn=primary;
    }
    }
    $('working').hidden=true;
    this.frame=f;
    layOver(state,f);
    this.lastGiven={...v};
    this.map.dataset.view=primary;
    this.plan.hidden=!state.flat;
    this.v3.hidden=state.flat;
    this.prior.hidden=!state.compare;
    if(state.compare)this.wipe();
    $('poster').hidden=true;
    $('loading').hidden=true;
    this.ready=true;
    this.map.dataset.engine=state.flat?'2d':'3d';
    this.map.dataset.year=String(v.year);
    this.surface.style.transform='';
    $('pins').style.visibility='';
    positionInfo(state,f);
    this.decorate();
    this.onDraw();
  }
  decorate(){
    if(!this.ready||this.s.basic||!this.current?.basis)return;
    if(this.s.scan){put('pins','');put('traces','');return}
    labels(this.s,this.current.basis,this.frame);
    traces(this.s,this.current.basis,this.frame);
  }
  // A projective preview of the ground follows a pointer even on a slow GPU.
  // It is replaced with a full fresh 3D render whenever a movement settles.
  preview(){
    const prev=this.frame;
    if(!prev||this.s.basic)return;
    const next=this.project();
    const p=(u,v)=>next.screen(...prev.map(u,v),prev.v.level);
    const [x,y]=p(0,0),[a,b]=p(1,0),[c,d]=p(0,1);
    this.surface.style.transform='matrix('+[a-x,b-y,c-x,d-y,x,y].join(',')+')';
    $('pins').style.visibility='hidden';
    positionInfo(this.s,next);
    this.map.dataset.moving='true';
  }
  zoom(factor,point){
    const prev=this.project();
    const v=this.s.v;
    v.span=clamp(v.span*factor,28,4600);
    if(point){
      const before=prev.map(...point),after=this.project().map(...point);
      v.x+=before[0]-after[0];v.y+=before[1]-after[1];
      limits(v);
    }
  }
}

export function pointers(atlas,stop,onCamera,measure){
  const map=atlas.map,s=atlas.s;
  const points=new Map();
  let timer,move=0,dragStart;
  function local(e){
    const r=map.getBoundingClientRect();
    return [e.clientX-r.left,e.clientY-r.top];
  }
  function finish(){
    clearTimeout(timer);
    map.classList.remove('dragging');
    map.dataset.moving='false';
    onCamera();
  }
  function begin(){
    stop();
    clearTimeout(timer);
  }
  function prep(){
    if(!points.size)return;
    const [p1,p2]=points.values();
    const pair=!!p2;
    const [x,y]=pair?[(p1.x+p2.x)/2,(p1.y+p2.y)/2]:[p1.x,p1.y];
    const f=atlas.project();
    dragStart={p1,x,y,pair,v:{...s.v},at:f.map(x,y),
      a:pair?Math.atan2(p2.y-p1.y,p2.x-p1.x):0,
      d:pair?Math.max(Math.hypot(p2.x-p1.x,p2.y-p1.y),1):1};
  }
  map.addEventListener('pointerdown',e=>{
    if(s.basic||!atlas.ready||e.button>2)return;
    e.preventDefault();begin();map.focus({preventScroll:true});
    const [x,y]=local(e);
    if(measure&&measure(e,x,y))return;
    map.setPointerCapture(e.pointerId);
    points.set(e.pointerId,{x,y,tilt:e.shiftKey||e.button>0||e.ctrlKey});
    map.classList.add('dragging');
    if(points.size===1)move=0;
    prep();
  });
  map.addEventListener('pointermove',e=>{
    if(!points.has(e.pointerId))return;
    const [mx,my]=local(e),last=points.get(e.pointerId);
    move+=Math.abs(mx-last.x)+Math.abs(my-last.y);
    points.set(e.pointerId,{...last,x:mx,y:my});
    const [p1,p2]=points.values(),base=dragStart;
    const v=s.v;
    if(base.pair&&p2){
      const d=Math.max(1,Math.hypot(p2.y-p1.y,p2.x-p1.x));
      const a=Math.atan2(p2.y-p1.y,p2.x-p1.x);
      v.heading=base.v.heading+(a-base.a)*180/Math.PI;
      v.span=base.v.span*base.d/d;
    }
    if(!base.pair&&base.p1.tilt){
      v.heading=base.v.heading+(mx-base.x)*.308;
      if(!s.flat&&!s.scan)v.pitch=base.v.pitch-(my-base.y)*.23;
      limits(v);
    }else{
      v.x=base.v.x;v.y=base.v.y;limits(v);
      const x=p2?(p1.x+p2.x)/2:p1.x,y=p2?(p1.y+p2.y)/2:p1.y;
      const after=atlas.project().map(x,y);
      v.x+=base.at[0]-after[0];v.y+=base.at[1]-after[1];
      limits(v);
    }
    atlas.preview();
  });
  function end(e){
    if(!points.delete(e.pointerId))return;
    if(points.size){prep();return}
    if(move<6&&e.button===0&&!e.shiftKey)selectNear(...local(e));
    finish();
  }
  function selectNear(x,y){
    const f=atlas.frame,g=atlas.ground;
    if(!f||s.compare||s.scan||!atlas.current?.basis)return;
    const [e,n]=f.ground(x,y,g);
    let closest=null,distance=Infinity;
    for(const a of atlas.current.basis.sites){
      const [w,d,h]=atlas.data.inventory.dimensions[a.model];
      const [u,t]=f.screen(...a.xy,g(...a.xy)+h*.4);
      const r=Math.max(w,d)*.54;
      const sep=Math.hypot(u-x,(t-y)/Math.max(.5,f.sin));
      if(sep<Math.max(11,r*f.px)&&sep<distance&&Math.hypot(e-a.xy[0],n-a.xy[1])<r*2.1+30){
        closest=a;distance=sep;
      }
    }
    if(closest)onCamera(closest);
  }
  for(const k of ['pointerup','pointercancel','lostpointercapture'])map.addEventListener(k,end);
  map.addEventListener('contextmenu',e=>e.preventDefault());
  map.addEventListener('dblclick',e=>{
    if(s.basic||e.button!==0||!atlas.ready||map.classList.contains('measuring'))return;
    begin();atlas.zoom(.63,local(e));finish();
  });
  map.addEventListener('wheel',e=>{
    if(s.basic||!atlas.ready)return;
    if(e.ctrlKey&&!e.metaKey&&e.deltaMode===1)return;
    e.preventDefault();begin();
    const m=e.deltaMode===1?18:e.deltaMode===2?atlas.map.clientHeight:1;
    const amount=clamp(e.deltaY*m*(e.ctrlKey?.009:.0021),-.42,.42);
    atlas.zoom(Math.exp(amount),local(e));atlas.preview();
    timer=setTimeout(finish,145);
  },{passive:false});
}
