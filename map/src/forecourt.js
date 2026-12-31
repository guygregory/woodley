// The atrium centre and angle are shared with cinema.py. The drive axes
// measured on M22 set the spacing of the rows. Individual bays, lamps
// and parked vehicles are illustrative. T24 dates the public opening.
const X=696.14,Y=-446.51,A=-17.35*Math.PI/180;
const c=Math.cos(A),s=Math.sin(A);
const grid=(x,y)=>[X+x*c-y*s,Y+x*s+y*c];
export const cinemaWays=new Set([72625058,72625105,72625154,72625187,72625196,72625197,72625222,72625236,
  72625239,72625252,72625259,72625271,72625279,72625306,72625329,72628966,1025629258]);
export const cinemaParcel=p=>Math.hypot(p[0]-600.1,p[1]+429.5)<.5;
const banks=[[-68.7,-61.2,-41.2],[-68.7,-31.2,23.8],[-53.4,-66.2,-41.2],[-37.6,-71.2,-41.2],[-22,-76.2,-41.2],
  [-6.6,-83.7,-41.2],[9.13,-93.7,-41.2],[24.8,-96.2,-41.2],[40.5,-96.2,-41.2],
  [55.92,-78.7,-41.2],[70.6,-73.7,23.8]];

function rows(year){
  if(year<2025)return banks;
  return banks.map(([x,min,max])=>[x,
    x>64?-68.7:x>49?-73.7:x>8?-83.7:min,max]);
}
export function bays(ctx,year){
  ctx.save();
  ctx.translate(X,Y);ctx.rotate(A);
  ctx.fillStyle='#d5d1be';
  for(const [x,min,max] of rows(year)){
    ctx.fillRect(x-.068,min,.136,max-min);
    for(let y=min;y<max+.02;y+=2.5)ctx.fillRect(x-4.86,y,9.72,.097);
  }
  // Single rows parallel to the railway, away from the front entrance.
  for(let x=-67;x<68;x+=2.5)ctx.fillRect(x,41,.104,5);
  ctx.restore();
}

export function parking(prop,random,year,tree){
  const tints=['#72757a','#c4c6bc','#565557','#8f3e32','#afb4b9','#44535e','#3c5969','#e4e1d7'];
  const active=rows(year);
  for(const [index,[x,min,max]] of banks.entries()){
    const lampY=-48.7,first=active[index][1];
    if(lampY>min&&lampY<max)prop('Lamp',...grid(x,lampY),A);
    for(let y=min+1.25;y<max;y+=2.5)for(const side of [-1,1]){
      if(random()>.32||Math.abs(y-lampY)<1.45)continue;
      const angle=A+(random()>.5?Math.PI:0),scale=.925+random()*.111,tint=tints[Math.floor(random()*tints.length)];
      if(y<first||year>=2025&&x===40.5&&side===-1&&y< -71.2)continue;
      prop('Car',...grid(x+side*2.48,y),angle,scale,null,tint);
    }
  }
  if(year<2025)return;
  // The planting drawing specifies low borders and groups of trees.
  // Individual surviving shrubs, colours and vehicles are conjectural.
  for(const [x,y,a,n] of [[-21.84,-6.9,Math.PI/2,11],[-14.81,-18.25,-.42,15],
      [-4.3,-22.26,0,28],[12,-22.3,.37,10],[17.55,-20.18,.853,7]]){
    for(let i=0;i<n;i++){
      const v=.641*i+.04*random();
      prop('Hedge',...onSite(x+v*Math.cos(a),y+v*Math.sin(a)),B+a,.48+.41*random());
    }
  }
  for(let i=0;i<32;i++)prop('Hedge',...onSite(...entry(5.66,-10+i*.8)),B-angle,.59+.34*random());
  for(const [i,[u,v]] of [[-24,-.26],[-24,-5.56],[-23,-9.91],[-3.79,-23.6],[2.3,-23.8],
      [8.15,-24.4],entry(6.58,-9),entry(6.59,-1.8),entry(6.64,6.4)].entries()){
    tree(...onSite(u,v),2.8+.53*random(),1.027+.354*random(),260921+i,3);
  }
  if(year<2026)return;
  for(const [u,v,a,t] of [[-2.76,-13.68,Math.PI,7],[-11.04,-13.65,Math.PI,3],
      [8.17,-19.734,Math.PI,2],[4.85,17.71,0,6],[-1.3,8.53,0,5]]){
    prop('Car',...onSite(u,v),B+a,.97,null,tints[t]);
  }
  for(const [x,y,t] of [[-2.47,-3.637,6],[2.42,3.869,0],[2.42,10.85,7]]){
    prop('Car',...onSite(...entry(x,y)),B-angle-Math.PI/2,.96,null,tints[t]);
  }
}

