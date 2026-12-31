// The Moor, the works and Mortimers’ Meadow. National Grid offsets.
// T21 is evidence of changing water *states*. Only M14 and M22 provide
// traceable later shorelines. Keep the temporary water separate from both.
import {inside,intersects} from './planting.js';
import {distance} from './northlake.js';
import {rng,mix,clamp,RAD} from './geo.js';

const marsh=[930,2,958,106,998,229,1019,270,1098,337,1143,367,1161,373,1182,349,
  1184,286,1164,243,1125,206,1118,175,1098,193,1073,159,983,-1,930,2];
const pond=[1007,167,1018,163,1024,171,1037,174,1046,187,1050,202,1060,214,1057,231,
  1062,241,1075,256,1071,266,1056,261,1047,255,1041,244,1039,232,1046,228,1042,220,
  1035,217,1029,203,1018,197,1005,181,1007,167];
const longer=[910,-37,919,-41,936,-33,959,-5,976,17,985,46,1009,76,1025,115,
  1037,117,1054,160,1093,181,1114,183,1116,199,1153,239,1134,248,1141,282,1116,288,
  1109,312,1072,312,1056,308,1027,263,1011,224,996,189,995,140,984,114,994,95,956,44,
  925,4,922,-12,910,-37];
// 1967–68 revision. The broad east pit narrows into two lobes at the
// south end. Leave the neck of high ground and the four main islets.
const cuts=[
  [[1297,351,1316,343,1304,311,1298,257,1303,231,1289,212,1315,201,1322,187,
    1345,175,1351,152,1341,133,1335,109,1328,96,1318,95,1311,123,1295,119,1241,191,
    1277,272,1290,269,1293,309,1297,351],
    [1274,161,1284,156,1281,150,1270,159,1274,161],
    [1293,171,1298,174,1302,168,1297,162,1293,171]],
  [[1338,112,1344,127,1364,125,1382,143,1398,182,1382,173,1402,225,1384,226,1378,237,
    1380,247,1367,247,1377,272,1401,279,1410,288,1394,300,1438,342,1452,359,1460,391,
    1431,395,1430,441,1444,484,1460,519,1482,527,1506,519,1520,499,1567,484,1588,477,
    1581,451,1571,423,1556,408,1527,371,1497,354,1483,356,1474,327,1460,306,1435,282,
    1419,281,1402,242,1412,232,1405,210,1420,190,1412,167,1425,149,1413,124,1397,98,
    1379,87,1338,112],
    [1480,461,1485,466,1488,461,1487,457,1481,457,1480,461],
    [1498,403,1503,422,1519,426,1506,419,1503,404,1498,403]],
  [[1339,108,1363,94,1386,111,1392,125,1406,145,1401,161,1410,162,1415,181,1409,191,1407,200,
    1418,223,1433,219,1450,194,1438,156,1433,127,1398,85,1379,57,1339,108],
    [1425,215,1436,205,1431,198,1427,201,1425,215]]
];
const pool=2.475;
function grade(z,e,n,outline,h,margin,holes=[]){
  const within=inside(e,n,outline);
  if(within){
    for(const island of holes)if(inside(e,n,island))return h+Math.min(.62,distance(e,n,island)*.203);
    return h;
  }
  const d=distance(e,n,outline);
  return d>margin?z:mix(h+Math.min(.42,d*.119),z,clamp((d-1.5)/(margin-1.5)));
}
export function valleyGrade(e,n,z,y,weather){
  if(y>=1995&&e>885&&e<1037&&n> -114&&n<19){
    // D61. Grade only the approach embankments. The public path
    // and three watercourses continue in the low ground between.
    const a=(e-991.42)*.477159+(n+45.5)*.878817,b=(n+45.5)*.477159-(e-991.42)*.878817;
    const join=clamp((a<0?-a-32.6:a-29.2)*.158)*clamp((52-Math.abs(a))*.149);
    z=mix(z,7.756-.00664*a-.0000765*a*a,join*clamp((10.4-Math.abs(b-.73))*.302));
    const u=-(e-911.15)*.622387+(n+70.8)*.78271,v=-(n+70.8)*.622387-(e-911.15)*.78271;
    if(Math.abs(v)<4.02){
      const edge=clamp((4.02-Math.abs(v))*.41);
      z=mix(z,2.738,edge*clamp((-u-13.52)*.342)*clamp((22+u)*.378));
      z=mix(z,3.17,edge*clamp((u-9.33)*.5)*clamp((18-u)*.431));
    }
  }
  if(y>=1947&&y<=1959&&e>986&&e<1097&&n>148&&n<287)
    return grade(z,e,n,pond,y===1959&&weather==='dry'?pool-.444:pool,15);
  if(y>=1967&&y<1979){
    if(e>1225&&e<1606&&n>40&&n<546){
      for(const [p,...islands] of cuts){
        if(inside(e,n,p))return grade(z,e,n,p,2.54,13,islands);
      }
      for(const [p] of cuts)z=grade(z,e,n,p,2.54,13);
    }
    if(y>=1968&&e>893&&e<1172&&n> -61&&n<328){
      z=grade(z,e,n,y<1974?pond:longer,y<1974?pool:2.81,12);
    }
  }
  if(y>=1995&&e>1480&&e<1532&&n>22&&n<61){
    // Close the deck to each path without filling in the river.
    const x=(e-1504.86)*.93095-(n-41.46)*.3651,v=(n-41.46)*.93095+(e-1504.86)*.3651;
    const w=clamp((5.4-Math.abs(v))*.26)*clamp((Math.abs(x)-13)*.375)*clamp((25-Math.abs(x))*.14);
    z=mix(z,x>0?3.122:3.41,w);
  }
  return z;
}

