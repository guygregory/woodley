import {greenPoint,greenDivisions} from './green.js';
import {soften} from './shore.js';
import {paintApproach} from './wharfedale.js';
import {paintPark} from './loddonpark.js';
import {junctionBox} from './garage.js';
// Vector-paint each portion of ground at its current display resolution.
// The same painter drives the overhead option for non-WebGL browsers.
import {bays,cinemaParcel,drive} from './forecourt.js';
import {surface as precinctGround} from './highstreet.js';
import {ranges} from './footprints.js';
import {frontage,pathsFor} from './plots.js';
import {section,markings} from './junctions.js';
import {paintParking} from './parking.js';
import {stride,hash,rng,clamp,bbox,RAD} from './geo.js';
const inks={
  pasture:'#a7b76f',
  patio:'#c8b9a4',lake:'#4b9096',wet:'#6a9390',grass:'#94b571',wood:'#819d5c',park:'#90b273',turf:'#84a85a',school:'#94ad68',
  gravel:'#c8ae80',earth:'#92795c',rough:'#b0aa76',sand:'#c3ad88',pitch:'#8ba657',sport:'#789982',
  homes:'#9caf75',retail:'#bbb29e',parking:'#98968d',asphalt:'#928f84',garageApron:'#aaa59b',yard:'#b4ac9c',pave:'#d1c3a9',court:'#b7a996',play:'#aaa792',
  hay:'#cdb66d',reed:'#8e9f5b',garden:'#80a44b',flood:'#659e9a'
};
const fields=['#c3b677','#b7bf75','#b4bc6e','#c6b46c','#a4b56b','#ced08a','#c7b575','#b4ba71','#a8b770','#bab36e'];
const paths={lane:'#85817a',street:'#918e83',path:'#c7b998',rail:'#7c7164',walk:'#c2b499',service:'#aeaa98',
  track:'#c1aa81',main:'#827f79',plaza:'#d8c6a7',river:'#438796',stream:'#518f95'};
