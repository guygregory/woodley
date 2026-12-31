import {validScan,fitSheet} from './surveys.js';
import {asset} from './collection.js';
import {limits} from './projection.js';
import {clamp} from './geo.js';
import {place,trail,picture,event,story,asView,cameras,pairCameras,stops,minYear,maxYear,autoWeather,timePair} from './collection.js';

const numeric=(value,def,lo,hi)=>{
  const n=Number(value);
  return value==null||value===''||!Number.isFinite(n)?def:clamp(n,lo,hi);
};
const round=(n,d=2)=>String(+n.toFixed(d));
export const validYear=(year,def=1967)=>Math.round(numeric(year,def,minYear,maxYear));

export function read(url=''){
  const args=new URLSearchParams(url.replace(/^#/,''));
  const scan=validScan(args.get('sheet'))?args.get('sheet'):'';
  const hunt=!!scan&&args.get('clue')==='on';
  const lesson=trail.get(args.get('trail'));
  const step=lesson?Math.round(numeric(args.get('step'),1,1,lesson.cards.length))-1:0;
  // Keep old links and saved cameras usable after combining the inn with
  // the crossing and moving the previous junction pin to Reading Road.
  const name=args.get('place');
  const formerInn=name==='george';
  const set=picture.get(lesson?.cards[step]||args.get('pair')||(formerInn?'tables':''));
  const id=set?.place||place.get(name==='triangle'?'showcase':name)?.id||asset.get(scan)?.places[0]||'school';
  const v=asView(scan?fitSheet(scan,hunt):formerInn&&!lesson?pairCameras.tables:
    set&&!(place.has(name)||name==='triangle')?pairCameras[set.id]:cameras[id]);
  v.year=validYear(args.get('year'),v.year);
  const nums=(args.get('view')||'').split(',').map(Number);
  if(nums.length===5&&nums.every(n=>Number.isFinite(n)&&Math.abs(n)<1000000)){
    v.x=nums[0]-476000;v.y=nums[1]-172000;v.span=nums[2];v.heading=nums[3];v.pitch=nums[4];
  }
  if(scan)v.pitch=90;
  limits(v);
  const s={
    id,v,
    pair:set?.id||story(id,v.year).pair,
    trail:lesson?.id||'',step,
    weather:autoWeather(id,v.year),
    flat:args.get('mode')==='2d',
    labels:args.get('labels')!=='off',
    traces:args.get('evidence')==='on',
    proposals:args.get('plans')==='on',
    hidden:args.get('card')==='off',
    scan,hunt,found:false,fade:Math.round(numeric(args.get('fade'),hunt?100:60,0,100)),
    compare:!scan&&args.has('compare'),other:validYear(args.get('compare'),timePair(id,v.year,set?.id)),
    portion:Math.round(numeric(args.get('split'),50,0,100)),
    event:event.get(args.get('event'))?.id,
    basic:false
  };
  if(s.event==='accident')s.event=undefined;
  if(v.year===1959)s.weather=args.get('water')==='dry'?'dry':'normal';
  if(v.year===2007&&args.has('water'))s.weather=args.get('water')==='flood'?'flood':'normal';
  return s;
}
export function encode(state,showLesson=false){
  const {v,id,pair,trail,step,weather,flat,labels,traces,proposals,hidden,compare,other,portion}=state;
  const camera=[v.x+476000,v.y+172000,v.span,v.heading,v.pitch].map(n=>round(n)).join(',');
  const args=new URLSearchParams({place:id,year:v.year,view:camera,pair});
  if(lessonOrEmpty(trail)){args.set('trail',trail);args.set('step',step+1)}
  if(weather!==autoWeather(id,v.year))args.set('water',weather);
  if(flat)args.set('mode','2d');
  if(!labels)args.set('labels','off');
  if(traces)args.set('evidence','on');
  if(proposals)args.set('plans','on');
  if(hidden)args.set('card','off');
  if(compare){args.set('compare',other);args.set('split',portion)}
  if(state.scan){args.set('sheet',state.scan);args.set('fade',state.fade)}
  if(state.scan&&state.hunt)args.set('clue','on'); // Never encode the answer.
  if(showLesson)args.set('pictures','on');
  if(state.event)args.set('event',state.event);
  return '#'+args.toString().replaceAll('%2C',',');
}
function lessonOrEmpty(id){return trail.has(id)}
export const prevNext=(year,dir)=>dir>0?(stops.find(y=>y>year)??maxYear):([ ...stops ].reverse().find(y=>y<year)??minYear);
export function position(year){
  const k=Math.max(1,stops.findIndex(i=>i>=year));
  const f=clamp((year-stops[k-1])/(stops[k]-stops[k-1]));
  return (k-1+f)/(stops.length-1);
}
export function fromPosition(f){
  const i=clamp(f)*(stops.length-1),j=Math.min(stops.length-2,Math.floor(i));
  return Math.round(stops[j]+(i-j)*(stops[j+1]-stops[j]));
}
const KEY='woodley.views.v1';
export function bookmarks(){
  try{
    const list=JSON.parse(localStorage.getItem(KEY)||'[]');
    if(!Array.isArray(list))return [];
    return list.filter(v=>typeof v.title==='string'&&typeof v.hash==='string').map(v=>({title:v.title.slice(0,68),hash:v.hash.slice(0,700)}));
  }catch{return []}
}
export function writeBookmarks(list){
  try{localStorage.setItem(KEY,JSON.stringify(list));return true}catch{return false}
}