function decorateEdge(p,P,T,seed,spacing,level,trees=0,shadeWest=false){
  const r=rng(seed);
  for(let j=2;j<p.length;j+=2){
    const x=p[j-2],y=p[j-1],dx=p[j]-x,dy=p[j+1]-y,len=Math.hypot(dx,dy);
    if(len<.01)continue;
    const angle=Math.atan2(dy,dx);
    for(let i=0;i<len;i+=spacing){
      const u=(Math.min(len-.01,i+r()*spacing))/len,a=x+dx*u,b=y+dy*u;
      if(r()<.52)P('LakeReeds',a,b,angle,.76+r()*.54,level);
      if(trees){
        for(let k=0;k<trees;k++){
          const side=r()<.5?-1:1,gap=side*(2+r()*24);
          const e=a+gap*dy/len,n=b-gap*dx/len;
          const h=4+r()*12;
          if(shadeWest&&e<.49*n+1245)continue;
          T(e,n,h,h*(.28+r()*.14),Math.floor(r()*287564));
        }
      }
    }
  }
}

function waterbirds(year,weather,{P}){
  if(year===1947||year===1968){
    // T21 reports 50 in March 1947. Keep the smaller 1968 sighting
    // separate. These are sample groupings, not positions from a count.
    const r=rng(1947);
    for(let i=0;i<(year===1947?50:6);i++){
      const a=i*2.4,u=Math.sqrt(i)*1.11;
      P(i%2?'TealDrake':'TealDuck',1035.48+Math.sin(a)*u*.84+.78*Math.cos(a)*u,
        200+Math.cos(a)*u*1.74,.24+r()*1.22,.96+r()*.082,pool+.022);
    }
  }
  if(year===1959&&weather!=='dry'){
    P('GreatCrestedGrebe',1045.32,224.11,-.318,1,pool+.022);
    P('GreatCrestedGrebe',1047.11,223.88,2.61,.978,pool+.022);
    P('ReedNest',1046.68,226.44,-.35,1,pool+.014);
  }
}
function gravel(year,weather,args){
  const {A,T,P,areas}=args;
  if(year>=1932&&year<1979)A('reed',marsh);
  if(year>=1947&&year<=1959||year>=1968&&year<1974){
    const dry=year===1959&&weather==='dry';
    A(dry?'earth':'wet',pond);
    decorateEdge(pond,P,null,203,2.57,null);
    const r=rng(192553);
    for(let i=0;i<39;i++){
      const x=1044.68+r()*6.51,y=226.91+r()*3.77;
      if(x<1047.81&&y<228)continue;
      P('LakeReeds',x,y,r()*6.28,.48+r()*.75);
    }
    if(dry)for(let i=0;i<110;i++){
      const x=1005+r()*70,y=165+r()*100;
      if(inside(x,y,pond))P('GrassTuft',x,y,r()*6.28,.32+r()*.41);
    }
    waterbirds(year,weather,args);
  }
  if(year>=1967&&year<1979){
    for(const [i,[p,...islands]] of cuts.entries()){
      A('lake',p,...islands);
      decorateEdge(p,P,null,1967+i,6.6,null);
      for(const q of islands)A('rough',q);
    }
    if(year>=1974){
      A('lake',longer);
      decorateEdge(longer,P,null,1974,3.5,null);
    }
    A('sand',[1276,413,1314,370,1362,343,1413,368,1385,412,1358,440,1300,419]);
    A('earth',[1320,281,1339,319,1375,294,1346,260]);
  }
  // M22 outlines are only used in the later park. Trees are an
  // illustrative screen after T21. The west bank of Redwood is open.
  for(const {k,p} of areas)if(k==='lake'){
    if(p[0]===921)decorateEdge(p,P,T,197611,4,null,4);
    if(p[0]===1500.7)decorateEdge(p,P,T,198617,3.6,null,5,true);
  }
}


