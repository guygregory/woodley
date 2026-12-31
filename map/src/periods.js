// Local changes missing from a present-day base map. See models/evidence.md
// for sheet IDs, interpretation dates and limits. All measurements in metres.
import {farmCountry} from './county.js';
import {valley} from './crossings.js';
import {RAD,hash,rng} from './geo.js';

function oval(x,y,w,h,rot=0){
  const points=[];
  for(let i=0;i<=48;i++){
    const u=w*.5*Math.cos(i*Math.PI/24),v=h*.5*Math.sin(i*Math.PI/24);
    points.push(x+Math.cos(rot)*u-Math.sin(rot)*v,y+Math.cos(rot)*v+Math.sin(rot)*u);
  }
  return points;
}

export function interpret({year:Y,weather,ground},{addLine:L,addArea:A,hedge:H,prop:P,tree:T,home}){
  const random=rng(292);
  const row=(x,y,stepX,stepY,count,angle=0,w=8,d=7,ty='home',z=6.7)=> {
    for(let i=0;i<count;i++)home([x+i*stepX,y+i*stepY,w,d,angle*RAD,z+random()*.81,0,ty,4.7]);
  };
  function boundary(p,tall=1.25,kind='Hedge',density=.046){
    for(let i=2;i<p.length;i+=2){
      const x=p[i-2],y=p[i-1],dx=p[i]-x,dy=p[i+1]-y;
      const parts=Math.ceil(Math.hypot(dx,dy)/11);
      for(let j=0;j<parts;j++){
        const a=x+dx*j/parts,b=y+dy*j/parts;
        H(a,b,x+dx*(j+1)/parts,y+dy*(j+1)/parts,tall,kind);
        if(random()<density){
          const h=4+random()*9;
          T(a,b,h,h*(.26+.11*random()),Math.floor(random()*193992));
        }
      }
    }
  }
  function grove(x,y,w,h,count,seed){
    const v=rng(seed);
    for(let i=0;i<count;i++){
      const a=2*Math.PI*v(),t=Math.sqrt(v()),size=6+v()*13;
      T(x+Math.cos(a)*t*w,y+Math.sin(a)*t*h,size,size*(.26+.14*v()),seed*771+73*i);
    }
  }
  function part(k,l,b,r,t){A(k,[l,b,r,b,r,t,l,t]);}

  farmCountry(Y,{line:L,area:A,tree:T,boundary,row,grove});
  if(Y<1965){
    if(Y>=1939){
      boundary([662,902,740,897,842,903,907,823,970,778],1.3,'Hedge',.22);
      boundary([648,585,719,579,733,672,815,655,917,648],1.36,'Hedge',.12);
    }
    if(Y>=1950)boundary([352,646,448,646,521,583,610,574],1.15,'Hedge',.24);
    boundary([97,892,185,895,276,923,365,962,512,999,548,1079],1.23,'Hedge',.3);
    boundary([548,1052,633,1046,671,1052],1.21,'Hedge',.14);
    boundary([191,1006,295,1009,304,1159,245,1257,165,1239],1.17,'Hedge',.3);
    boundary([302,1159,485,1215,484,1297],1.34,'Hedge',.16);
    boundary([116,815,239,726,262,685,344,631,339,544],1.61,'Hedge',.4);
    grove(70,657,111,168,228,56);
    grove(-165,513,161,373,183,257);
    grove(120,285,90,342,199,185);
    grove(274,-110,161,98,130,181);
    if(Y<1871)L('track',2.5,[341,637,398,705,433,754,456,818,494,878,550,948,594,987,655,1007]);
  }
  if(Y<1932){
    row(165,1318,13,5,3,-4,8,7,'home',5.67);
    boundary([697,-10,744,-19,796,-53],1.1,'Hedge',.07);
  }
  // School. The west approach, courts and playing field precede the later
  // primary school. The boundary to the north changes after Addington moves.
  if(Y>=1939){
    A('school',[729,800,822,810,891,820,939,780,926,679,767,677,729,679]);
    // M10 and M13 show a playing field, without a permanent pitch.
    A('turf',[729,754,836,753,853,774,919,765,909,675,815,669,771,660,732,678]);
    A('yard',[730,800,839,805,845,759,810,757,742,756,730,756]);
    if(Y<2019)L('walk',3.2,[734,800,733,753,755,748,789,747,809,751,826,757,825,795]);
    L('service',4.3,[662,798,744,799,789,801,853,805]);
    A('pave',[738,799,780,800,786,805,804,804,813,800,830,801,819,795,740,790]);
    A('court',[762,769,778,769,778,791,762,790]);
    A('court',[789,769,805,769,805,791,789,791]);
    boundary([729,795,729,748,728,678,766,677,819,677,926,679],1.25,'Fence',.055);
    boundary([660,804,707,804,733,805,782,807],1.4,'Hedge',.22);
    boundary([692,793,731,793],1.6,'Hedge',.32);
    boundary([731,789,731,774],1.4,'Fence',.13);
    if(Y>=1959&&Y<2012){
      A('yard',[836,813,863,818,873,810,872,783,836,779]);
      L('walk',2.4,[824,796,833,799,868,798,863,795]);
      L('service',3.2,[853,805,852,790,830,786]);
      boundary([791,807,840,814,856,818,890,820,901,817,920,800,939,779,926,679],1.63,'Fence',.057);
      if(Y>=1967)T(798.5,824.5,11.4,3.83,728);
      for(let j=0;j<3;j++)row(779+j*17,682.7,0,0,1,1,8.8,3.26,'shed',2.11);
      row(762,676.5,0,0,1,1,8.9,2.85,'shed',2.18);
      if(Y>=1967)row(751,682.2,0,0,1,1,9.63,7.36,'shed',2.51);
    }
    if(Y>=1974&&Y<2012){
      part('yard',735,812,866,857);
      L('service',4,[741,802,746,826,827,827,838,808]);
      boundary([731,808,731,862,875,863,875,823],1.36,'Fence',.17);
    }
    if(Y>=2012){
      part('yard',827,762,846,794);
      if(Y>=2014){
        boundary([786,806,848,808,848,765,868,758,925,759],1.5,'Fence',.12);
        boundary([869,758,869,752,913,754,921,756],1.65,'Hedge',.07);
      }
      if(Y>=2019){
        // S02 and S44. Play areas are on grass beyond the edge of the hard yard.
        A('play',[730,742,776,742.3,782,749,815,749.5,819,745,838,745,841,793,816,794,813,765,761,763,753,780,731,777]);
        P('PlayFenceEast',795.9,742.4,1.1*RAD);
        if(Y>=2025){
          P('PlayFenceWest',769,735.1,1.1*RAD);
          for(const [x,y,a] of [[757,751.9,36],[785,751.8,43],[811,752.2,120]])P('PlanterBench',x,y,a*RAD);
        }
      }
    }
    if(Y>=1959&&Y<2019)for(let k=0;k<3;k++)P('Bench',752+k*17,751,.055,.96);
    if(Y>=1939&&Y<1967)grove(939,757,20,78,28,5412);
  }
  // Southern junction M08/M11. Northern reach M09/M12. The oval symbol is
  // represented only as a sunken rim, with no suggested purpose.
  if(Y>=1959&&Y<1965){
    A('rough',[729,218,761,226,799,205,832,191,841,145,823,111,821,82,791,48,767,43,741,78,731,137]);
  }
  if(Y>=1959&&Y<1974){
    // In 1965 access through the farm edge has changed. Preserve the
    // outbuilding strip by the sheet edge in both views (M08 and M11).
    if(Y<1965){
      L('track',3.13,[698,-18,714,-9,727,-5,735,-2]);
      boundary([705,-49,735,-28,744,-36,764,-27,762,-21,778,-4],1.15,'Hedge',.07);
      boundary([699,0,710,-33,712,-81,731,-94],1.27,'Hedge',.09);
      A('hay',[709,-52,735,-30,745,-36,765,-28,786,0,838,0,797,-54,760,-89,715,-101]);
      row(747,-11,0,0,1,40,4.64,3.1,'shed',2.35);
      row(809,-3,3.84,-.8,2,-13,3.71,6,'shed',2.35);
    }else{
      L('service',3.52,[703,-43,718,-35,734,-40]);
      boundary([704,-48,715,-53,720,-68,740,-100,751,-104],1.22,'Hedge',.12);
      boundary([716,-30,747,-2,754,0],1.1,'Hedge',.08);
    }
    // Norton Road, undulating ground, the oval and the two long sheds.
    L('track',4.05,[784,239,774,212,768,204,772,190,783,181,791,159]);
    A('sand',[746,207,753,216,773,211,778,193,804,178,791,148,756,162,768,186,744,193]);
    A('rough',oval(735,222.5,16.6,31.6,.01));
    A('earth',oval(735,222.5,10.2,23.4,.02));
    A('grass',oval(735,222.5,5.9,17.5,.02));
    boundary([718,248,727,210,720,187,706,165,708,130,717,84,730,47,728,33],1.31,'Hedge',.09);
    boundary([803,219,828,206,812,178,803,178,788,149,767,160],1.36,'Fence',.09);
    if(Y<1967){
      A('rough',[715,208,744,206,744,175,751,166,765,153,773,125,755,83,746,46,732,43,728,87,709,126]);
      L('track',2.6,[707,42,733,51,744,91,752,130,763,165]);
    }else{
      // M12 shows a west gap, a widening, two tree symbols, one east
      // cul-de-sac and lock-ups in facing rows. The western link comes later.
      A('grass',[711,178,754,158,766,107,775,82,767,29,724,8,714,77]);
      A('pave',[765,103,776,85,783,96,791,115,802,125,814,129,812,136,797,128,783,135]);
      A('grass',[772,101,778,97,787,115,781,118]);
      T(782.6,112.8,8.7,3.55,223);T(778.4,105.8,7.22,2.92,347);
      row(813,136,2.39,-1.18,8,-26.6,2.35,5.25,'shed',2.32);
      row(816,124,2.39,-1.18,7,153.4,2.35,5.25,'shed',2.32);
      row(779,199,3.48,-1.65,5,-25,3.43,6.55,'shed',2.48);
      row(789,214,6.22,-2.6,2,-23,6.45,7.1,'low',5.34);
      row(817,188,3.61,-1.87,2,-27,3.86,10.88,'low',4.63);
      boundary([762,104,784,144,789,152,827,133],1.2,'Fence',.015);
      for(const [x,y,xx,yy] of [[802,75,833,65],[803,88,836,78],[803,106,841,92],[817,114,845,104]])
        boundary([x,y,xx,yy],1.16,'Hedge',.025);
    }
  }
  if(Y>=1956){
    A('yard',[550,485,588,491,599,479,593,442,569,438,554,443]);
    L('service',4.7,[565,503,558,486,554,456,561,440,584,439,597,446]);
    boundary([548,490,548,439,566,436],1.49,'Hedge',.23);
    if(Y>=2014)L('mini',2,[608,497,609,497]);
  }
  if(Y>=1932&&Y<1967)row(493,390,6,19,2,90,11,7);
  valley(Y,{line:L,area:A,boundary,row,grove,oval});
  if(Y>=1849){P('Signal',538,-328,-.19);P('Signal',748,-393,-.26);}
  if(Y>=1871&&Y<1974)L('track',2.8,[547,-445,554,-429,561,-405,573,-386]);
  // The George. The cross-river view and the two courts of the inn use
  // the same rotation as the existing elevation and plan in B27 and B28.
  const inn=points=>{
    const pts=[];
    for(let i=0;i<points.length;i+=2){
      const x=points[i],y=points[i+1];
      pts.push(539.1+x*.85717+y*.51504,-441.5-x*.51504+y*.85717);
    }
    return pts;
  };
  A('yard',inn([-25,23,-26,13,-23,1,-16,-10,-6,-11,5,-7,6,2,0,15,-1,24,-21,26]));
  if(Y>=1959){
    L('walk',2.37,inn([-24,-13,-8,-13,6,-12,8,-8,9,5,12,25]));
    boundary(inn([-25,-11,-11,-11]),.89,'Fence',.04);
  }
  if(Y>=2007){
    A('pave',inn([-4,24,-4,7,4,2,10,2,11,20,11,27,3,27]));
    A('garden',inn([10,4,15,3,17,34,5,32,3,27,10,27]));
    if(Y>=2016)A('pave',inn([-12,-11,7,-11,8,-6,9,2,-8,4,-12,-1]));
    if(Y>=2019)boundary(inn([10,3,11,26,-1,27]),.89,'Fence',0);
    if(Y===2007&&weather==='flood')A('flood',inn([3.8,-10,6,-14,31,-15,32,38,8,32,3.7,26,3.6,20,4.12,9,5.2,4]));
  }
  if(Y>=1997)part('parking',657,-510,719,-483);
  if(Y>=1991&&Y<2015){
    A('parking',[663,-430,707,-422,746,-442,720,-497,640,-477]);
    L('service',5.3,[763,-553,744,-517,698,-482]);
  }
  if(Y>=1986)L('walk',2.8,[1126,-558,1147,-522,1132,-481,1147,-450]);
  if(Y>=1959&&Y<1967){
    A(weather==='dry'?'earth':'wet',[971,168,971,243,1011,288,1056,300,1078,247,1087,197,1057,152,1025,114,986,122]);
    if(weather!=='dry')A('lake',oval(1029,211,73,142,-.35));
  }
  if(Y<1967){
    A('reed',[928,23,963,156,987,264,1055,320,1188,417,1223,289,1135,252,1082,168,982,46]);
    grove(1046,72,67,35,25,71);
    grove(1343,172,75,143,36,78);
  }
  if(Y>=1979&&Y<1995)L('path',1.59,[884,-37,974,-10,1063,113,1140,235,1328,341,1423,556]);
  if(Y>=1987)grove(1465,574,28,108,29,4621);
  if(Y<1995)boundary([940,54,1020,49,1121,131,1226,243,1281,357,1305,490],1.09,'Hedge',.15);
  if(Y<1979)boundary([882,34,921,118,940,226,993,328,1012,370],1.29,'Hedge',.31);
  // Crockham Well is a locality. We do not assign a well or the
  // separate cottage names to a particular parcel. M01, M27, C35–36.
  if(Y<1967){
    boundary([109,1057,146,1048,183,1038,223,1013,216,967,201,948,134,928,97,923],1.17,'Hedge',.14);
    boundary([103,858,157,897,202,927,239,956],1.24,'Hedge',.12);
    grove(28,867,52,38,62,1734);
    grove(6,1021,57,164,213,611);
    if(Y>=1871){
      A('grass',[98,908,136,921,149,899,111,874]);
      boundary([95,906,137,923,150,895,111,874],1.04,'Hedge',.14);
      L('track',1.66,[90,881,100,886,110,891]);
      for(let i=0;i<3;i++)T(133+i*3,910-i*6,4.7,2.5,311+i*99);
    }
    if(Y>=1932){
      row(131,1049,-2.79,-11.85,7,-75,8.53,7.54,'home',7.4);
      for(let i=0;i<8;i++)boundary([125-i*2.71,1056-i*11.85,201-i*2.76,1038-i*11.3],1.08,'Hedge',.018);
      row(126,884,8,-6,2,-54,7.85,6.75,'home',6.13);
    }
  }
  // The precinct. Keep the two phases of shops and through route distinct.
  // Use the through street in the base data once, without a parallel lane.
  if(Y<1965){
    if(Y>=1932){
      row(158,1183,-1,-20,3,-79,8.81,7.31,'home',6.29);
      row(155,1123,-3,-19,4,-79,8.21,7.1,'home',6.41);
      for(let i=0;i<8;i++)boundary([145-i*2,1195-i*19,192-i*2,1187-i*19],1.06,'Hedge',.035);
    }
    boundary([139,1089,221,1087,225,1186,152,1204],1.26,'Hedge',.34);
    boundary([91,1127,122,1134,128,1213,94,1301],1.26,'Hedge',.14);
  }
  if(Y<1974){
    if(Y>=1959){
      // M19. The modern base already has the houses. Add the long gardens.
      for(let i=0;i<9;i++)boundary([242+11.4*i,1287+2.53*i,261+11.46*i,1226+2.68*i],1.24,'Hedge',.038);
      boundary([207,1282,233,1201,364,1239,337,1326],1.41,'Hedge',.19);
    }
    if(Y>=1965){
      L('service',5,[132,1237,176,1248,214,1261,195,1307]);
      A('yard',[126,1144,189,1159,197,1226,130,1213]);
    }
  }else{
    A('pave',[118,1307,143,1312,167,1247,183,1201,169,1151,128,1061,104,1058,123,1172]);
    A('parking',[35,1083,67,1059,94,1181,65,1282,47,1254]);
    if(Y<1987){
      // Pool and printing works on M21 sit south of the actual car park.
      A('parking',[210,1304,237,1308,250,1268,355,1294,363,1265,263,1241,228,1230,217,1267]);
      A('yard',[225,1222,263,1234,282,1189,244,1177,230,1199]);
      L('service',4.6,[206,1315,212,1284,216,1267,220,1263,231,1236,244,1190,257,1186]);
      boundary([224,1230,263,1240,288,1194,242,1177,225,1220],1.27,'Fence',.045);
      row(267,1222,1,0,1,-62,18.6,7.16,'shed',3.14);
    }else{
      A('pave',[213,1214,229,1222,267,1234,279,1196,244,1183,221,1190]);
      L('walk',2.46,[224,1244,230,1227,247,1225,254,1227]);
      P('Bench',259,1229,.3);
    }
    for(const y of [1078,1240,1290])for(let i=0;i<3;i++)P('Fence',130-(y>1240?13:4)+i*4,y,0,.49);
    if(Y>=2007)for(let i=0;i<7;i++)P('Bench',137-Math.abs(i-3)*4,1105+i*20,.8,.83);
    if(Y>=2020){
      A('garden',oval(131,1147,11,16,-.2));
      for(let i=0;i<4;i++)T(129+(i%2)*4,1143+Math.floor(i/2)*7,5.5,2.5,1237+i*203);
    }
  }
  if(Y>=1919){
    A('turf',[138,1329,332,1368,342,1487,257,1541,102,1457]);
    boundary([124,1326,210,1337,332,1362],1.28,'Hedge',.18);
    if(Y>=1932&&Y<1974)A('sport',[290,1385,305,1389,297,1418,282,1414]);
  }
  if(Y>=1956)L('service',4.19,[332,1346,342,1371]);
  if(Y>=2004){
    L('walk',4.87,[228,1331,228,1344]);
    A('yard',[194,1327,239,1331,245,1343,202,1344]);
  }
  // The 2007 observation is local to one weekend. The three flood patches
  // are teaching illustrations, never a delimited water or risk surface.
  if(Y===2007&&weather==='flood'){
    A('flood',[511,-469,553,-471,573,-438,672,-341,589,-318,551,-376,566,-410,543,-446,514,-449]);
    A('flood',[592,-360,641,-221,768,-202,846,-258,851,-339,778,-359,721,-357]);
    A('flood',[968,-42,1112,-71,1447,63,1552,184,1487,248,1402,262,1191,90,1025,18]);
    A('flood',[964,60,992,156,1035,223,1142,280,1135,208,1064,123]);
  }
}
