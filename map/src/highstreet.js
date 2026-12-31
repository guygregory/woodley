// M19–21 at a common scale. Frontage offsets match precinct.py. The
// number of parked cars and furniture finishes are teaching details.
const rad=Math.PI/180;
function block(x,y,angle){
  const a=angle*rad,c=Math.cos(a),s=Math.sin(a);
  return (u,v)=>[x+c*u-s*v,y+c*v+s*u];
}
// D32. The parking court in the middle of the precinct, opposite the
// arcade. Read individual bay dividers in metres from the grid ticks.
// Each pair runs from the outer kerb to the aisle. The two hatched
// strips divide different numbers of bays on each side.
export const accessRows=[
  {gap:3,parked:[0,4,6],lines:[
    [129.91,1232.09,130.48,1227.17],
    [132.78,1232.92,134.19,1228.21],
    [135.5,1233.71,136.91,1229.0],
    [138.06,1234.39,139.42,1229.68],
    [139.79,1234.81,140.99,1230.1],
    [142.24,1235.54,143.65,1230.78],
    [145.22,1236.37,146.53,1231.56],
    [147.73,1236.95,149.09,1232.29]
  ]},
  {gap:4,parked:[1,3,7],lines:[
    [131.74,1215.66,131.22,1220.89],
    [134.93,1216.6,133.46,1221.57],
    [137.75,1217.28,136.18,1222.3],
    [139.99,1217.91,138.48,1222.93],
    [142.09,1218.54,140.67,1223.56],
    [143.86,1219.16,142.4,1223.98],
    [146.16,1219.74,144.7,1224.55],
    [149.14,1220.68,147.73,1225.39],
    [152.12,1221.57,150.71,1226.33]
  ]}
];
function accessCourt(P){
  for(const {lines,parked} of accessRows){
    for(const j of parked){
      const [a,b,x,y]=lines[j],[u,v,p,q]=lines[j+1];
      const angle=Math.atan2(y+q-b-v,x+p-u-a);
      P('Car',(a+x+u+p)*.25,(b+y+v+q)*.25,angle+(j%3?0:Math.PI),.934,null,shades[j%shades.length]);
    }
  }
}
export function crossing(c,detail,outline,patch){
  const mix=(a,b,t)=>a+(b-a)*t;
  const point=([a,b,x,y],t)=>[mix(a,x,t),mix(b,y,t)];
  const [top,low]=accessRows.map(r=>r.lines);
  const end=(line)=>line.slice(0,2);
  const rim=lines=>lines.flatMap(end);
  const body=[...rim(top),...point(top.at(-1),1),...point(low.at(-1),1),...rim([...low].reverse())];
  patch(c,body,'#8d887e');
  for(const {lines,gap} of accessRows){
    const paint='#e9e2cb';
    const side=lines.flatMap(l=>point(l,1));
    outline(c,rim(lines),.14,'#c9bfab');
    outline(c,side,.081,paint);
    for(const l of lines)outline(c,l,.086,paint);
    if(!detail)continue;
    const a=lines[gap],b=lines[gap+1];
    for(let i=0;i<6;i++){
      const p=point(a,i/6),q=point(b,(i+1)/6);
      outline(c,[...p,...q],.091,paint);
    }
  }
}
const oldCars=[
  [144.3,1261.45,-74.44,[-19,-15.8,-12.7,-9.45,-3.22,.15,3.31,9.83,13.01,16.27,19.41]],
  [161.33,1199.18,-73.02,[-23,-19.7,-16.5,-10.13,-6.77,-3.43]],
  [161.33,1199.18,-85.86,[3.43,6.69,10.09,16.95,20.23]]
];
const shades=['#9c8a62','#454b49','#dadbc7','#76493e','#37534d','#7c8c91','#d6c9b6'];
const southPlots=[
  [169.1,1161.4,13.38],[165.7,1139.9,13.57],[160.8,1115.6,13.44],
  [154.2,1091.2,13.76],[149.4,1066.3,13.44]
];
export function shoppingStreet(y,{A,P,L,T,row,boundary}){
  if(y>=1932&&y<1983){
    // Keep the five southern pairs while the northern shops go up. All
    // five footprints are still present on the March 1974 revision.
    if(y>=1974)A('homes',[142,1171,196,1170,183,1090,168,1041,126,1058,143,1122]);
    for(const [x,n,w] of southPlots){
      row(x,n,0,0,1,-103,w,7.39,'pair',7.19);
      const at=block(x,n,-103);
      for(const v of [-8,.11])boundary([...at(v,-14.2),...at(v,28.9)],1.12,'Hedge',.05);
      boundary([...at(-7.91,28.87),...at(7.91,28.87)],1.27,'Hedge',.14);
      L('path',1.3,[...at(-2.72,-22),...at(-2.71,-3.68)]);
    }
    if(y<1965){
      row(164.2,1181.6,0,0,1,-96,9.38,7.74,'home',6.48);
      row(174.1,1209.2,0,0,1,-74.6,15,9.74,'pair',7.06);
      boundary([145,1193,201,1192,208,1221,144,1203],1.41,'Hedge',.15);
    }
  }
  if(y<1967){
    if(y>=1898&&y<1948){
      L('track',3.106,[-114,1310,14,1301,70,1293,99,1302,110,1308]);
      A('wood',[-240,1026,65,1022,116,1126,118,1210,88,1291,70,1325,21,1409,-68,1362]);
      for(let i=0;i<510;i++){
        const x=-170+276*((i*.7548776662)%1),n=971+413*((i*.5698402909)%1);
        const h=8+7*((i*.227)%1);
        if(x<Math.min(106,81-(n-1297)*.32)&&Math.hypot(x-77,n-1297)>12)T(x,n,h,h*.393,44900+i);
      }
    }
    if(y>=1948){
      A('yard',[52,1246,88,1255,97,1300,70,1306,49,1299]);
      boundary([56,1242,92,1253,99.5,1290],1.02,'Fence',.04);
      L('path',2.87,[112,1292,83,1299]);
      boundary([98,1299,97,1305,78,1306],1.1,'Fence',.02);
      if(y>=1956)L('path',1.75,[82,1298,89,1285,83,1275,93,1259]);
      A('grass',[78,1277,82,1290,85,1292,94,1283,82,1276]);
    }
  }
  if(y<1965){
    boundary([92,1125,120,1133,124,1212,94,1285],1.21,'Hedge',.14);
    if(y>=1847){
      A('yard',[133,1261,155,1267,148,1292,126,1284]);
      L('service',3.69,[117.4,1277,129.8,1280]);
      boundary([123,1260,162,1272,180,1302],1.42,'Hedge',.07);
      L('track',2.3,[124,1258,161,1267]);
    }
  }else{
    A('yard',[131,1291,170,1300,193,1237,205,1179,164,1173,140,1246]);
    if(y<1974){
      A('pave',[123,1284,141,1290,158,1233,167,1174,143,1172,133,1224,127,1253]);
      for(const [x,n,a,cars] of oldCars){
        const at=block(x,n,a);
        for(const [i,u] of cars.entries()){
          const [e,t]=at(u,-7.973);
          P('Saloon',e,t,(a+90+(i%3===1?177:0))*rad,.969,null,shades[(i+3)%shades.length]);
        }
      }
      L('service',4.03,[126,1229,148,1235,167,1238,181,1240]);
    }
  }
  if(y>=1970){
    A('yard',[86,1165,99,1233,125,1236,136,1159]);
    A('parking',[74,1161,93,1162,88,1215,107,1219,103,1233,66,1225]);
    L('service',3.94,[79,1164,82,1197,83,1211,99,1214,98,1228]);
  }
  if(y>=1974){
    // The crossing is split by pedestrian posts. The years bound the
    // change without assuming that a legal order was made in March 1974.
    A('pave',[95,1300,117,1305,145,1289,157,1234,164,1194,167,1173,
      ...(y>=1983?[155,1140,150,1129,133,1120]:[151,1156,137,1120]),121,1060,103,1066,111,1116,120,1160,105,1243]);
    A('parking',[43,1087,64,1059,89,1181,74,1221,51,1259]);
    for(const [x,n,angle,count] of [[122,1285,15,5],[113,1238,12,4],...(y<2016?[[143,1231,16,4]]:[]),[118,1074,-12,4]]){
      const at=block(x,n,angle);
      for(let i=0;i<count;i++)P('TownPost',...at((i-(count-1)*.5)*1.724,0));
    }
  }
  if(y>=1983){
    A('yard',[133,1082,183,1070,204,1167,171,1173,151,1131]);
    if(y<1987){
      L('service',4.62,[143,1081,170,1074,175,1096]);
      L('path',1.68,[136,1176,156,1175,186,1167,210,1162]);
    }
  }
  if(y>=2016)accessCourt(P);
  if(y>=2007){
    for(const [x,n,a] of [[117.1,1267,108],[127.6,1245,105],[133.9,1212,98],[141.04,1181,105],[133.8,1135,78],[125.2,1107,78]]){
      P('TownSeat',x,n,a*rad);
    }
    for(const [x,n,a] of [[127,1291,15],[126,1250,15],[143,1249,15],...(y<2016?[[132,1221,8],[149,1216,14]]:[[131.45,1237.15,8],[148.68,1239,14],[133.87,1214.63,8]]),[135,1188,6],[153,1182,5],[135,1144,-12],[128,1114,-12],[117.7,1079,-12]]){
      P(y>=2012?'BasketLamp':'PrecinctLamp',x,n,a*rad);
    }
    if(y<2016)P('TownRack',147.7,1224.1,.28);
    P('TownRack',129.3,1118.2,1.39);
    if(y>=2012)for(const [x,n,a] of [[124,1262,14],...(y<2016?[[136.7,1236,14],[132.7,1223,6]]:
        [[139.46,1238.76,59],[142.45,1239.89,59],[129.77,1225,54],[130,1222.3,54],
          [142.5,1216.54,59],[145.3,1217.38,59]]),[152.4,1208,16],[137,1183,10],[133,1124,-12]]){
      P('TownPlanter',x,n,a*rad);
    }
    // Mature before the new bed. Preserve every centre, height and seed
    // through 2020 when the raised wall replaced the surrounding slabs.
    const at=block(144.67,1156.7,6.8);
    for(const [i,[u,v,h,r]] of [[-2.94,-4,13.1,5.54],[2.63,-2.87,12.9,4.7],[-2.79,3.914,13.55,5.3],[2.538,4.25,13.91,5.21]].entries()){
      T(...at(u,v),h,r,311117+i,2+i%2);
    }
    T(147.27,1170.1,10.92,4.32,312155,4);
    if(y>=2020)P('TownSeat',136.41,1161.4,1.69);
  }
}

