import {icon} from './icons.js';
export {icon};
export const $=id=>document.getElementById(id);
export const query=selector=>document.querySelector(selector);
const escaped={'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'};
export const esc=value=>String(value??'').replace(/[&<>"']/g,c=>escaped[c]);
export const act=(name,tag='')=>'data-do="'+esc(name)+'"'+(tag!==''?' data-val="'+esc(tag)+'"':'');
export const bt=(name,label,symbol='',tag='',style='quiet',more='')=>
  '<button class="'+style+'" '+act(name,tag)+' '+more+'>'+icon(symbol,18)+esc(label)+'</button>';
export const control=(name,label,symbol,tag='',style='square',more='')=>
  '<button class="'+style+'" '+act(name,tag)+' aria-label="'+esc(label)+'" title="'+esc(label)+'" '+more+'>'+icon(symbol)+'</button>';
export const option=(key,label,selected=false)=>'<option value="'+esc(key)+'"'+(selected?' selected':'')+'>'+esc(label)+'</option>';
export const outbound=(url,label,style='arrow-text',symbol='link')=>
  '<a class="'+style+'" href="'+esc(url)+'" target="_blank" rel="noopener noreferrer">'+esc(label)+icon(symbol,15)+'</a>';
export const row=(...children)=>'<div class="row">'+children.join('')+'</div>';
export const label=(name,tip='')=>'<span class="eyebrow" title="'+esc(tip)+'">'+esc(name)+'</span>';
export const toggle=(name,title,desc,current)=>
  '<label class="switch"><span><b>'+esc(title)+'</b><small>'+esc(desc)+'</small></span><input type="checkbox" '+act(name)+(current?' checked':'')+'><i></i></label>';
export function title(el,desc){
  el.title=desc;el.setAttribute('aria-label',desc);
}
export function put(id,markup){$(id).innerHTML=markup}
export function hooks(){
  for(const el of document.querySelectorAll('i[data-icon]')){
    const node=document.createElement('span');
    node.innerHTML=icon(el.dataset.icon);
    const s=node.firstElementChild;
    if(el.className)s.classList.add(el.className);
    el.replaceWith(s);
  }
}
let timeout;
export function toast(msg,delay=3600){
  $('toast').hidden=false;$('toast').textContent=msg;
  clearTimeout(timeout);
  timeout=setTimeout(()=>{$('toast').hidden=true},delay);
}
export const say=text=>{$('speak').textContent=text};
export function buttonFocus(source,cont){
  if(!source||!cont.contains(source))return null;
  const key=source.dataset.do,val=source.dataset.val;
  return ()=>[...cont.querySelectorAll('[data-do]')].find(el=>el.dataset.do===key&&el.dataset.val===val)?.focus({preventScroll:true});
}
export function stepFocus(d,nav){
  const list=[...nav.querySelectorAll('button:not(:disabled),a[href],input:not(:disabled),select')];
  if(!list.length)return;
  const i=list.indexOf(document.activeElement);
  list[(i+d+list.length)%list.length].focus();
}