const priorities=['pasture','wood','park','school','pitch','turf','grass','retail','homes','hay','reed','rough','gravel','sand','earth','parking','yard','asphalt','garageApron','pave','court','sport','play','garden','patio','lake','wet','flood'];
function path(c,p,close=false){
  c.moveTo(p[0],p[1]);
  for(let i=2;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);
  if(close)c.closePath();
}
function outline(c,p,width,color,dash){
  c.beginPath();path(c,p);c.lineWidth=width;c.strokeStyle=color;
  if(dash)c.setLineDash(dash);
  c.stroke();
  if(dash)c.setLineDash([]);
}
function rect(c,x,y,w,d,col){
  c.fillStyle=col;c.fillRect(x-w*.5,y-d*.5,w,d);
}
function disk(c,x,y,r,col){
  c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fillStyle=col;c.fill();
}
function local(c,x,y,a=0){
  c.save();c.translate(x,y);if(a)c.rotate(a);
}
function patch(c,p,k,holes=[]){
  c.beginPath();path(c,p,true);
  for(const h of holes)path(c,h,true);
  c.fillStyle=inks[k]||k;c.fill('evenodd');
}
function area(c,a,detail,year,plan){
  const {k,p,holes}=a;
  if(k==='lake'||k==='wet'){
    outline(c,p,4.5,'#82904f');outline(c,p,2.65,'#afa97c');outline(c,p,1.55,'#6c9485');
  }
  patch(c,p,k,holes);
  if(k==='flood'&&plan){
    c.save();c.clip('evenodd');const [l,b,r,t]=bbox(p);
    for(let j=b-10;j<t+10;j+=5.5)outline(c,[l-6,j,r+9,j+38],.65,'#afd4c8');
    c.restore();
  }
  if(!detail)return;
  if(k==='garageApron'){
    // The overhead photograph shows a jointed hardstanding. Keep the
    // joints in the same orientation as the doors on the skewed rows.
    c.save();c.clip('evenodd');
    const joint=(x,y,u,v,w)=>outline(c,[...greenPoint(x,y),...greenPoint(u,v)],w,'#534f4d80');
    for(let i=0;i<7;i++){
      const v=49.26+i*2.6;
      joint(.8,v,7.6,v,.055);
      joint(i%2?.82:6.07,v,i%2?2.46:7.6,v,.093);
    }
    joint(4.13,49.26,4.13,64.86,.052);
    c.restore();
  }
  if(['school','pitch','turf','park','parking','play','yard','sport','garden','gravel','hay','pave','lake','retail'].includes(k)){
    c.save();c.clip('evenodd');
    const [l,b,r,t]=bbox(p),cx=(l+r)*.5,cy=(b+t)*.5,w=r-l,d=t-b;
    if(k==='parking'&&cinemaParcel(p)){
      // T38 markings go on top of the separately drawn service aisles.
    }else if(k==='parking'){
      paintParking(c,a,plan);
    }else if(k==='pave'||k==='play'||k==='yard'){
      const step=k==='pave'?2.1:4.3;
      for(let j=b;j<t;j+=step)rect(c,cx,j,w,.044,'#89796159');
      for(let j=l;j<r;j+=step)rect(c,j,cy,.044,d,'#886b582f');
    }else if(k==='sport'){
      outline(c,p,.27,'#faf1d6');outline(c,[p[0],p[1],p[4],p[5]],.12,'#f3ecd5');
    }else if(k==='gravel'||k==='garden'||k==='lake'){
      const gen=rng(Math.round(l+b));
      for(let j=0;j<Math.min(680,w*d*.065);j++){
        const x=l+gen()*w,y=b+gen()*d;
        if(k==='lake')rect(c,x,y,.42+gen()*3,.13,'#b6d9c334');
        else disk(c,x,y,gen()*(k==='garden'?.24:1.2),k==='garden'?'#d8ce733f':'#76563639');
      }
    }else if(k==='turf'||k==='school'){
      // A little uneven colour on open grass, no painted or mown strips.
      const gen=rng(Math.round(l+t+4323));
      for(let j=0;j<Math.min(1250,w*d*.034);j++){
        disk(c,l+gen()*w,b+gen()*d,1.62+gen()*3.7,gen()>.5?'#e5d06b0d':'#718e4e0c');
      }
    }else if(k!=='retail'){
      const step=k==='hay'?3.8:15.5;
      for(let j=Math.round(l/step)*step;j<=r+step;j+=step)rect(c,j,cy,step*.5,d,'#efffa214');
    }
    c.restore();
  }
}
function plots(c,{e,n},year,detail){
  const green=year<1932?'#b0b975':year<1959?'#a3b875':'#88aa66';
  c.fillStyle=green;c.fillRect(e-5,n-stride-5,stride+10,stride+10);
  // Deterministic neighbouring corners keep the illustrative old fields joined
  // even where four texture tiles meet.
  function point(i,j){return[i*134+j*24+hash(i*733+j*455)*37,j*121-i*13+hash(i*297-j*578)*29]}
  const ie=Math.floor((e*121-24*n)/16526),jn=Math.floor((n*134+13*e)/16526);
  c.save();c.globalAlpha=year<1932?1:year<1959?.55:year<1965?.31:year<1974?.22:.08;
  for(let i=ie-2;i<ie+4;i++)for(let j=jn-4;j<jn+3;j++){
    const p=[...point(i,j),...point(i+1,j),...point(i+1,j+1),...point(i,j+1)];
    const rnd=hash(i*127+j*63);
    patch(c,p,fields[Math.floor(rnd*fields.length)]);
    if(year<1965){
      c.strokeStyle='#79844c';c.lineWidth=year<1932?2.2:.95;c.stroke();
      c.strokeStyle='#647442';c.lineWidth=year<1932?.9:.42;c.stroke();
      if(detail){
        c.save();c.clip();c.translate(p[0],p[1]);c.rotate(rnd<.5?-.14:1.31);
        for(let k=-50;k<80;k++)rect(c,20,k*2.3,445,.44,'#604f3016');
        c.restore();
      }
    }
  }
  c.restore();
}
function lawn(c,v,detail,year){
  if(v.ty==='block'||v.ty==='shed')return;
  local(c,v.x,v.y,v.a);
  const drive=Math.min(v.drive,15),t=v.d*.5,depth=drive+t*2+7;
  const w=v.w+Math.min(2.14,v.w*.23);
  rect(c,0,(7-drive)*.5,w,depth,['#9ba85e','#99ac64','#91ab5f','#a6b46b','#9fba70'][v.seed%5<0?0:v.seed%5]);
  const pre=year<1956;
  rect(c,0,t+.76,pre?w*.74:w-.24,1.82,pre?'#b19d74':'#bfac8c');
  const each=pathsFor(v,year);
  for(const pos of frontage(v)){
    const x=pos*v.w;
    rect(c,x,-t-drive/2,each,drive+.29,pre?'#b7a482':'#c0b7a3');
    if(!detail||drive<2)continue;
    for(const s of [-1,1])rect(c,x+s*each*.51,-t-drive/2,.115,drive+.21,pre?'#a4926d':'#938e7f');
    if(pre)continue;
    if(year<1980&&each>2.2){
      rect(c,x,-t-drive/2-.746,.661,drive-1.36,'#96a775');
    }else{
      for(let j=.9;j<drive;j+=1.13)rect(c,x,-t-j,each,.042,'#938e7f');
    }
    rect(c,x,-t-.645,Math.max(1.56,each),1.29,'#bbb09b');
  }
  if(detail){
    rect(c,v.w*.49,t+3.42,.136,6.51,'#78734c');
    rect(c,0,t+6.78,w-.26,.31,'#687848');
  }
  c.restore();
}
function road(c,line,year,pass,detail){
  const {k,p,width:w,flag}=line;
  if(k==='mini'){
    if(pass===2){
      disk(c,p[0],p[1],3.87,'#eae4cf');disk(c,p[0],p[1],2.03,'#8c8983');
    }
    return;
  }
  if(k==='greenPath'||k==='doorPath'||k==='brickPath'){
    if(pass!==0)return;
    const main=k==='greenPath',brick=k==='brickPath';
    outline(c,p,w+.105,'#827966');
    outline(c,p,w,main?'#888179':brick?'#b3977d':'#c4bbab');
    if(detail){
      for(let j=2;j<p.length;j+=2){
        const x=p[j-2],y=p[j-1],dx=p[j]-x,dy=p[j+1]-y,len=Math.hypot(dx,dy);
        local(c,x,y,Math.atan2(dy,dx));
        const pitch=main?2.42:brick?.21:.79;
        for(let k=pitch;k<len;k+=pitch)rect(c,k,0,brick?.021:.036,w,'#584c3e66');
        if(brick)for(let k=-3;k<=3;k++)rect(c,len/2,k*.116,len,.016,'#7357417f');
        c.restore();
      }
    }
    return;
  }
  const isRoad=['street','lane','main'].includes(k);
  let fill=paths[k];
  if(year>=1974&&isRoad&&section(line.i,year)?.carriageway)fill='#75726d';
  if(line.i===104111567&&year>=2021)fill='#998f80';
  if(isRoad){
    if(year<1900)fill='#baa585';
    else if(year<1936)fill='#9d9280';
  }
  if(!pass){
    if(k==='river'||k==='stream'){
      outline(c,p,w+4.54,'#859052');outline(c,p,w+2.69,'#71823f');outline(c,p,w+1.27,'#776f52');
      outline(c,p,w+.23,'#557866');outline(c,p,w-.28,fill);
    }else if(k==='path'||k==='walk'||k==='track'||k==='service'){
      outline(c,p,w+.48,'#958c7080');outline(c,p,w,fill);
      if(k==='track')outline(c,p,.71,'#a7a369');
    }else if(isRoad){
      if(w>=9){
        outline(c,p,w+4.95,'#7b8551');
        outline(c,p,w+1.3,'#b9af98');
      }else{
        outline(c,p,w+(year<1932?1:3.41),'#9c9975');
        outline(c,p,w+(year<1932?.78:3.1),year<1932?'#ad9f75':'#bcb6a6');
        outline(c,p,w+.54,'#aaa38c');
        outline(c,p,w+.31,'#ded4c0');
      }
    }else if(k==='rail')outline(c,p,w+2.1,'#7a705f');
    return;
  }
  if(k==='path'||k==='walk'||k==='river'||k==='stream'||k==='track'||k==='service')return;
  if(pass===1){
    outline(c,p,w,fill);
    if(k==='plaza')outline(c,p,w*.76,'#b7a890');
    return;
  }
  if(isRoad&&year>=1956){
    c.lineCap='butt';
    const spec=section(line.i,year);
    if(spec)markings(c,spec,line,detail,{outline,rect,local});
    else if(k!=='street'&&flag!==2)outline(c,p,w>9?.21:.136,'#efecd7',k==='main'?[3,6]:[2,5.4]);
    if(detail&&w>=9&&!spec?.carriageway)outline(c,p,w-.6,'#e6dfc72a');
    c.lineCap='round';
  }else if(k==='rail'&&detail){
    c.lineCap='butt';outline(c,p,2.34,'#57493f',[.24,.64]);
    outline(c,p,1.61,'#bbb5a6');outline(c,p,1.29,'#63584b');c.lineCap='round';
  }
}
function stamp(c,x,y,rx,ry,opacity){
  c.save();c.translate(x,y);c.scale(rx,ry);c.globalAlpha=opacity;
  const grad=c.createRadialGradient(0,0,.05,0,0,1);
  grad.addColorStop(0,'#252917');grad.addColorStop(.41,'#35412596');grad.addColorStop(1,'#33412200');
  c.fillStyle=grad;c.fillRect(-1,-1,2,2);c.restore();
}
function footprint(c,v,plan){
  const {x,y,w,d,a,ty,foot}=v;
  if(foot){
    outline(c,foot,3.6,'#26261633');patch(c,foot,plan?'#b07f57':'#75614d');
    return;
  }
  local(c,x,y,a);
  rect(c,0,0,w+1.8,d+1.9,'#45301d24');rect(c,0,0,w+1.02,d+1.06,'#42372527');
  if(plan){
    rect(c,0,0,w,d,'#6f513e');
    rect(c,0,.05,w-.43,d-.43,ty==='shed'?'#847469':['#a05d43','#a37455','#815546','#a75f45','#866652'][v.variant%5]);
    rect(c,0,d*.25,w-.39,d*.45,'#35282243');rect(c,0,0,w,.23,'#e3b38c');
  }
  c.restore();
}
// The two access roads meet the car park without cutting through the garden.
// D01 and D04 are different drawings. Striping and planting are approximate.
function pubCorner(c,year){
  local(c,575,458,80*RAD);
  patch(c,[-15,11,12,11,12,26.7,-15,26.7],'garden');
  patch(c,[-18,-18.5,28.7,-18.5,37.4,-10.3,37.4,26.7,13.1,26.7,13.1,11.44,-15.2,11.44,-15.2,-8.5,-18,-8.5],
    year>=2003?'#87847d':'#aaa18e');
  rect(c,.94,-5.73,31.43,4.23,'#b4aa99');
  rect(c,11.49,1.84,23.95,16.64,'#b4aa99');
  if(year>=2019)rect(c,-9.47,23.52,6.11,3.91,'#656157');
  if(year>=2003){
    for(let i=-14.52;i<16.1;i+=.82)rect(c,i,-6.13,.025,3.33,'#928d81');
    for(let j=-7.82;j< -4.39;j+=.58)rect(c,.8,j,31.4,.026,'#918679');
    const paint='#d4d2bf';
    for(const [x0,steps] of [[-13.21,4],[.29,6]]){
      for(let j=0;j<=steps;j++)rect(c,x0+2.59*j,-10.32,.095,4.87,paint);
    }
    for(let j=0;j<=6;j++){
      rect(c,25.3,1.16+j*2.55,4.75,.097,paint);
      rect(c,32.8-j*2.54,-11.12,.105,5.04,paint);
    }
    if(year>=2023){
      for(let j=0;j<6;j++){
        local(c,1.17,-12.46+j*.78,Math.PI*.235);
        rect(c,0,0,1.21,.121,'#d8c780');
        c.restore();
      }
      rect(c,1.95,-10.32,.103,4.83,paint);
    }
    for(let i=0;i<=5;i++)rect(c,32.79,-.55+i*2.55,4.85,.098,paint);
  }
  if(year>=2023)rect(c,19.81,-3,5.33,8.21,'#af9777');
  c.restore();
}
function school(c,year){
  if(year<1939)return;
  if(year>=2019){
    const plot=(x,y,w,d)=>{
      local(c,x,y,1.1*RAD);
      rect(c,0,0,w,d,'#8ba955');
      c.lineWidth=.23;c.strokeStyle='#77674a';
      c.strokeRect(-w/2,-d/2,w,d);
      c.restore();
    };
    plot(795.9,742.4,17.45,13.25);
    if(year>=2025){
      plot(769,735.1,20.5,14.05);
      // The coloured rings and snake are on the hard play surface in
      // S44. Do not put lines or goals on the grass.
      local(c,738.52,767.83,1.1*RAD);
      const colours=['#ce8875','#82a0a2','#eada93','#d2d3ae'];
      c.lineWidth=.133;
      for(let j=0;j<5;j++){
        c.strokeStyle=colours[j%4];
        c.beginPath();c.arc(0,0,.851+j*.759,0,Math.PI*2);c.stroke();
      }
      for(let j=0;j<29;j++){
        c.strokeStyle=colours[j%4];
        c.beginPath();c.arc(3.13,-9.78,3.89,j*.217,j*.217+.144);c.stroke();
      }
      for(let j=0;j<18;j++)disk(c,6.08+j*.71,-19.54+.41*Math.cos(j*.807),.311,colours[j%4]);
      c.restore();
      local(c,827.18,776.84,1.1*RAD);
      c.strokeStyle='#f1dc99';c.lineWidth=.142;
      c.strokeRect(-9.11,-14.48,18.22,28.96);
      for(const j of [-1,1]){
        c.beginPath();c.arc(0,j*14.5,5.09,j>0?Math.PI:0,j>0?Math.PI*2:Math.PI);c.stroke();
      }
      c.beginPath();c.arc(0,0,1.41,0,Math.PI*2);c.stroke();
      c.restore();
      local(c,752.5,735.94,1.1*RAD);
      rect(c,0,0,12.22,12.37,'#91ac48');
      c.restore();
    }
  }
  // Only the courts to the east have dated map evidence of this use.
  if(year>=1959&&year<1974){
    local(c,885.3,798.5,1.1*RAD);
    rect(c,0,0,33.9,33.9,'#748b71');
    c.lineWidth=.14;c.strokeStyle='#eee5c9';
    for(const j of [-1,1]){
      c.strokeRect(j*7.62-5.48,-11.885,10.97,23.77);
      c.strokeRect(j*7.62-4.11,-11.885,8.23,23.77);
      c.strokeRect(j*7.62-4.11,-6.4,8.23,12.8);
    }
    c.restore();
  }
}
function building(c,site,dimensions,plan){
  const [x,y]=site.xy,[w,d]=dimensions[site.model];
  local(c,x,y,site.yaw*RAD);
  const v=site.model;
  if(v==='MemorialCourts'){
    for(const [u,t,width,depth,a] of [[0,0,18.54,35.04,0],[26.33,6.61,16.69,34.38,Math.PI/2]]){
      local(c,u,t,a);
      rect(c,0,0,width,depth,'#82a05d');
      c.strokeStyle='#efefdf';c.lineWidth=.132;
      c.strokeRect(-5.485,-11.885,10.97,23.77);c.strokeRect(-4.115,-11.885,8.23,23.77);
      c.strokeRect(-4.115,-6.4,8.23,12.8);rect(c,0,0,.093,12.81,'#f0edd9');
      rect(c,0,0,12.47,.145,'#f6f1dc');
      c.restore();
    }
  }else if(v==='ParkPlay'){
    rect(c,-6.21,-.29,14.18,3.89,'#677f4a');
    for(const [x0,y0,r,col] of [[-12.17,-5.76,2.72,'#cead58'],[-9.411,0,5.81,'#677f4a'],[-9.4,0,2.07,'#d38c47'],
      [-1.31,5.15,4.38,'#5e7542'],[-.68,5.03,2.37,'#b67947'],[.48,1.38,4.08,'#626e49'],[-7.33,-5.36,1.31,'#417d9b']])disk(c,x0,y0,r,col);
    outline(c,[-13.11,-2.46,-9.36,-4.57,-7.33,-5.36],1.533,'#477f9c');
    if(plan){disk(c,-12.17,-5.76,1,'#a3b757');rect(c,-1.31,5.15,6.58,.41,'#353f44');rect(c,-9.41,0,3.44,1.99,'#b0be68');}
  }else if(v==='SpiralSlide'){
    if(plan){disk(c,.95,-1.99,1.43,'#99c053');rect(c,0,0,1.67,1.67,'#646b4a');}
  }else if(v==='WarMemorial'){
    disk(c,0,0,2.589,'#79796e');
    if(plan){disk(c,0,0,2.396,'#beb7a7');rect(c,0,0,1.905,1.905,'#f3eada');}
  }else if(v==='SkatePark'){
    rect(c,0,0,33.4,6.03,'#c7bcad');
    if(plan)for(const [u,t,a,b] of [[-15.44,0,2.21,5.75],[15.56,0,2.31,5.75],[3.83,.37,6.92,2.62],[-4.63,1.66,7.65,.49]])rect(c,u,t,a,b,'#a69380');
  }else if(v==='ParkPoles'||v==='AlanCornish'||v==='HallShutters'||v==='GateHelmet'){
    // Small additions share the underlying plan.
  }else if(v==='BaderBridge'||v==='WoodenSteps'){
    if(plan){
      if(v==='BaderBridge'){
        rect(c,0,.73,79.61,12.48,'#9d9689');
        rect(c,0,0,79.61,7.34,'#777570');
        for(let i=-37;i<35;i+=9)rect(c,i,0,4.91,.162,'#e8e4d9');
      }else rect(c,-2.61,0,29.16,2.17,'#a08b67');
    }
  }else if(v==='OakwoodCentre'){
    for(const [u,t,a,b] of ranges[v].slice(0,4)){
      if(plan){rect(c,u,t,a,b,'#66737b');rect(c,u,t,.83,b,'#a8b7b8');}
      else stamp(c,u,t,a+1,b+1,.51);
    }
    if(plan){rect(c,-.1,3,13.96,12.18,'#aeab92');disk(c,15.37,25.36,4.741,'#818982');disk(c,15.37,25.36,.964,'#adbeb7');}
    else disk(c,15.37,25.36,4.76,'#37351b61');
  }else if(v==='CafeParasols'||v==='CafeCover'){
    if(plan&&v==='CafeCover')rect(c,.624,-14.13,10.121,7.141,'#e5dcc5');
    if(plan&&v==='CafeParasols')for(const x0 of [-.81,3.329])disk(c,x0,-13.3,1.814,'#986741');
  }else if(plan&&v==='BoatHouse'){
    // Keep the two jetties separate from the roof in the survey overlay.
    for(const [u,t,a,b] of ranges[v].slice(1))rect(c,u,t,a,b,'#937050');
    rect(c,0,-4.69,2.21,2.28,'#856448');
    const [,,width,length]=ranges[v][0];
    rect(c,0,0,width,length,'#63534b');
    rect(c,width/4,0,width/2,length,'#806e62');
  }else if(plan&&v==='RowingBoat'){
    patch(c,[-2.62,0,-1.71,-.81,1.56,-.81,2.41,-.42,2.41,.42,1.56,.81,-1.71,.81],'#70432d');
    for(const seat of [-1.49,0,1.49])rect(c,seat,0,.37,1.48,'#c69a60');
    for(const side of [-1,1])outline(c,[-1.79,side*.49,1.59,side*1.24],.1,'#e2c499');
  }else if(ranges[v]){
    for(const [i,[u,t,a,b,h,yaw=0]] of ranges[v].entries()){
      local(c,u,t,yaw*RAD);
      if(plan){
        rect(c,0,0,a,b,'#705542');
        rect(c,0,0,Math.max(.1,a-.39),Math.max(.1,b-.39),
          v==='WestGarages'?'#677076':v==='SchoolPanels'?'#455672':v==='Market'?'#427569':v==='Sail'||v==='Stage'?'#f7ecce':h>=9?'#886754':'#a18267');
        const count=greenDivisions[v]?.[i];
        if(count){
          for(let j=1;j<count;j++)rect(c,-a/2+j*a/count,0,.12,b,v==='WestGarages'?'#414746':'#725844');
          rect(c,0,-b/2+.15,a-.28,.19,'#e5d5b8');
        }
      }else if(!['FirstWaitrose','FrozenFood','WestRidge','SchoolPanels'].includes(v)){
        stamp(c,.19,.32,a+1,b+1,.51);
      }
      c.restore();
    }
  }else if(v==='GoodCompanions'){
    for(const [x0,y0,w0,d0,col] of [[-11.1,2.82,7.1,14.39,'#794c40'],[-1.32,-.15,12.65,8.12,'#705445'],[10.83,-.52,11.66,8.24,'#774634'],[4.2,7.12,23.2,5.92,'#877e70']]){
      stamp(c,x0,y0,w0+.6,d0+.6,.77);
      if(plan)rect(c,x0,y0,w0,d0,col);
    }
  }else if(['CornerFrames','CornerRefit','PubGarden'].includes(v)){
    if(plan&&v==='CornerRefit')rect(c,19.84,-3,4.68,7.08,'#855e38');
  }else if(v==='GardenCourt'||v==='SouthCourt'){
    rect(c,0,0,16.4,34.66,'#82a05c');
    c.strokeStyle='#ecf0dd';c.lineWidth=.16;c.strokeRect(-5.485,-11.885,10.97,23.77);
    c.strokeRect(-4.115,-6.4,8.23,12.8);rect(c,0,0,12,.22,'#e9e7dc');
  }else if(v==='Cubicles'){
    if(plan)for(const x of [-14.86,0,14.86])for(let j=0;j<10;j++)rect(c,x+(j-4.5)*1.37,0,1.24,1.81,j%2?'#54746c':'#965d4e');
  }else if(['ParadeHip','ParadeSigns','ParadeWorks'].includes(v)){
    if(plan&&v==='ParadeWorks')rect(c,0,4.28,27,21.9,'#9e8673');
  }else if(v==='MarketStore'){
    stamp(c,0,0,23.3,56.9,.68);
    if(plan){
      rect(c,-.83,.086,20.98,56.19,'#858277');
      rect(c,11.3,-19,5.97,17.951,'#b4b4a9');
    }
  }else if(v==='GarageRow'){
    if(plan)for(let i=-6;i<=6;i++)rect(c,i*2.504,0,2.415,4.71,'#736c5d');
  }else if(v==='SwimmingPool'){
    rect(c,2.029,0,27.45,12.92,'#b6aa94');
    rect(c,-1.28,-.36,15.39,5.71,'#dfd4bd');
    rect(c,-1.28,-.36,14.84,5.03,'#717e78');
    if(plan)rect(c,12.59,-.12,6.27,12.81,'#766a62');
  }else if(v==='PoolWater'||v==='FormerBasin'){
    rect(c,-1.28,-.36,14.84,5.03,v==='PoolWater'?'#568594':'#928e7f');
  }else if(v==='Library'){
    rect(c,0,1.57,28.08,30.85,'#b2a392');
    for(let j=0;j<19;j++)rect(c,-12.7+1.41*j,15.31,.021,3.42,'#9e9585');
    for(let j=0;j<5;j++)rect(c,0,13.88+.731*j,27.4,.026,'#999481');
    stamp(c,0,0,27.44,27.44,.48);
    if(plan){
      rect(c,0,0,27.4,27.4,'#554e4b');
      c.rotate(Math.PI/4);
      rect(c,0,0,19.25,19.25,'#686054');
      rect(c,0,0,8.82,8.82,'#b8bb84');
    }
  }else if(v==='LibrarySide'||v==='EntranceBoard'){
    if(plan&&v==='LibrarySide')rect(c,14.7,-5.52,2.56,4.55,'#787268');
  }else if(v==='EastAnnexe'){
    if(plan){
      rect(c,0,0,20.64,7.66,'#956046');rect(c,6.48,-.31,7.32,16.26,'#906145');
    }else stamp(c,0,0,21.57,8.2,.73);
  }else if(['TimberScreen','HangingBoard','InnPorch','BlueParasols','EarlyLights','RiverBays','GreenBoard'].includes(v)){
    if(plan&&v==='InnPorch')rect(c,0,0,2.42,9.2,'#453f3a');
    if(plan&&v==='BlueParasols')for(const x of [-.24,4.94])disk(c,x,0,1.35,'#39568a');
    if(plan&&v==='TimberScreen')for(let i=-10;i<=10;i++)rect(c,0,i*.543,3.99,.161,'#79543c');
  }else if(v==='InnReturn'){
    if(plan){
      rect(c,-.247,-2.497,13.16,5.51,'#814636');rect(c,-3.43,1.61,6.61,7.51,'#764434');
      rect(c,3.17,2.02,6.32,3.76,'#8b6950');
    }
  }else if(v==='InnNorth'){
    if(plan){
      rect(c,-3.39,4.85,15.53,7.81,'#80513e');rect(c,4.84,3.74,6.53,9.31,'#89523d');
      rect(c,2.78,-3.67,12.1,6.02,'#84513a');rect(c,3.34,-7.68,7.43,3.03,'#7a544a');
      rect(c,9.59,-3.65,3.01,2.94,'#8c553e');
    }
  }else if(v==='InnDeck'||v==='InnSign'){
    if(plan&&v==='InnDeck')rect(c,8.94,1.32,3.86,10.97,'#916d52');
  }else if(v==='RiverFence'){
    if(plan)rect(c,0,0,5.98,10.67,'#8e7b62');
  }else if(v==='RiversideTables'||v==='Courtyard'){
    if(plan){
      for(let j=0;j<6;j++)rect(c,1.24+.071*j,-6.46+j*2.144,1.51,1.9,'#5c3e29');
      if(v==='Courtyard')for(let j=0;j<4;j++)disk(c,-1.72,-4.61+j*3.73,1.43,j%2?'#6c695f':'#d8cdbc');
      else for(let j=0;j<3;j++)rect(c,-1.72,-3.96+j*3.62,1.94,1.46,'#674b38');
    }
  }else if(v==='GardenWillow'){
    disk(c,0,0,5.42,'#23331a71');
    if(plan){disk(c,0,0,5,'#637a39');disk(c,-.57,1,3.38,'#899548');}
  }else if(v==='FiveGuys'){
    stamp(c,.6,.6,26.3,14.1,.46);
    if(plan){
      rect(c,-13.53,2.39,4.88,5.19,'#af343e');rect(c,0,0,23.76,10.7,'#42474c');
      rect(c,0,0,23.37,10.34,'#93989b');rect(c,5.55,5.28,4.66,1.29,'#b63842');
      for(const x of [-2.85,9.94])rect(c,x,-5.88,4.12,1.89,'#b83943');
    }
  }else if(v==='DinerFence'){
    if(plan)outline(c,[-20,6.24,-19.93,-6.75,-13.32,-13.4,-3.21,-15.64,9.98,-15.64,19.64,-14.51,28.33,-11.48],.36,'#844e43');
  }else if(v==='DinerBins'){
    if(plan)for(let i=0;i<6;i++)rect(c,-16.28,.61+i*.73,.689,.661,'#952329');
  }else if(v==='OrderLanes'){
    if(plan)for(const x of [-2.25,2.25]){
      rect(c,x,0,4.49,12,'#ae3541');rect(c,x,0,4.25,11.56,'#596065');
    }
  }else if(['HeightBar','DriveGuide','RestaurantPole'].includes(v)){
    if(plan)rect(c,0,0,w,Math.max(d,.56),'#b3273c');
  }else if(v==='PlayTunnels'){
    const line=[-4,-1.35,-1.38,1.33,1.32,-1.31,3.94,1.26];
    outline(c,line,1.36,'#46432f7a');
    if(plan)outline(c,line,1.05,'#dcddd6');
  }else if(v==='TyreSteps'){
    if(plan)for(const [x0,y0] of [[-2.29,.67],[-.54,.65],[.9,.54],[-.83,-.62],[.61,-.54],[2.11,-.63]]){
      disk(c,x0,y0,.62,'#353332');disk(c,x0,y0,.29,'#8ba955');
    }
  }else if(v==='PlayTower'){
    stamp(c,0,0,2.3,2.1,.48);
    if(plan){rect(c,0,0,1.84,1.71,'#705d4b');rect(c,-2.12,0,2.65,.71,'#f8c336');}
  }else if(v==='ClimbingNet'||v==='YellowBar'||v==='PlayBoat'){
    stamp(c,0,0,w,d,.42);
    if(plan)rect(c,0,0,w,Math.max(.25,d),v==='PlayBoat'?'#47788b':v==='YellowBar'?'#fac636':'#695443');
  }else if(v==='FieldShelter'){
    stamp(c,0,0,w,d,.38);
    if(plan)rect(c,0,0,w,d,'#efeee2');
  }else if(v.endsWith('Gazebo')){
    disk(c,0,0,2.43,plan?'#635543':'#52452f67');
  }else if(['TwoCourts','Parasols','RoofPanels'].includes(v)){
    // Ground or building drawn separately.
  }else if(v==='CourtPlanting'){
    if(plan)rect(c,-13.94,.72,4.61,5.22,'#849954');
  }else if(v==='PlayHouse'){
    if(plan)rect(c,0,0,w,d,'#e7818f');
  }else if(['LoddonBridge','WideCrossing','GreenRail','FirstWidening','Turnpike','BrickRailwayArch'].includes(v)){
    if(plan){rect(c,0,0,w,d,'#8d7862');rect(c,0,0,w,d*.74,'#beae90');}
  }else{
    const [u=0,t=0]=site.bounds||[];
    c.translate(u,t);
    if(w*d>62)stamp(c,.7,.7,w*.81,d*.84,.47);
    if(plan){
      rect(c,0,0,w,d,'#77563f');rect(c,0,0,w-.51,d-.51,'#ab704f');
    }
  }
  c.restore();
}
// Match the gap between the bollards to the centre of the café path.
// J45 shows a continuous grey footway, paired kerb ticks and double
// yellow lines. Stop at the extent of the view. The widths are estimates.
function headleyEntrance(c,year,detail){
  if(year>=2004){
    const apron=[230.05,1320.42,234.59,1320.99,231.56,1326.68,230.25,1331.79,
      224.39,1329.7,227.52,1324.9];
    patch(c,apron,'#bfaf99');
    if(detail){
      c.save();
      c.beginPath();path(c,apron,true);c.clip();
      local(c,229.86,1325.4,19.2*RAD);
      for(let j=-7;j<=8;j++){
        rect(c,j*1.12,0,.037,19,'#ad9f8a');
        rect(c,0,j*.884,13,.03,'#ad9f8a');
      }
      c.restore();c.restore();
    }
  }
  if(year<2025)return;
  c.save();c.lineCap='butt';c.lineJoin='round';
  const north=(d)=>[216.7-.102*d,1314.302+.995*d,
                      231.2-.129*d,1315.801+.9917*d,244.74-.155*d,1317.919+.988*d];
  outline(c,north(4.673),2.37,'#9e9890');
  outline(c,north(3.393),.288,'#b1a89d');
  outline(c,north(3.235),.128,'#6d655b');
  for(const d of [3.009,2.806])outline(c,north(d),.103,'#e3b830');
  if(detail){
    local(c,231.2,1315.8,Math.atan2(6.1,39));
    for(const x of [1.323,1.649])rect(c,x,3.651,.115,.811,'#dfb140');
    for(let i=0;i<=14;i++)rect(c,.99*i,3.401,.037,.242,'#7a736a');
    c.restore();
  }
  c.restore();
}

