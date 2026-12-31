// Vector-paint each portion of ground at its current display resolution.
// The same painter drives the overhead option for non-WebGL browsers.
import {bays,cinemaParcel,drive} from './forecourt.js';
import {section,markings} from './junctions.js';
import {stride,hash,rng,clamp,bbox,RAD} from './geo.js';
const inks={
  pasture:'#a7b76f',
  lake:'#4b9096',wet:'#6a9390',grass:'#94b571',wood:'#819d5c',park:'#90b273',turf:'#84a85a',school:'#94ad68',
  gravel:'#c8ae80',earth:'#92795c',rough:'#b0aa76',sand:'#c3ad88',pitch:'#8ba657',sport:'#789982',
  retail:'#bbb29e',parking:'#98968d',yard:'#b4ac9c',pave:'#d1c3a9',court:'#b7a996',play:'#aaa792',
  hay:'#cdb66d',reed:'#8e9f5b',garden:'#80a44b',flood:'#659e9a'
};
const fields=['#c3b677','#b7bf75','#b4bc6e','#c6b46c','#a4b56b','#ced08a','#c7b575','#b4ba71','#a8b770','#bab36e'];
const paths={lane:'#85817a',street:'#918e83',path:'#c7b998',rail:'#7c7164',walk:'#c2b499',service:'#aeaa98',
  track:'#c1aa81',main:'#827f79',plaza:'#d8c6a7',river:'#438796',stream:'#518f95'};