// R8 (T39), rotated to the cladding line. Local origin is the middle of
// the north face. The survey station on T38 fixes its position. All
// dimensions here are metres. Positive v points towards the cinema.
const E=698.11,N=-546.87,B=-17.314*Math.PI/180,C=Math.cos(B),S=Math.sin(B);
const onSite=(u,v)=>[E+C*u-S*v,N+S*u+C*v];
const bound=x=>Math.max(0,Math.min(1,x));
const angle=35.54*Math.PI/180;
const entry=(x,y)=>[28+x*Math.cos(angle)+y*Math.sin(angle),-.5-x*Math.sin(angle)+y*Math.cos(angle)];

// Grade the last stretch up to the serving windows. T40 gives a 230 mm
// difference to the floor at the windows and 1125 mm near the front.
export function forecourtHeight(x,y,z){
  const u=(x-E)*C+(y-N)*S,v=(y-N)*C-(x-E)*S;
  const weight=bound((u+26)/10)*bound((46-u)/6)*bound((v+26)/6)*bound((22-v)/11);
  if(!weight)return z;
  const serve=bound((-v-3)/8)*bound((u+23)/12)*bound((25-u)/12);
  const level=3.83+.895*serve+.17*bound((u-19)/7)*bound((14-v)/12);
  return z+(level-z)*weight;
}

// Bypass pre-construction parking aisles that continued under the new
// building. T37 also removes the southern pedestrian entrance.
export function laterParking(i,p,add){
  const lane=(x,y,end)=>add('service',4.5,[...onSite(x,y),...p.slice(end,end+2)],0,i);
  switch(i){
    case 72625105:lane(-14.35,7,2);break;
    case 72625306:lane(1,7,0);break;
    case 72625187:lane(16.85,7,2);break;
    case 72625239:add('service',5.6,p.slice(2),0,i);break;
    case 72625271:
    case 443654374:break;
    default:return false;
  }
  return true;
}

const asphalt='#797a78',paving='#c9c1ad',kerb='#d4cab5',mark='#f1e9d7',plant='#777f43';
const asphaltEdge='#696865';
function island(c,path,fill,pad=.22){
  c.beginPath();path();c.closePath();c.fillStyle=fill;c.fill();
  if(pad){c.strokeStyle=kerb;c.lineWidth=pad;c.stroke()}
}
function stripe(c,x,y,w,h,col=mark){
  c.fillStyle=col;c.fillRect(x-w/2,y-h/2,w,h);
}
function arrow(c,x,y,t,size=1){
  c.save();c.translate(x,y);c.rotate(t);c.scale(size,size);
  island(c,()=>{
    c.moveTo(-2,-.126);c.lineTo(.54,-.126);c.lineTo(.43,-.53);c.lineTo(2,0);
    c.lineTo(.43,.53);c.lineTo(.54,.126);c.lineTo(-2,.126);
  },mark,0);
  c.restore();
}
function hatch(c,x,y,w,d){
  c.save();c.translate(x,y);
  for(const turn of [1,-1]){
    c.beginPath();
    for(let i=-w;i<=w;i+=1.44){
      c.moveTo(i-d,turn*d);c.lineTo(i+d,-turn*d);
    }
    c.lineWidth=.095;c.strokeStyle=mark;c.stroke();
  }
  c.restore();
}