export function paint(c,tile,scene,detail,plan=false){
  c.lineCap='round';c.lineJoin='round';
  plots(c,tile,scene.year,detail);
  const areas=tile.areas.slice().sort((a,b)=>priorities.indexOf(a.k)-priorities.indexOf(b.k));
  for(const a of areas)if(a.k!=='flood')area(c,a,detail,scene.year,plan);
  for(const a of tile.homes)lawn(c,a,detail,scene.year);
  if(scene.year>=1956&&tile.e<606&&tile.e+stride>545&&tile.n>434&&tile.n-stride<503)pubCorner(c,scene.year);
  if(tile.e<951&&tile.e+stride>659&&tile.n>598&&tile.n-stride<900)school(c,scene.year);
  for(const {x,y,x2,y2,h,type} of tile.hedges){
    outline(c,[x,y,x2,y2],type==='Hedge'?h*.93:type==='FieldRail'?.133:.31,type==='Hedge'?'#5c743b':'#85674b');
  }
  const lines=tile.lines.filter(v=>v.flag!==1&&(plan||v.k!=='rail'));
  for(const k of ['stream','river'])for(const line of lines)if(line.k===k){
    road(c,line,scene.year,0,detail);
    if(detail&&!plan)soften(c,line,tile);
  }
  for(let pass=0;pass<3;pass++)for(const line of lines)if(line.k!=='river'&&line.k!=='stream')road(c,line,scene.year,pass,detail);
  if(scene.year>=2004&&tile.e<247&&tile.e+stride>214&&tile.n>1315&&tile.n-stride<1333){
    headleyEntrance(c,scene.year,detail);
  }
  if(scene.year>=1849&&tile.e<583&&tile.e+stride>542&&tile.n> -367&&tile.n-stride< -319){
    // J30. One side has a small pavement, the opposite wall stands
    // almost on the road edge. The kerbs and gullies come much later.
    local(c,562.464,-341.064,-14.478*RAD);
    if(scene.year>=1932){
      rect(c,3.077,0,1.32,21.37,'#bfb6aa');
      rect(c,2.426,0,.097,21.4,'#dbd5c5');
      if(detail)for(const y of [-11.71,8.51]){
        rect(c,2.138,y,.43,.541,'#5a534a');
        for(let j=-2;j<3;j++)rect(c,2.134+j*.076,y,.036,.5,'#888276');
      }
    }
    c.restore();
  }
  if(scene.year>=1996&&tile.e<795&&tile.e+stride>572&&tile.n> -577&&tile.n-stride< -368)bays(c,scene.year,detail);
  if(scene.year>=2026&&tile.e<511&&tile.e+stride>486&&tile.n> -448&&tile.n-stride< -428)junctionBox(c,outline,local);
  if(scene.year>=1963&&tile.e<188&&tile.e+stride>118&&tile.n>812&&tile.n-stride<873){
    local(c,149.7,841.7,-46.4*RAD);
    // Leave the path to the red doors and the drive from Arundel free.
    if(scene.year>=1982){
      for(let j=0;j<=8;j++)rect(c,24.26,-6.585+j*2.51,4.73,.092,'#e2ded0');
      rect(c,26.674,3.46,.113,20.163,'#deddd3');
    }
    c.restore();
  }
  if(scene.year>=1965&&tile.e<184&&tile.e+stride>93&&tile.n>1057&&tile.n-stride<1295){
    precinctGround(c,scene.year,detail,plan,{local,rect,patch,disk,outline});
  }
  if(scene.year>=2023&&tile.e<1200&&tile.e+stride>1117&&tile.n> -560&&tile.n-stride< -466){
    paintApproach(c,detail,{local,outline,rect,patch,disk,path});
  }
  if(scene.year>=1996&&tile.e<880&&tile.e+stride>655&&tile.n> -386&&tile.n-stride< -146){
    paintPark(c,scene.year,detail,plan,{local,outline,rect,disk,path});
  }
  if(scene.year>=2025&&tile.e<754&&tile.e+stride>658&&tile.n> -592&&tile.n-stride< -516)drive(c,detail);
  for(const a of areas)if(a.k==='flood'&&(plan||a.level==null))area(c,a,detail,scene.year,plan);
  if(plan)for(const line of tile.lines)if(line.flag===1){
    outline(c,line.p,line.width+.79,'#625849');outline(c,line.p,line.width,line.k==='rail'?'#6e5043':'#99928a');
    road(c,line,scene.year,2,true);
  }
  for(const a of tile.homes)footprint(c,a,plan);
  for(const site of tile.sites)building(c,site,scene.inventory.dimensions,plan);
  for(const a of tile.trees){
    if(detail)stamp(c,a.x+.44,a.y+.39,a.r*1.72,a.r*1.74,.59);
    else disk(c,a.x,a.y,a.r*.92,'#2a431f6b');
    if(plan){
      disk(c,a.x,a.y,a.r*.83,'#4a6238');
      disk(c,a.x-.47,a.y+.37,a.r*.68,['#798d4d','#718940','#8b9949'][a.kind%3]);
    }
  }
}
export function paintTile(tile,scene,res,plan=false){
  const cv=typeof document==='undefined'?new OffscreenCanvas(res,res):document.createElement('canvas');
  cv.width=cv.height=res;
  const c=cv.getContext('2d',{alpha:false,willReadFrequently:true}),f=res/stride;
  c.setTransform(f,0,0,-f,-tile.e*f,tile.n*f);
  paint(c,tile,scene,res>=355,plan);
  return cv;
}