const priorities=['pasture','wood','park','school','pitch','turf','grass','retail','hay','reed','rough','gravel','sand','earth','parking','yard','pave','court','sport','play','garden','lake','wet','flood'];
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
function area(c,a,detail,year){
  const {k,p,holes}=a;
  if(k==='lake'||k==='wet'){
    outline(c,p,4.5,'#82904f');outline(c,p,2.65,'#afa97c');outline(c,p,1.55,'#6c9485');
  }
  patch(c,p,k,holes);
  if(k==='flood'){
    c.save();c.clip('evenodd');const [l,b,r,t]=bbox(p);
    for(let j=b-10;j<t+10;j+=5.5)outline(c,[l-6,j,r+9,j+38],.65,'#afd4c8');
    c.restore();
  }
  if(!detail)return;
  if(['school','pitch','turf','park','parking','play','yard','sport','garden','gravel','hay','pave','lake','retail'].includes(k)){
    c.save();c.clip('evenodd');
    const [l,b,r,t]=bbox(p),cx=(l+r)*.5,cy=(b+t)*.5,w=r-l,d=t-b;
    if(k==='parking'&&cinemaParcel(p)){
      bays(c,year);
    }else if(k==='parking'){
      local(c,cx,cy,.23);
      const z=Math.max(w,d);
      for(let y=-z;y<=z;y+=16){
        for(let x=-z;x<=z;x+=2.55){
          rect(c,x,y,.104,10.7,'#dad6c4');
          if(hash((x+y)*987)<.42){
            const tint=['#ae6356','#757e80','#454a4a','#cecabb','#606f7d'][Math.floor(hash((x-y)*59)*5)];
            rect(c,x+1.23,y+2.53,1.65,4.21,tint);
          }
        }
        rect(c,0,y,2*z,.14,'#d6d2bc');
      }
      c.restore();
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
        else disk(c,x,y,gen()*(k==='garden'?.62:1.2),k==='garden'?'#b7a844':'#76563639');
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
function lawn(c,v,detail){
  if(v.ty==='block'||v.ty==='shed')return;
  local(c,v.x,v.y,v.a);
  const drive=Math.min(v.drive,15),t=v.d*.5,depth=drive+t*2+7;
  const w=v.w+Math.min(2.14,v.w*.23);
  rect(c,0,(7-drive)*.5,w,depth,['#9ba85e','#99ac64','#91ab5f','#a6b46b','#9fba70'][v.seed%5<0?0:v.seed%5]);
  rect(c,0,t+.76,w-.24,1.82,'#bfac8c');
  rect(c,w*.27,-t-drive/2,Math.min(2.85,w*.41),drive+.41,'#c0b7a3');
  if(detail){
    rect(c,-w*.46,4,.21,v.d+9,'#78734c');
    rect(c,0,t+7,w-.26,.31,'#687848');
    rect(c,-w*.24,-t-drive+.24,w*.51,.49,'#68803b');
    rect(c,-w*.12,-t-1,w*.6,.91,'#bba88c');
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
  const isRoad=['street','lane','main'].includes(k);
  let fill=paths[k];
  if(isRoad){
    if(year<1900)fill='#baa585';
    else if(year<1936)fill='#9d9280';
  }
  if(!pass){
    if(k==='river'||k==='stream'){
      outline(c,p,w+5,'#8b9559');outline(c,p,w+2.5,'#889471');outline(c,p,w+.8,'#83aaa1');
      outline(c,p,w,fill);
      if(detail&&k==='river')outline(c,p,.17,'#b1dad454',[5.6,1,2,15]);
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
    if(detail&&w>=9)outline(c,p,w-.6,'#e6dfc72a');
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
      local(c,752.5,735.94,1.1*RAD);
      rect(c,0,0,12.22,12.37,'#91ac48');
      c.restore();
    }
  }
  // Only the courts to the east have dated map evidence of this use.
  if(year>=1959&&year<2012){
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
  if(v==='SeniorSchool'){
    for(const [x0,y0,w0,d0] of [[0,17.3,84.5,7.71],[-24,-.7,6.7,33],[0,2,10.5,23],[25.5,0,8.85,34.7],[0,-13.12,53,8.72]]){
      rect(c,x0,y0,w0+3.06,d0+3.37,'#39301d42');rect(c,x0,y0,w0+.47,d0+.62,'#604836');
      if(plan){
        rect(c,x0,y0,w0,d0,'#a26147');rect(c,x0,y0+d0*.23,w0,d0*.45,'#6744386b');
      }
    }
  }else if(v==='GardenCourt'||v==='SouthCourt'){
    rect(c,0,0,16.4,34.66,'#82a05c');
    c.strokeStyle='#ecf0dd';c.lineWidth=.16;c.strokeRect(-5.485,-11.885,10.97,23.77);
    c.strokeRect(-4.115,-6.4,8.23,12.8);rect(c,0,0,12,.22,'#e9e7dc');
  }else if(v==='Cubicles'){
    if(plan)for(const x of [-14.86,0,14.86])for(let j=0;j<10;j++)rect(c,x+(j-4.5)*1.37,0,1.24,1.81,j%2?'#54746c':'#965d4e');
  }else if(v==='SwimmingPool'){
    rect(c,0,0,28.25,10.96,'#b8ad95');
    rect(c,-3.57,0,16.71,5.17,'#568594');
    if(plan)rect(c,10.66,0,6.44,10.72,'#947059');
  }else if(v==='BuildersYard'){
    for(const x of [-14.2,14.2]){
      if(plan)rect(c,x,0,6.33,26.35,'#71695e');
      else stamp(c,x,0,7.12,27.1,.74);
    }
    local(c,-30.1,20.04,.26);
    if(plan)rect(c,0,0,17.35,13.87,'#94634e');
    else stamp(c,0,0,18.15,14.23,.65);
    c.restore();
  }else if(v==='EastAnnexe'){
    if(plan){
      rect(c,0,0,20.64,7.66,'#956046');rect(c,6.48,-.31,7.32,16.26,'#906145');
    }else stamp(c,0,0,21.57,8.2,.73);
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
  }else if(v==='RiversideTables'){
    if(plan){
      for(let j=0;j<6;j++)rect(c,1.24+.071*j,-6.46+j*2.144,1.51,1.9,'#5c3e29');
      for(let j=0;j<3;j++)rect(c,-1.72,-3.96+j*3.62,1.94,1.46,'#674b38');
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
  }else if(['TwoCourts','SchoolPanels','SouthExtensions','Parasols','RoofPanels','CafeCover'].includes(v)){
    if(plan&&v==='SouthExtensions'){
      rect(c,-10.89,-20.52,11.32,12.36,'#854830');rect(c,14.57,-17.37,16.48,7.76,'#854830');
      rect(c,-.48,-16.91,12.11,5.7,'#884e38');rect(c,-13.26,6.89,14.41,9.86,'#765947');
    }
  }else if(['LoddonBridge','FirstWidening','Turnpike','BrickRailwayArch'].includes(v)){
    if(plan){rect(c,0,0,w,d,'#8d7862');rect(c,0,0,w,d*.74,'#beae90');}
  }else{
    if(w*d>62)stamp(c,.7,.7,w*.81,d*.84,.47);
    if(plan){
      rect(c,0,0,w,d,'#77563f');rect(c,0,0,w-.51,d-.51,'#ab704f');
      if(v==='Library')rect(c,0,0,8.44,8.44,'#b8bb84');
    }
  }
  c.restore();
}
export function paint(c,tile,scene,detail,plan=false){
  c.lineCap='round';c.lineJoin='round';
  plots(c,tile,scene.year,detail);
  const areas=tile.areas.slice().sort((a,b)=>priorities.indexOf(a.k)-priorities.indexOf(b.k));
  for(const a of areas)if(a.k!=='flood')area(c,a,detail,scene.year);
  for(const a of tile.homes)lawn(c,a,detail);
  if(tile.e<951&&tile.e+stride>659&&tile.n>598&&tile.n-stride<900)school(c,scene.year);
  for(const {x,y,x2,y2,h,type} of tile.hedges){
    outline(c,[x,y,x2,y2],type==='Fence'?.31:h*.93,type==='Fence'?'#85674b':'#5c743b');
  }
  const lines=tile.lines.filter(v=>v.flag!==1&&(plan||v.k!=='rail'));
  for(const k of ['stream','river'])for(const line of lines)if(line.k===k)road(c,line,scene.year,0,detail);
  for(let pass=0;pass<3;pass++)for(const line of lines)if(line.k!=='river'&&line.k!=='stream')road(c,line,scene.year,pass,detail);
  if(scene.year>=2025&&tile.e<754&&tile.e+stride>658&&tile.n> -592&&tile.n-stride< -516)drive(c,detail);
  for(const a of areas)if(a.k==='flood')area(c,a,detail,scene.year);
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
