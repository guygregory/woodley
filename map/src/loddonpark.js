// V95 gives the geometry in November 2020, long after the bus moved.
// The compact pattern below is an interpretation of the angled rows,
// kerbs and islands. The same functions place the cars and the paint.
import {riverUnderBypass} from './banks.js';
import sections from '../data/viaduct.json' with {type:'json'};
import {inside} from './planting.js';
const rad=Math.PI/180;
const south=[667.3,-339.7,678.2,-326.2,686.83,-311.53,697.4,-303.1,709.8,-299.23,
  717.98,-295.56,727.5,-294.28,747.13,-292.54,751.11,-294.5,758.14,-291.7,
  776.62,-254.27,780.39,-249.51,790.33,-227.33,798.2,-208.29,802.56,-201.58];
const base=[813.9,-182.74,824.91,-177.3,861.37,-168.81,866.39,-170.3];
const tip=[813.9,-182.74,824.59,-169.55,834.97,-162.81,863.8,-155.61,872.36,-155.01];
const east=[856.16,-209.13,850.6,-231.62,845.1,-235.88,836.9,-239.01,
  848.57,-273.99,844.17,-286.98,836.3,-299,830.82,-302,829.91,-319.38,
  835.65,-347.73,833.39,-354.11,825.7,-368.1,810.83,-380.21,801.81,-383.55,792.63,-383.47,
  683.52,-347.106,676.7,-346.16,672.13,-344.61];
const initial=[...south,...base,...east];
const later=[...south,...tip,...east];
const oldDrive=new Set([72625069,72625094,72625226,72625063,72625122,72625137,
  72625227,72625283,72625321,72625330,671153063,671153065,671153067,72625262,
  72625300,671153060,671153061,1028486020,1033064090,443667073]);

export function parkLine(i,p,Y,L){
  if(i===552601634&&Y>=1974){
    L('river',18,riverUnderBypass(p),0,i);
    return true;
  }
  return oldDrive.has(i)||i===48348444&&Y<1996;
}

export function inPark(x,y,Y){
  return Y>=1996&&x>665&&x<878&&y> -387&&y< -146&&inside(x,y,Y<2002?initial:later);
}

// Stable lower datum for the quays. Keep the ground-level access roads
// below the slip, and the main decks separate above Bader Way.
export function underpass(x,y,z,Y){
  if(Y<1974||x<499||x>907||y> -243||y< -375)return z;
  const ramp=t=>Math.max(0,Math.min(1,t));
  // Both banks below the upper deck follow the common channel in banks.js.
  if(x<577){
    const d=y+304.48+(x-551.85)*.166;
    const u=y+287.7+(x-558.1)*.172;
    const v=y+317.53+(x-548.38)*.183;
    const rampIn=ramp((x-499)/21);
    // After the cap the terrain must drop away beneath the deck.
    // Allow a whole height-grid cell to complete the transition.
    const w=rampIn*ramp((560.74+.167*d-x)*.222)*ramp((10.78-Math.abs(d))*.43);
    z+=(13.991-(x-551.85)*.009+.021*d-z)*w;
    const r=rampIn*ramp((566.38+.172*u-x)*.221)*ramp((10.77-Math.abs(u))*.45);
    z+=(13.629-(x-558.1)*.007-.019*u-z)*r;
    const b=rampIn*ramp((556.42+.171*v-x)*.254)*ramp((7.419-Math.abs(v))*.535);
    z+=(13.69-(x-548.38)*.009-.007*v-z)*b;
  }
  if(x>862){
    const d=y+290.65-(x-873.9)*.267;
    const u=y+269.82-(x-879.4)*.267;
    const w=ramp((x-865.22+.268*d)/4.53)*ramp((907-x)*.056)*ramp((11.03-Math.abs(d))*.37);
    z+=(11.831-(x-873.9)*.008+.021*d-z)*w;
    const r=ramp((x-870.02+.268*u)/5.35)*ramp((907-x)*.059)*ramp((12.01-Math.abs(u))*.371);
    z+=(11.524-(x-879.4)*.006-.019*u-z)*r;
  }
  if(Y>=1995&&x>782&&x<822){
    const w=ramp((x-782)/18)*ramp((822-x)/8)*ramp((9-Math.abs(y+324.1-(x-810)*.08))*.238);
    z+=(3.396-.008*(x-810)-z)*w;
  }
  return z;
}

