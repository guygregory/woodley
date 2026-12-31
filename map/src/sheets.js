import {sceneById,sceneFor,comparison,bindComparison,shareScene} from './closeups.js';
import {surveyMenu,registration} from './surveys.js';
import * as R from './exhibits.js';
import * as P from './panels.js';
import {esc,icon,control,$,put,label,bt} from './html.js';
import {read,encode,bookmarks,writeBookmarks} from './state.js';
import {host,picture,trail} from './collection.js';

export class Sheets{
  constructor(state,atlas,actions){
    this.state=state;
    this.atlas=atlas;
    this.actions=actions;
    this.el=$('sheet');
    this.stack=[];
    this.keep=false;
    this.el.addEventListener('cancel',e=>{e.preventDefault();this.back()});
    let down=false;
    const outside=e=>{
      const r=this.el.getBoundingClientRect();
      return e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom;
    };
    this.el.addEventListener('pointerdown',e=>{down=outside(e)});
    this.el.addEventListener('click',e=>{if(e.target===this.el&&down&&outside(e))this.dismiss()});
  }
  get live(){return this.stack.at(-1)}
  get activeScene(){return sceneById.get(this.stack.find(p=>p.name==='scenes')?.value)}
  get inActivity(){return this.stack.some(p=>['pictures','zoom-panel'].includes(p.name))}
  dismiss(reset=true){
    this.pins?.disconnect();
    this.stack.length=0;
    this.el.close();
    $('sheetBody').replaceChildren();
    if(reset)this.actions.write();
  }
  back(){
    if(this.stack.length<=1){this.dismiss();return}
    this.stack.pop();
    this.show(true);
  }
  open(name,value='',replace=false){
    this.actions.stop();
    if(this.live){
      this.live.scroll=$('sheetBody').scrollTop;
      const el=document.activeElement;
      this.live.returnFocus=el?.dataset.do?[el.dataset.do,el.dataset.val]:null;
    }
    const keepPins=replace&&name==='scenes'&&this.live?.name==='scenes'&&this.live.pins;
    if(replace&&this.live)this.stack.pop();
    if(name==='scenes'&&!sceneById.has(value))value=sceneFor(this.state);
    this.stack.push(keepPins?{name,value,pins:true}:{name,value});
    if(this.stack.length>12)this.stack.shift();
    this.show();
  }
  show(restore=false){
    const p=this.live,s=this.state,act=this.actions;
    if(!p)return;
    const {name,value:v}=p;
    let page;
    switch(name){
      case 'surveys':case 'all-surveys':page=surveyMenu(s,name==='all-surveys');break;
      case 'registration':page=registration(s);break;
      case 'pictures':page=R.pictures(s);break;
      case 'teacher':page=R.teacher(s);break;
      case 'zoom-panel':case 'asset':page=R.detail(s,v,name==='asset');break;
      case 'clues':case 'all-pairs':page=R.listPairs(s,name==='all-pairs');break;
      case 'gallery':page=R.projector(s,v);break;
      case 'fact':page=R.factPage(s,v);break;
      case 'class':page=R.classroom(s);break;
      case 'trail-detail':case 'finish':page=R.trailPage(s,v,name==='finish');break;
      case 'archive':page=R.archivePage(s,v,p.query);break;
      case 'all-plans':page=R.archivePage(s,'all',p.query||{id:'',word:'',kind:'proposals'});break;
      case 'places':page=P.directory(s,this.keep);break;
      case 'saved':page=P.viewList(s);break;
      case 'scenes':page=comparison(v);break;
      case 'share':page=this.activeScene?shareScene(this.activeScene,encode(s)):P.sharePage(s,this.inActivity);break;
      case 'years':page=P.yearList(s,v);break;
      case 'angle':page=P.angles(s);break;
      case 'layers':page=P.mapOptions(s);break;
      case 'basis':page=P.support(s,this.atlas.current?.basis,v);break;
      case 'proposals':page=P.planPage(s);break;
      case 'credits':page=P.credits();break;
      case 'help':page=P.guide();break;
      case 'exit-view':page={title:'Remove saved view?',over:'On this device',body:'<p>'+esc(bookmarks()[v]?.title)+'</p><div class="actions">'+bt('back','Keep view')+bt('delete-view','Remove','trash',v,'primary')+'</div>'};break;
      default:throw Error('Unknown sheet '+name);
    }
    this.el.className=page.style||'';
    const showShare=['pictures','zoom-panel','trail-detail','scenes'].includes(name);
    put('sheetTop',(this.stack.length>1?control('back','Back','back'):'')+
      '<div class="sheet-heading">'+(page.over?label(page.over):'')+'<h2 id="sheetTitle" tabindex="-1">'+esc(page.title)+'</h2></div>'+
      (showShare?control('share','Share this view','share'):'')+control('dismiss','Close and return to map','close'));
    put('sheetBody',page.body);
    if(!this.el.open)this.el.showModal();
    if(name==='zoom-panel'||name==='asset')R.bindEnlarge();
    this.pins?.disconnect();
    this.pins=name==='scenes'?bindComparison(p,id=>this.open('scenes',id,true)):null;
    if(name==='archive'||name==='all-plans')R.bindSearch(query=>{p.query=query});
    if(name==='places')$('keep').onchange=e=>{this.keep=!!e.target.checked};
    if(name==='years'){
      $('pick-year').onsubmit=e=>{e.preventDefault();act.setYear(Number($('year-num').value),v)};
    }
    if(name==='saved'){
      $('name-view').onsubmit=e=>{
        e.preventDefault();
        const title=$('view-title').value.trim();
        if(!title){$('saving').textContent='Type a short name for this view.';return}
        if(writeBookmarks([{title,hash:encode(s)},...bookmarks()])){
          this.show();$('saving').textContent='Saved on this device.';
        }else $('saving').textContent='This device has blocked storage. Use Share to copy your view instead.';
      };
    }
    if(name==='share'){
      if($('share-pair'))$('share-pair').onchange=e=>{$('share-url').value=host+encode(s,e.target.checked);$('copy-status').textContent=''};
      $('share-url').onfocus=e=>e.target.select();
    }
    if(name==='angle'){
      for(const [id,target] of [['heading','h-degrees'],['pitch','p-degrees']]){
        if(!$(id))continue;
        $(id).oninput=e=>{
          const a=Number(e.target.value);
          $(target).textContent=a+'°';
          s.v[id]=a;this.atlas.preview();
        };
        $(id).onchange=()=>{act.draw()};
      }
    }
    if(name==='layers')for(const b of this.el.querySelectorAll('input[type=checkbox]')){
      b.onchange=()=>{s[b.dataset.do.substring(7)]=b.checked;act.refresh()};
    }
    $('sheetTitle').focus({preventScroll:true});
    if(restore&&p.returnFocus){
      const [key,value]=p.returnFocus;
      [...this.el.querySelectorAll('button')].find(b=>b.dataset.do===key&&b.dataset.val===value)?.focus({preventScroll:true});
    }
    $('sheetBody').scrollTop=restore?(p.scroll||0):0;
    act.write();
  }
}