// Shape the separate paved island even where it projects beyond the earlier
// OSM parking polygon. The same canvas feeds WebGL, plan view and Blender.
export function drive(c,detail){
  c.save();c.translate(E,N);c.rotate(B);
  c.lineCap='butt';
  const rim=()=>{
    c.moveTo(-27.23,9.96);c.lineTo(15.7,9.96);c.quadraticCurveTo(18.8,9.96,20.42,12.04);
    c.lineTo(28.7,23.4);c.lineTo(32.06,25);c.lineTo(43.25,24.82);
    c.lineTo(42.98,15.5);c.lineTo(21.71,-14.65);c.quadraticCurveTo(17.29,-21.25,11.78,-21.25);
    c.lineTo(-6.664,-21.25);c.bezierCurveTo(-16.42,-21.25,-20.81,-16.21,-20.81,-6.43);
    c.lineTo(-20.81,1.11);c.lineTo(-24.38,3.82);c.lineTo(-28.4,3.82);
  };
  island(c,rim,asphalt,.22);
  // Through aisle, entry splitter and protected walk from accessible bays.
  stripe(c,-22.59,6.95,18.68,5.9,'#96948a');
  // Join the access from the north to the two lanes and reserve space
  // on the east for the existing foot crossing, away from the order roof.
  stripe(c,36.71,24.52,8.88,5.45,'#98968d');
  arrow(c,36.26,21.94,0,.9);
  island(c,()=>{
    c.moveTo(18.69,11.09);c.lineTo(26.54,22.03);c.lineTo(19.8,22.03);c.lineTo(19.8,17.5);
    c.lineTo(17.93,17.44);c.lineTo(17.93,11.54);
  },paving);
  island(c,()=>{
    c.moveTo(-16.31,3.9);c.lineTo(17.73,3.9);c.bezierCurveTo(21,3.9,23.1,5.16,25.18,8.11);
    c.lineTo(33.20,19.26);c.quadraticCurveTo(35.17,21.7,36.03,19.33);
    c.lineTo(20.46,-2.45);c.bezierCurveTo(18.8,-4.88,19.44,-12.12,13.47,-12.12);
    c.lineTo(-11.58,-12.12);c.bezierCurveTo(-15.44,-12.12,-17.5,-9.52,-17.5,-6.27);
    c.lineTo(-17.5,2.25);c.quadraticCurveTo(-17.5,3.9,-16.31,3.9);
  },paving);
  // Central hatching separates collection from the outer lane until
  // vehicles have passed the windows.
  c.save();
  island(c,()=>{
    c.moveTo(-12.83,-15.34);c.lineTo(13.27,-15.34);c.lineTo(17.68,-14.01);
    c.quadraticCurveTo(19.76,-13.2,17.79,-15.21);
    c.quadraticCurveTo(15.39,-18.18,11.78,-18.18);c.lineTo(-6.57,-18.18);
    c.quadraticCurveTo(-10.4,-18.18,-12.95,-16.39);
    c.quadraticCurveTo(-13.96,-15.43,-12.83,-15.34);
  },asphaltEdge,.12);c.clip();
  if(detail)hatch(c,0,-16.65,24,4);
  c.restore();
  c.save();
  c.translate(28,-.5);c.rotate(-angle);
  island(c,()=>{
    c.moveTo(-.45,-10.62);c.lineTo(-.45,17.0);c.lineTo(.45,17.0);c.lineTo(.45,-10.62);
    c.quadraticCurveTo(0,-11.6,-.45,-10.62);
  },paving,.16);
  for(const u of [-5,5]){
    stripe(c,u,2.38,.735,29.07,plant);
    stripe(c,u*.934,2.3,.213,29.42,kerb);
  }
  if(detail)for(const u of [-2.49,2.49]){
    arrow(c,u,10,-Math.PI/2);
    arrow(c,u,-8,-Math.PI/2,.77);
    stripe(c,u,6.52,3.53,.137);
  }
  c.restore();
  // West island and crossing. The R8 bays and older parking rows
  // are independently surveyed, so their centrelines differ slightly.
  island(c,()=>{
    c.moveTo(-22.71,-7.1);c.lineTo(-22.71,2);c.lineTo(-20.97,3.43);
    c.lineTo(-20.97,-8.43);c.lineTo(-21.14,-9.18);
  },plant);
  if(detail){
    for(let v=4.44;v<10;v+=1.441)stripe(c,8.82,v,6.4,.65);
    for(let u=-13;u<5;u+=4)stripe(c,u,7,1.78,.137);
    for(const u of [-7,6])arrow(c,u,-19.74,Math.PI);
    arrow(c,-7.92,-13.64,Math.PI,.84);arrow(c,-19.12,-3.81,Math.PI/2,.86);
    arrow(c,-9.221,8.53,0);arrow(c,-9.221,5.427,Math.PI);
    stripe(c,-19.17,3.41,3,.24);stripe(c,-19.17,2.97,3,.113);
    stripe(c,-19.18,1.01,1.49,.117);
    // Hatching alongside four accessible bays.
    c.save();
    stripe(c,4.18,16.24,6.4,12.1,'#9c998d');
    for(let i=0;i<4;i++){
      const y=11.671+i*3.034;
      stripe(c,4.18,y-1.48,6.41,.103,'#e8c679');
      c.beginPath();c.arc(3,y,.55,.24,4.71);c.lineWidth=.114;c.strokeStyle='#e8c679';c.stroke();
      stripe(c,3.13,y+.182,.118,1.11,'#e8c679');stripe(c,3.426,y,.626,.113,'#e8c679');
    }
    stripe(c,4.19,22.318,6.43,.103,'#e8c679');
    stripe(c,7.386,16.24,.13,12.1,'#e8c679');
    c.save();c.beginPath();c.rect(.146,10.21,1.25,12.13);c.clip();
    for(let j=0;j<17;j++){
      c.beginPath();c.moveTo(.15,10+.8*j);c.lineTo(1.39,10.94+.8*j);
      c.lineWidth=.092;c.strokeStyle='#e8c679';c.stroke();
    }
    c.restore();c.restore();
  }
  c.restore();
}
