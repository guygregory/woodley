// Grid checked at E476700 N171520 on survey T38, PDF p27, 1:200.
// Its centreline through the doors misses the T26/D61 atrium by <0.1 m.
// Use one plan for the original rows, then cut back at T39's kerbs.
const X=696.14,Y=-446.51,A=-17.35*Math.PI/180;
const c=Math.cos(A),s=Math.sin(A);
const grid=(x,y)=>[X+x*c-y*s,Y+x*s+y*c];
export const cinemaWays=new Set([72625058,72625105,72625154,72625187,72625196,72625197,72625222,72625236,
  72625239,72625252,72625259,72625271,72625279,72625306,72625329,72628966,1025629258]);
export const cinemaParcel=p=>Math.hypot(p[0]-600.1,p[1]+429.5)<.5;
// x centre, nearest y, depth in 2.4 m divisions, paired lamp y.
// The west edge and the railway-side bays are less certain.
const banks=[[-85.53,-29.87,10,null],[-70.15,-39.49,8,null],
  [-54.19,-39.48,11,null],[-38.99,-39.48,13,-41.83],
  [-23.27,-39.49,16,-60.94],[-7.85,-39.54,19,-41.85],
  [7.99,-39.56,23,-42],[23.35,-39.43,23,-41.92],[39.11,-39.4,23,-63.44],
  [54.57,-39.43,21,-41.78],[68.83,21.75,40,null],[74.945,21.75,35,null]];
const divisions=(year,i,n)=>year<2025?n:Math.min(n,([,,,,,,16,16,16,11,35,34])[i]??n);
function extend(i,j,s){
  // Clipped ends, empty service aisles and the two outside single rows.
  return i===6&&j===22&&s<0||i===5&&j>=17&&s<0||i===9&&j>=16+(s>0?0:2)||
    i===10&&s>0||i===11&&s<0;
}
function room(i,j,s,year){
  return !extend(i,j,s)&&j<divisions(year,i,banks[i][2]);
}
const islands=[[-70.24,-58.13,3.26,1.87],[-54.09,-65.31,3.77,2.02],[-38.98,-69.91,3.63,1.763],
  [-23.29,-76.87,3.4,1.75],[-10.18,-84.87,3.3,3.1],[5.52,-95.04,3.99,2.23],[23.3,-96.23,3.9,2.28],
  [39.18,-96.13,4,2.24],[56.23,-78.92,2.67,3.53],[68.32,-72.47,3.5,4.38]];
function rows(year,visit){
  for(const [i,[x,y,n,light]] of banks.entries()){
    for(let j=0;j<n;j++)for(const side of [-1,1]){
      const h=i>9?1.04:2.363;
      visit(i,j,x+side*h,y-2.4*(j+.5),side,room(i,j,side,year),light);
    }
  }
  for(const s of [-1,1])for(let j=0;j<13;j++)visit(12,j,s*(22.07+j*2.375),-31.45,s,true,null);
}
export function bays(ctx,year,detail=true){
  ctx.save();
  ctx.translate(X,Y);ctx.rotate(A);
  ctx.lineWidth=.09;ctx.strokeStyle='#dedbce';ctx.beginPath();
  rows(year,(i,j,x,y,side,draw)=>{
    if(!draw)return;
    const left=x-2.375,right=x+2.375;
    if(i===12){
      const a=side*x-1.188;
      ctx.moveTo(side*a,-29.038);ctx.lineTo(side*a,-33.796);
      ctx.lineTo(side*(a+2.375),-33.796);ctx.lineTo(side*(a+2.375),-29.038);
    }else{
      ctx.moveTo(x-side*2.37,y-1.2);ctx.lineTo(x-side*2.37,y+1.2);
      ctx.moveTo(left,y-1.2);ctx.lineTo(right,y-1.2);
      if(!j){ctx.moveTo(left,y+1.2);ctx.lineTo(right,y+1.2)}
    }
  });
  ctx.stroke();
  for(const [i,[x,y,w,d]] of islands.entries()){
    if(i>3&&year>=2025)continue;
    island(ctx,()=>{
      ctx.moveTo(x-w/2,y+d/2);ctx.lineTo(x+w/2,y+d/2);ctx.lineTo(x+w/2,y-d/2);
      ctx.lineTo(x-w/2,y-d*.11);
    },'#adb08e',.209);
  }
  if(detail){
    for(let i=1;i<10;i++){
      const x=(banks[i][0]+banks[i-1][0])/2;
      const y=-48.36-i*1.9;
      if(year>=2025&&i>=9)continue;
      arrow(ctx,x-1.43,y,Math.PI/2,.85);arrow(ctx,x+1.43,y,-Math.PI/2,.85);
    }
    arrow(ctx,-14.34,-36,0,.843);arrow(ctx,51.53,-36,0,.843);
    arrow(ctx,62.97,-11.15,Math.PI/2,.83);arrow(ctx,61.29,-22.69,-Math.PI/2,.83);
    // Dark drainage slots along the low sides of the aisles.
    for(const [x,y1,y2] of [[-28.06,-51,-72],[-12.77,-51,-79],[3.04,-51,-79],[28.23,-39,-76],[49.8,-45,-63]]){
      stripe(ctx,x,(y1+y2)/2,.178,y1-y2,'#706e67');
      for(let y=y2;y<y1;y+=.387)stripe(ctx,x,y,.192,.031,'#b0afa3');
    }
  }
  for(let x=-67;x<68;x+=2.5)stripe(ctx,x,43.5,.095,5,'#d5d1be');
  ctx.restore();
}