// J35–38 show two roofs. V95 gives the surviving paving and columns.
// Keep paving when the service moves in 2015.
const stops=[[790.19,-367.93,-17.18,3.77],[826.51,-250.71,194.47,9.42]];
const waiting=[
  [816.35,-251.51,823.81,-249.63,830.73,-247.82,834.99,-247.81,836.61,-248.25,837.41,-250.28,
    836.88,-253.04,831.62,-253.75,827.02,-255.42,819.87,-256.94,816.88,-257.78,812.72,-258.1,
    809.29,-257.88,808.57,-256.97,808.49,-254.49,810.25,-252.81],
  [778.36,-362.36,786.92,-365.05,795.77,-367.78,803.9,-370.36,805.23,-370.83,805.36,-371.82,804.68,-373.1,
    798.84,-373.99,793.35,-371.18,786.52,-367.87,778.59,-363.98]
];
const posts=[
  [695.5,-352.28],[719.25,-360.15],[743.43,-368.75],[771.63,-376.93],[800.3,-383.99],
  [785.37,-345.81],[815.42,-358.78],[818.57,-372.45],[691.72,-324.14],[665.3,-336.07],
  [754.97,-315.02],[751.72,-293.44],[767.17,-295.71],[791.16,-291.51],
  [791.8,-319.86],[816.82,-285.22],[793.1,-291.34],[832.68,-289.21],
  [805.07,-253.92],[777.21,-259.65],[832.95,-248.21],[849.47,-230.06],
  [795.72,-224.87],[822.08,-220.26],[839.77,-216.58],[857.95,-216.29],
  [816.54,-188.78],[834.96,-184.6],[832.38,-170.05,2002],[862.24,-165.26,2002],[849.45,-167.19,2002]
];
const parkColours=['#60685b','#9b9891','#b9c1be','#973c2b','#f5f0e6','#463d3e','#30524f','#a99483','#353d4f','#697680','#365782'];

function bays(Y,row){
  // Start at a stripe centre. The kerblines in the north are on a
  // 12–13° grid but the end of each bay is skewed by some 32°.
  function stripe(x,y,n,dir,pitch=2.391,angle=dir+90,wide=4.71,second=false){
    dir*=rad;
    angle*=rad;
    const u=Math.cos(angle),v=Math.sin(angle);
    const roll=(a,b)=>row(a,b,n,Math.cos(dir)*pitch,Math.sin(dir)*pitch,angle,wide);
    roll(x,y);
    if(second)roll(x+4.782*u,y+4.782*v);
  }
  for(const args of [[687.6,-346.3,46,-17.8],[712.4,-343.9,10,-18.4],[747.8,-339.3,15,6.1],
      [749.3,-350.4,22,-17.2],[777.5,-348.3,15,-17.3],[790.4,-347.3,11,-16.7],
      [800.4,-339.1,9,-17.4],[791.2,-336.2,2,-17.4],[700.42,-316.24,8,4.81,2.719,58.82,4.425],
      [708.54,-306.23,7,3.33,2.71,61.11,4.385]])stripe(...args);
  // Six angled bays in most intervals between supports. Both lines
  // use the same skew, with only the normal clearance adjusted.
  for(const side of ['south','north']){
    const list=sections[side].piers;
    for(let j=side==='north'?7:6;j<=8;j++){
      const [x,y,t]=list[j],[e,n,u]=list[j+1];
      const a=rad*(t+u)*.5,h=Math.atan2(n-y,e-x);
      const w=2.391/Math.sin(a-h);
      stripe((x+e)*.5-Math.cos(h)*w*3-2.391*Math.cos(a),
        (y+n)*.5-Math.sin(h)*w*3-2.391*Math.sin(a),6,h/rad,w,a/rad,4.621,true);
    }
  }
  for(const args of [[770.4,-280.7,19,69.9],[779,-262.6,9,70.55],
    [789.7,-241.2,11,69.6],[828.3,-232.4,6,69.3],
    [797.4,-227.3,10,70],[833.2,-219.2,4,70.3],
    [806.7,-209.6,9,70.1],[839.6,-202.1,4,70.1]]){
    const [x,y,n,a]=args;
    stripe(x,y,n,12.51,2.834,a,4.61,y!==-241.2&&y!==-232.4&&y!==-262.6);
  }
  if(Y>=2002){
    stripe(816.5,-191.2,11,12.55,2.853,69.8,4.591,true);
    stripe(834,-172,10,12.53,2.831,71.1,4.57,true);
  }
}