function farm(year,{P,A,L,boundary}){
  // Preserve the slant from the old lane into the farm and leave the
  // working yards free. M01 plots hedge trees farther south and east.
  if(year<1979){
    boundary([980,1,1034,87,1080,166,1098,193,1118,175,1173,131],1.09,'Hedge',.124);
    boundary([925,15,957,115,998,234,1019,266,1095,338,1146,366,1165,374],1.11,'Hedge',.21);
    if(year<1967){
      boundary([1173,131,1205,173,1272,268,1281,403],1.14,'Hedge',.22);
      boundary([1281,404,1351,392,1394,374,1452,339,1516,276,1585,227],1.15,'Hedge',.23);
      boundary([1270,273,1372,324,1397,353],1.16,'Hedge',.17);
      boundary([1316,481,1358,463,1412,406,1451,346],1.11,'Hedge',.09);
    }
    if(year<1970){
      L('track',3.41,[1149,484,1178,492,1218,499,1240,493,1253,483,1261,468]);
      A('yard',[1237,473,1265,489,1310,466,1318,417,1277,416,1264,430]);
      if(year>=1871){
        L('track',3.14,[1251,480,1268,459,1288,446,1289,432]);
        if(year<1964)P('Cart',1271,447,.16,1);
        boundary([1241,470,1264,431,1277,414,1316,415,1319,434],1.17,'Fence',0);
        boundary([1255,487,1264,491,1295,493,1312,473],1.41,'Hedge',.14);
        boundary([1264,484,1273,461,1283,458],.94,'Fence',0);
      }
    }
    if(year>=1967){
      L('track',4.12,[1146,480,1180,493,1220,499,1234,478,1265,420,1284,402,1304,362,1319,358]);
      L('track',3.71,[1197,493,1264,510,1334,502,1380,506,1417,554]);
      A('gravel',[1281,410,1294,385,1324,386,1351,405,1317,414]);
      if(year>=1970)A('earth',[1243,472,1257,483,1294,489,1337,463,1353,435,1330,404,1284,398]);
    }
  }
}