// Paving joints and contrasting bands reference the surveyed street and the
// 2016 schedule. The play markings are an impression, not a tracing.
export function surface(c,y,detail,plan,{local,rect,patch,disk,outline}){
  if(y>=1965&&y<1974){
    for(const [x,n,a,places] of oldCars){
      local(c,x,n,a*rad);
      const l=places[0]-2.22,h=places.at(-1)+2.23;
      rect(c,(l+h)*.5,-8.33,h-l,6.69,'#969089');
      rect(c,(l+h)*.5,-4.937,h-l,.193,'#ded5c2');
      if(plan)for(const u of places)rect(c,u,-7.973,1.772,4.121,'#575353');
      c.restore();
    }
  }
  if(y<1974)return;
  c.save();
  const edge=[121,1286,135,1289,151,1233,163,1197,161,1173,151,1140,133,1119,119,1069,
    113.5,1070,126,1134,131,1158,122,1235,111,1269];
  patch(c,edge,y>=2016?'#b7ab96':'#caba9e');c.clip();
  if(detail){
    for(const [x,n,a,w,d] of [[131,1264,15.4,63,64],[145,1195.77,15.4,71,104],[140,1106,-12,63,85]]){
      local(c,x,n,a*rad);
      for(let i=-w/2;i<=w/2;i+=1.14)rect(c,i,0,.047,d,'#756d5b4a');
      for(let i=-d/2;i<=d/2;i+=1.14)rect(c,0,i,w,.065,'#6c665541');
      for(let j=-5;j<=5;j++){
        rect(c,j*9.167,0,.509,d,'#80756261');rect(c,j*9.167,0,.21,d,'#d3c9b1');
        rect(c,0,j*9.167,w,.424,'#88786368');rect(c,0,j*9.167,w,.264,'#cec4af');
      }
      c.restore();
    }
  }
  c.restore();
  if(y>=2016){
    crossing(c,detail,outline,patch);
    local(c,146.1,1195.87,14.8*rad);
    rect(c,0,0,6.274,6.082,'#9d7e68');
    for(let j=0;j<3;j++){
      for(const x of [-1,1])rect(c,x*2.034,1.907*j-1.922,1.116,.16,'#e1c699');
    }
    c.restore();
  }
  if(y>=2017){
    local(c,135.49,1247.3,15.4*rad);
    rect(c,0,0,15.221,10.916,'#c4c0ac');
    if(detail){
      for(const [x,t,r,hue] of [[-4,.21,1.112,'#77a380'],[4,2.35,.638,'#ad6458'],[2,-2,.819,'#ada064']]){
        disk(c,x,t,r,hue);disk(c,x+.24,t+.19,r*.68,'#c4c0ac');
      }
      outline(c,[-3.774,-3.213,-1.24,-3.316,.024,-2.673,-.198,-.664,.612,1.554,3.017,2.187],.37,'#6c9698');
    }
    c.restore();
  }
}