const islands=[];
for(const segment of ['north','south','ramp']){
  for(const [x,y,deg,l] of sections[segment].piers){
    if(x>688&&x<828&&y> -327)islands.push([x,y,deg,l+1.351,2.39]);
  }
}
islands.push([804.8,-254.84,69.83,5.94,2.44],[825.12,-240.36,69.27,6.23,2.36],
  [830.41,-217.45,70,10.21,2.11],[836.73,-200.61,70,10.21,1.92],
  [753.31,-296.28,59,4.77,2.315],[818.52,-195.74,70,9.061,2.439]);
function relative(x,y,u,v,d){
  const a=rad*d;
  return [(x-u)*Math.cos(a)+(y-v)*Math.sin(a),(y-v)*Math.cos(a)-(x-u)*Math.sin(a)];
}
function clear(x,y){
  for(const [u,v,d,w,h] of islands){
    const [t,r]=relative(x,y,u,v,d);
    if(Math.abs(t)<w*.5+2.56&&Math.abs(r)<h*.5+1.117)return false;
  }
  for(const [u,v,d,w] of stops){
    const [t,r]=relative(x,y,u,v,d);
    if(Math.abs(t)<w*.5+3.47&&Math.abs(r)<3.61)return false;
  }
  return !posts.some(([u,v])=>Math.hypot(x-u,y-v)<2.437);
}
const entrances=[
  [744.63,-346.55,4.81],[783.43,-342.11,3.98],[815.62,-349.5,-17.3],
  [803.82,-362.35,-17.3],[760,-365.09,162],[696.27,-344.32,162],
  [677.19,-329.6,60.34],[690.1,-313.12,54.9],[738.94,-302.3,183.12],
  [789.69,-296.96,11.3],[806.24,-294.93,191.3],[808.43,-313.68,10],
  [773.92,-274.45,12.48],[807.11,-267.21,194.7],[800.59,-248.75,13.18],[806.45,-232.18,193.53],
  [832.13,-226.45,14],[809.07,-214.75,194],[832.61,-208.67,14.3],[820.8,-194.82,13.62]
];

export function riverside(Y,weather,{L,A,H,P,T}){
  if(Y<1996)return;
  const extension=Y>=2002,flood=Y===2007&&weather==='flood';
  A('asphalt',extension?later:initial);
  for(const p of waiting)A('parking',p);
  H(799.5,-242.54,814.23,-239.44,1.01);
  H(815.86,-239.16,826.91,-236.58,1.076);
  H(812.22,-255.67,817.58,-254.45,.731);
  H(836.46,-253.17,837.94,-266.55,1.231);
  H(844.09,-287.36,836.83,-300.32,1.266);
  H(832.92,-300.21,831.17,-318.26,.971);
  H(846.53,-232.77,852.77,-215.91,1.242);
  H(854.89,-205.35,860.76,-184.58,1.107);
  for(let j=0;j<8;j++)P('RiverPost',809.16+j*1.55,-255.58+j*.336,.2);
  for(let j=0;j<4;j++)P('RiverPost',832.22+j*1.614,-251.07+j*.373,.2);
  P('RiverMast',834.03,-249.89,.232);
  P('RiverMast',774.36,-361.43,-.311);
  P('TenLimit',813.87,-239.59,1.713);
  if(Y<2015)P('ShelterBoard',837.71,-249.51,1.415);
  // Existing drive through the centre and the short flat entry onto
  // the slip. Preserve the measured island in the fork of the drive.
  L('service',5.928,[826.17,-354.47,827.58,-349.77,823.411,-328.17,818.51,-324.61,809.97,-324.1]);
  L('service',6.74,[845.5,-241,835.85,-242.57,829.1,-244.77,825.12,-250.61]);
  L('walk',1.77,[682.7,-310.58,705.51,-297.53,730.42,-295.29,748.52,-294.35,751.31,-294.93]);
  L('walk',1.48,[782.54,-366.42,803.44,-373.03,807.39,-374.35,812.75,-378.52]);
  L('walk',1.82,[810.07,-318.33,814.68,-299.83,821.52,-279.66,828.7,-254.58,
    829.19,-248.33,822.38,-239.36,825.24,-231.1,831.65,-214.04,838.13,-196.81]);
  if(extension)L('walk',1.61,[838.13,-196.81,848.71,-167.45]);
  A('garden',[810.71,-329.29,819.31,-330.05,823.62,-336.12,824.58,-343.81,819.89,-342.24,803.29,-336.88,796.93,-333.39,797.86,-330.81]);
  H(799.3,-332.01,817.19,-332.79,1.175);
  H(818.39,-333.03,821.66,-340.41,1.287);
  for(const [x,y,start=1996] of posts){
    if(start>Y)continue;
    const under=y< -274&&y> -338&&x<844;
    P('RiverLamp',x,y,(y< -342?-17:17)*rad,under&&x>788?.896:1);
  }
  if(Y>=1997&&Y<2015){
    P('Flagpole',835.77,-247.92);
    P('Flagpole',837.911,-248.145);
  }
  // The barrier is visible after closure. T09 also records temporary
  // uses. No detailed as-built survey of the approved yard was found.
  if(Y>=2015){
    for(let j=0;j<3;j++)P('RiverBlock',835.4+j*1.224,-240.955-j*2.761,-65.6*rad);
    return;
  }
  if(flood)return;
  if(Y>=2008)P(Y<2014?'Goldline':'LoddonBus',824.02,-248.08,194.47*rad);
  bays(Y,(u,v,n,dx,dy,a)=>{
    for(let j=0;j<n;j++){
      const x=u+(j+.5)*dx,y=v+(j+.5)*dy;
      const key=Math.round(179.7*x+241.63*y);
      if(Math.abs(key*1121)%103>33||!clear(x,y))continue;
      const kind=Y<2002?'Estate':Y<=2008&&key%2===0?'Tourer':'Car';
      P(kind+'Detail',x,y,a+(key%3===0?Math.PI:0),1,null,parkColours[Math.abs(key)%parkColours.length]);
    }
  });
}