export function parking(prop,random,year,tree,boundary){
  const tints=['#67737d','#c4c6bc','#565557','#963d34','#afb4b9','#44535e','#3c5969','#e4e1d7'];
  const plots=[[8,-49.03],[8,-58.66],[8,-68.18],[-7.7,-77.7]];
  for(const [x,,,y] of banks)if(y!=null)prop('ParkLight',...grid(x,y),A);
  // Consume one complete stable sequence including removed bays, so the
  // same cars stay in place on comparison even when an aisle disappears.
  rows(year,(i,j,x,y,s,draw,lamp)=>{
    const skip=random()>.289;
    const angle=A+(random()>.5?Math.PI:0)+(i===12?Math.PI/2:0);
    const scale=.914+random()*.117,tint=tints[Math.floor(random()*tints.length)];
    if(skip||!draw||lamp!=null&&Math.abs(y-lamp)<1.34||
       plots.some(([a,b])=>Math.abs(x-a)<3.8&&Math.abs(y-b)<1.96))return;
    prop('Car',...grid(x,y),angle,scale,null,tint);
  });
  for(const [i,[x,y]] of plots.entries()){
    tree(...grid(x,y),3.12+(i%2)*1.418,1.14+i*.085,6303+i,1);
  }
  // Green strip on the road edge in J18, J19 and J25. Keep gaps at
  // the two entrances, as in the aerial and the October planting sheet.
  boundary([[-90,-69.2],[-53,-76.8],[-33,-83.9],[-21,-90],[-14,-96]].flatMap(p=>grid(...p)),1.218,'Hedge',0);
  boundary([[78.98,-40],[79.31,2],[78.75,18]].flatMap(p=>grid(...p)),1.189,'Hedge',0);
  for(const [i,[x,y]] of [[80.41,-3.33],[80.16,-16.38],[79.97,-25.77],[79.77,-37.44],[-38.68,-84.31],[-58.63,-78.74],[-66.89,-77.26]].entries()){
    tree(...grid(x,y),5.36+i%3,1.39+i%3*.335,76012+i,4);
  }
  if(year<2026)return;
  // The opening photos show planted beds. December has bare ground.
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
  for(const [u,v,a,t] of [[-2.76,-13.68,Math.PI,7],[-11.04,-13.65,Math.PI,3],
      [8.17,-19.734,Math.PI,2],[4.85,17.71,0,6],[-1.3,8.53,0,5]]){
    prop('Car',...onSite(u,v),B+a,.97,null,tints[t]);
  }
  for(const [x,y,t] of [[-2.47,-3.637,6],[2.42,3.869,0],[2.42,10.85,7]]){
    prop('Car',...onSite(...entry(x,y)),B-angle-Math.PI/2,.96,null,tints[t]);
  }
}

// T38 section through the apron and cross aisle. The 2017 ground
// rises under the central crossing. Interpolate printed spot levels,
// blending the outer car park into D61 beyond the front rows.
const relief=[
  [-56,2.921,2.931],[-45,3.01,3.05],[-35,3.21,3.08],[-28,3.76,3.185],
  [-21,4.21,3.51],[-16.73,4.51,3.72],[-11.21,4.67,4.03],[-5.19,4.733,4.258],
  [0,4.732,4.575],[4.387,4.734,4.523],[9.91,4.7,4.246],[15.434,4.625,4.09],
  [20.94,4.39,3.81],[28.17,3.944,3.726],[35.46,3.753,3.636],[47,3.627,3.581],[61,3.478,3.485]
];
export function cinemaApproach(x,y,z){
  const u=(x-X)*c+(y-Y)*s,v=(y-Y)*c-(x-X)*s;
  if(v<=-55||v>=-20||u<=-56||u>=61)return z;
  let i=1;
  while(i<relief.length-1&&u>relief[i][0])i++;
  const [l,m,n]=relief[i-1],[r,p,q]=relief[i],t=(u-l)/(r-l);
  const h=m+(p-m)*t,k=n+(q-n)*t;
  const level=h+(k-h)*bound((-33.671-v)/6.07);
  const weight=bound((v+55)/15)*bound((-20-v)/8)*bound((u+56)/7)*bound((61-u)/9);
  return z+(level-z)*weight;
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