// 2022 visitor plan. Grazing symbols give neither herd size nor
// locations. M22 supplies paths, gates and the position of a bench.
function pathscape(year,weather,{A,L,P,T,H,lines}){
  const flooded=year===2007&&weather==='flood';
  if(year<1979)return;
  if(year<1995)L('path',1.52,[1132,140,1111,169,1152,219,1190,264,1247,313]);
  if(year>=1995){
    for(const [x,y,a] of [[1352.2,214.6,24],[1479,89.9,41],[1185,183.7,-8],[1255.9,356.7,-19]]){
      P('MeadowGate',x,y,a*RAD);
      const dx=Math.cos(a*RAD),dy=Math.sin(a*RAD);
      for(const s of [-1,1])H(x+s*1.46*dx,y+s*1.46*dy,x+s*7.7*dx,y+s*7.7*dy,1.09,'FieldRail');
    }
    // J40. A white cab on the skyline in February 2014. Keep the
    // opposite lane clear. No continuous traffic or actual registration.
    if(year===2014)P('Flatbed',989.59,-45.04,61.5*RAD,1,7.764);
    else if(year>=2001)P('Car',995.19,-34.86,61.5*RAD,1,7.691,'#617882');
    else P('Estate',995.19,-34.86,61.5*RAD,1,7.691,'#434954');
    L('path',1.623,[919.3,-85.9,922.51,-84.73,921.03,-83.23]);
    L('path',1.48,[902.85,-60.1,903.97,-61.81]);
    P('PlankWalk',990.25,-73.75,-.366,1,2.537);
    // V09 is an example from elsewhere in the park. OSM gives a
    // backrest and the direction at this location near White Swan Lake.
    P('ViewBench',1562,38.1,127*RAD);
    for(const [x,y] of [[1484,55],[1482,47],[1482,44],[1487,40],[1526,39],[1528,36],[1523,31],[1518,31]]){
      const r=rng(Math.round(x*768+y));
      for(let j=0;j<14;j++){
        const h=1.6+r()*2.48;
        T(x+r()*5-2.5,y+r()*4-2,h,h*.6,Math.floor(r()*12788));
      }
    }
    for(const [x,y] of [[1496,37],[1494,35],[1494,40],[1496,39],[1511,30],[1492,51],[1500,57],[1522,61],[1521,59]]){
      for(let j=0;j<6;j++){
        const r=rng(x*15+y*7542+j*755631);
        P('LakeReeds',x+r()*2.7-1.3,y+r()*2.7-1.3,r()*6.28,.78+r()*.434);
      }
    }
  }
  // P06, P07 and V04 show tussocks with a line of trees behind.
  const r=rng(70502);
  const meadow=[1043,-28,1083,28,1284,114,1330,176,1405,166,1458,104,1466,28,1398,-46,
    1338,-71,1283,-109,1181,-75,1043,-28];
  A('pasture',meadow);
  const paths=lines.filter(l=>l.k==='path'&&l.p[0]>956&&l.p[0]<1650);
  for(let i=0;i<424;i++){
    const x=1040+r()*447,y=r()*286-110,a=r()*6.28,s=.564+r()*.974;
    if(inside(x,y,meadow)&&!paths.some(l=>intersects(x,y,l.p,1.41)))P('GrassTuft',x,y,a,s);
  }
  if(year>=2022&&!flooded){
    for(const [x,y,a] of [[1454,90,41],[1459,92,62],[1463,96,79],[1449,95,-105],[1443,93,116]]){
      P('GrazingCow',x,y,a*RAD,.95+r()*.105);
    }
  }
}

export function meadows(year,weather,args){
  if(year>=1871&&year<1973)stud(year,args);
  farm(year,args);
  gravel(year,weather,args);
  pathscape(year,weather,args);
}

// Keep the low shore around a working pit open. Pylons, the later
// hedgerows and the bridge approaches interrupt the broad green strip.
export function obstructsPath({x,y,h},year){
  if(year>=1871&&year<1973&&x>1120&&x<1300&&y> -456&&y< -230){
    const u=(x-1244)*.8251+(y+356.4)*.565,v=(y+356.4)*.8251-(x-1244)*.565;
    if(u> -71&&u<16&&v> -61&&v<8||year>=1950&&u> -71&&u< -30&&v>0&&v<92)return true;
    if(x>1257&&x<1287&&y> -354&&y< -322)return true;
  }
  if(year>=1995&&x>883&&x<1038&&y> -113&&y<8){
    const a=(x-991.42)*.477159+(y+45.5)*.878817,b=(y+45.5)*.477159-(x-991.42)*.878817;
    if(Math.abs(a)<50&&Math.abs(b-.75)<6.91+h*.237)return true;
    const u=-(x-911.15)*.622387+(y+70.8)*.78271,v=-(y+70.8)*.622387-(x-911.15)*.78271;
    if(Math.abs(u)<23&&Math.abs(v)<3.95+h*.223)return true;
    if(Math.hypot(x-990.25,y+73.75)<4.33+h*.239)return true;
  }
  if(x<906||x>1700||y< -175||y>815)return false;
  if(x<1185&&y<375&&year<1979&&inside(x,y,marsh))return true;
  if(year>=1967&&year<1979&&x>1240&&x<1428&&y>336&&y<601&&
      (y<439||Math.abs(x-1364-.1854*(y-402))<9))return true;
  if(year>=1995){
    const u=(x-1504.86)*.93095-(y-41.46)*.3651,v=(y-41.46)*.93095+(x-1504.86)*.3651;
    if(Math.abs(u)<25&&Math.abs(v)<(h>3.4?6:2))return true;
    // V01 has an unobstructed approach. Retain the canopy on either
    // side of the trail while leaving space to sight along the decking.
    if(u>18&&u<59&&Math.abs(v)<7.74&&h>u*.244)return true;
    if(Math.abs(u)<26&&v<0&&v> -25&&h>2.58)return true;
    if(x>1420&&x<1485&&y>66&&y<119&&h>3.2)return true;
  }
  return false;
}