export function paintPark(c,Y,detail,plan,{local,outline,rect,disk,path}){
  c.save();
  c.beginPath();
  path(c,Y<2002?initial:later,true);
  c.clip();
  const ink=Y>=2021?'#bebcb0':Y>=2015?'#cbc6b9':'#e4dfce';
  const faded=Y>=2015?'#c6b684':'#e1c469';
  if(detail){
    c.lineCap='butt';
    bays(Y,(x,y,count,u,v,a,l)=>{
      const r=Math.cos(a)*l*.5,s=Math.sin(a)*l*.5;
      const line=[x-r,y-s,x+r,y+s];
      for(let j=0;j<=count;j++){
        outline(c,line,.093,ink);
        line[0]+=u;line[1]+=v;line[2]+=u;line[3]+=v;
      }
      outline(c,[x-r,y-s,x-r+u*count,y-s+v*count],.057,ink);
    });
    for(const [x,y,heading] of entrances){
      local(c,x,y,heading*rad);
      rect(c,-.064,0,2.024,.141,ink);
      for(const t of [1,-1])outline(c,[.196,t*.407,1.214,0,.077,-t*.418],.137,ink);
      c.restore();
    }
    // Readable from the driver's direction, as on V95 sheet 2.
    for(const [x,y,angle] of [[816.02,-323.94,96],[825.24,-336.617,11]]){
      local(c,x,y,angle*rad);
      c.scale(1,-1.87);
      c.textAlign='center';c.font='bold 1.04px sans-serif';c.fillStyle=ink;
      c.fillText('BUSES',0,-.305,2.905);
      c.fillText('ONLY',0,.913,2.808);
      c.restore();
    }
    outline(c,[679,-324,690.04,-309.06,697.73,-306.32,706.42,-305.96],.124,ink,[2.13,2.43]);
    outline(c,[664.6,-337.98,670.55,-334.22,679.93,-320.55,690.3,-306.47,698.12,-302.05,716.82,-300.71],.208,faded);
    outline(c,[664.56,-337.61,670.44,-333.68,679.54,-320.48,689.93,-306.27,698.11,-301.71,716.79,-300.352],.14,faded);
  }
  c.lineCap='round';
  for(const [x,y,a,w,d] of islands){
    local(c,x,y,a*rad);
    const p=[(d-w)*.5,0,(w-d)*.5,0];
    outline(c,p,d+.298,'#797565');outline(c,p,d,'#ccc6b4');
    outline(c,p,d-.244,'#b2a896');
    c.restore();
  }
  for(const p of waiting){
    c.beginPath();path(c,p,true);
    c.fillStyle='#c7bda7';c.fill();
    outline(c,[...p,p[0],p[1]],.173,'#a39b87');
  }
  if(plan||detail){
    for(const [x,y,from=1996] of posts)if(Y>=from)disk(c,x,y,.19,'#943e34');
    if(Y<2015)for(const [x,y,a,w] of stops){
      local(c,x,y,a*rad);
      rect(c,0,0,w+.41,2.39,'#c1b69d');
      c.restore();
    }
  }
  c.restore();
}