// M01, M02, M05, M18, V16 and V18. The farm lane crosses below the
// railway. Keep the two rows on the earlier plan but use the aerial for
// the 1950 yard. A plan accompanying a sale can reuse an older survey.
function stud(year,{L,A,T,P,boundary,row}){
  const m=(u,v)=>[1244+.82513*u-.56497*v,-356.4+.56497*u+.82513*v];
  const local=(...p)=>p.flatMap(q=>m(...q));
  A('pasture',local([-67,-62],[-68,136],[25,144],[20,-51],[-17,-63]));
  A('yard',local([-64,-49],[-64,1],[-39,3],[-22,-6],[11,-8],[13,-55],[-34,-58]));
  A('garden',local([-32,3],[-32,24],[12,25],[13,-8],[-25,-9]));
  L('track',3.21,[1177,-712,1178.9,-645,1187.5,-610.8,1192.8,-592.2,1194.5,-580.5,1193.7,-490,1198.1,-473,
    1209.4,-447,1228.2,-422.8,...local([-49,-42],[-50,5],[-49,52],[-49,111])]);
  L('track',2.8,local([-49.6,-6],[-26,-1.7],[-11,-4]));
  boundary(local([-64,-49],[-66,4],[-68,40],[-71,131]),1.21,'Hedge',.18);
  boundary(local([-39,-53],[-33,-57],[15,-58],[16,26],[12,144]),1.12,'Hedge',.073);
  boundary(local([-49,3],[-39,18],[-31,24],[12,25]),1.12,'Fence',0);
  boundary([1187,-573,1187,-490,1190,-474,1198,-456,1218,-429],1.06,'Hedge',.28);
  boundary([1200,-574,1200,-500,1205,-476,1216,-451,1232,-428],1.12,'Hedge',.16);
  boundary([1201,-546,1251,-545,1336,-492,1442,-481],1.1,'Hedge',.16);
  boundary([1217,-646,1218,-697,1245,-752],1.16,'Hedge',.22);
  for(const [x,y] of [[1183,-569],[1203,-552],[1186,-537],[1185,-511],[1212,-453],[1243,-349],[1267,-421]]){
    T(x,y,11,4.82,x*731+y);
  }
  if(year<1950){
    for(let h=0;h<3;h++)for(let k=0;k<3;k++){
      const [x,y]=m(-29+h*8,6+k*6.91);
      T(x,y,3.91,2.36,4011+h*311+k,0);
    }
  }else{
    A('gravel',local([-20,104],[17,99],[19,129],[-22,134]));
    boundary(local([-64,34],[-48,35]),.98,'Fence',0);
    boundary(local([-64,57],[-48,58]),.98,'Fence',0);
    boundary(local([-64,96],[-48,95]),.98,'Fence',0);
  }
  if(year>=1939){
    for(const [x,y,a] of [[1271.5,-344.1,2.12],[1277,-343,-1.05],[1281.6,-337.9,.17],[1285,-322,.84]]){
      P('BayHorse',x,y,a,.957+.039*(x%3));
    }
  }
  if(year>=1959){
    row(1217.3,-479.4,0,0,1,-17.1,16.1,6.12,'low',5.62);
    row(1224.4,-473.1,0,0,1,-17.1,5.7,10.41,'low',5.23);
    row(1213.3,-491.7,0,0,1,-17,6.5,3.22,'shed',2.71);
    L('track',2.33,[1193.8,-474.5,1202,-477,1209,-479]);
  }
}
