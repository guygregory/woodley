import {riverside} from './loddonpark.js';
import {interchange} from './wharfedale.js';
import {stationAccess} from './station.js';
import {garage} from './garage.js';
// Local changes missing from a present-day base map. See models/evidence.md
// for sheet IDs, interpretation dates and limits. All measurements in metres.
import {gardens as addington} from './addington.js';
import {memorialGround} from './memorial.js';
import {meadows} from './meadow.js';
import {northLake} from './northlake.js';
import {shoppingStreet} from './highstreet.js';
import {parking} from './forecourt.js';
import {street as rivermead,gardens as frontages} from './estate.js';
import {farmCountry} from './county.js';
import {nursery} from './nursery.js';
import {valley} from './crossings.js';
import {RAD,hash,rng,atGrid} from './geo.js';

function oval(x,y,w,h,rot=0){
  const points=[];
  for(let i=0;i<=48;i++){
    const u=w*.5*Math.cos(i*Math.PI/24),v=h*.5*Math.sin(i*Math.PI/24);
    points.push(x+Math.cos(rot)*u-Math.sin(rot)*v,y+Math.cos(rot)*v+Math.sin(rot)*u);
  }
  return points;
}

export function interpret({year:Y,weather,ground,sites,lines,areas},{addLine:L,addArea:A,hedge:H,prop:P,tree:T,home}){
  // M10, M13 and the view from Chapel Hall (K02). Two different
  // forecourts on the same strip of land east of Loddon Bridge Road.
  if(Y>=1834){
    A(Y<1986?'grass':'garden',[662.5,970.1,684.5,969,684,959.9,662,960.8]);
    L(Y<1986?'track':'path',1.53,[661.3,965.94,668.5,965.65]);
    if(Y>=1959){
      A(Y<1986?'yard':'parking',[663.1,960.89,681.8,960,682.1,949.5,680.2,940.77,662.8,942.21]);
      L('service',3.73,[657,953,665,952.9,678,951.3]);
    }
    if(Y>=1986)for(let i=0;i<5;i++)T(669.1+i*1.77,961.47-.1*i,1.18,.62,9143+i);
  }
  const row=(x,y,stepX,stepY,count,angle=0,w=8,d=7,ty='home',z=6.7,style=0)=> {
    for(let i=0;i<count;i++)home([x+i*stepX,y+i*stepY,w,d,angle*RAD,z+hash(atGrid(x+i*stepX,y+i*stepY,292))*.81,style,ty,4.7]);
  };
  function boundary(p,tall=1.25,kind='Hedge',density=.046){
    for(let i=2;i<p.length;i+=2){
      const x=p[i-2],y=p[i-1],dx=p[i]-x,dy=p[i+1]-y;
      const parts=Math.ceil(Math.hypot(dx,dy)/11);
      for(let j=0;j<parts;j++){
        const a=x+dx*j/parts,b=y+dy*j/parts;
        H(a,b,x+dx*(j+1)/parts,y+dy*(j+1)/parts,tall,kind);
        const random=rng(atGrid(a,b,913));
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
  // New Farm, later Lane’s Farm. K04–10 give two phases at Cedar Place.
  // Use the shared house centre as the origin for the eastern frontage.
  if(Y>=1950){
    const grass=[589,879,644,879,656,884,653.9,934,588,928];
    A('grass',grass);
    if(Y<1979){
      L('track',2.42,[659,899.4,632,898.43]);
      row(631.6,909.42,0,0,1,91,6.98,8.89,'low',4.4);
      row(630.02,919.9,0,0,1,92.5,7.99,8.42,'low',4.7);
      row(613.1,891.15,0,0,1,6,4.01,5.22,'shed',2.428);
      row(612.1,884.1,0,0,1,9,9.434,3.439,'shed',2.346);
      boundary([650.74,905.91,651.15,900.83],1.04,'Hedge',0);
      boundary([651.54,897.24,652.28,887.25],1.04,'Hedge',0);
      L('path',1.22,[657,911.56,632,910.06]);
      L('path',1.22,[657,922.32,632.76,920.41]);
      boundary([601,904.45,652,906.17],1.135,'Hedge',0);
      boundary([591.1,877.34,655.5,887.67],1.03,'Hedge',0);
    }else{
      L('service',3.41,[659.8,913.9,633.6,911.9,629.9,911.8,610.9,910.6]);
      L('path',1.524,[646.1,913,642.59,898.87,630.64,898.31]);
      L('path',1.45,[641.4,898.87,635.6,886.72,621.3,886.26]);
      L('path',1.32,[634,904.77,642,905.48]);
      if(Y>=1993){
        A('yard',[601,904.6,613,905.4,616,919.5,601,919.5]);
        L('path',1.86,[633,911.9,642.6,916,642.5,926.8,631,925]);
        boundary([603.2,902.6,607,907,615,907.3],1.21,'Hedge',0);
      }
      boundary([652.4,886.9,650.26,886.73,649.1,894.07],1.17,'Hedge',0);
      boundary([650.67,923.8,650.2,931.5,644.7,931.1],1.32,'Hedge',0);
      boundary([649,895.5,648.39,902.3],.78,'Fence',0);
      L('path',1.457,[636.5,905.01,637.1,913.05]);
      if(Y>=2022)T(639.4,888.93,2.76,1.092,1941);
    }
    if(Y<1993)row(631.97,930.11,0,0,1,93,7.47,8.92,'low',4.49);
    if(Y<1959)for(const [x,y] of [[628.5,873],[628.1,862.2],[630.9,851.5],[634,841.1],[633.6,826.3]])
      row(x,y,0,0,1,95,7.33,10.1,'low',4.4);
  }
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
  addington(Y,{area:A,line:L,boundary,tree:T,prop:P});
  // School. The west approach, courts and playing field precede the later
  // primary school. The boundary to the north changes after Addington moves.
  if(Y>=1939){
    A('school',[729,800,822,810,891,820,939,780,926,679,767,677,729,679]);
    // M10 and M13 show a playing field, without a permanent pitch.
    A('turf',[729,754,836,753,853,774,919,765,909,675,815,669,771,660,732,678]);
    A('yard',[730,800,839,805,845,759,810,757,742,756,730,756]);
    if(Y<2019)L('walk',3.2,[734,800,733,753,755,748,789,747,809,751,826,757,825,795]);
    if(Y<1974)L('service',4.03,[662,798,721,799,740,802,765,803.4,789,804.7,852,805.9]);
    A('pave',[738,799,780,800,786,805,804,804,813,800,830,801,819,795,740,790]);
    A('court',[762,769,778,769,778,791,762,790]);
    A('court',[789,769,805,769,805,791,789,791]);
    boundary([729,795,729,748,728,678,766,677,819,677,926,679],1.25,'Fence',.055);
    if(Y<1974)boundary([660,804,707,804,733,805,782,807],1.4,'Hedge',.22);
    boundary([692,793,731,793],1.6,'Hedge',.32);
    boundary([731,789,731,774],1.4,'Fence',.13);
    if(Y>=1959&&Y<1974){
      A('yard',[836,813,863,818,873,810,872,783,836,779]);
      L('walk',2.4,[824,796,833,799,868,798,863,795]);
      L('service',3.2,[853,805,852,790,830,786]);
      boundary([791,807,840,814,856,818,890,820,901,817,920,800,939,779,926,679],1.63,'Fence',.057);
      for(let j=0;j<3;j++)row(779+j*17,682.7,0,0,1,1,8.8,3.26,'shed',2.11);
      row(762,676.5,0,0,1,1,8.9,2.85,'shed',2.18);
      if(Y>=1967)row(751,682.2,0,0,1,1,9.63,7.36,'shed',2.51);
    }
    // D80 / D85. The later single access is shared before the housing
    // phase. The former tennis courts give way to the east building.
    if(Y>=1974&&Y<2013){
      L('service',5.43,[663,800.16,725,801.39,736,802.86,757,803.19,782,805.6,831,806.74,846,806.75,851,804.7,855,801.69]);
      boundary([663,804.91,711,806,729,806.83],1.29,'Hedge',.16);
      A('yard',[748,810,770,812,787,815,813,836,811,857,856,861,880,856,868,819,849,811,810,810]);
      if(Y<2012){
        const turn=[855,801.69,859,796,859.8,790,859,784,856,779,850,776,842,775,836,778,831,783,829.5,790,830,796,828,802,824,806.64];
        A('grass',oval(844.49,790.88,24.14,25.72,.028));
        L('service',5.08,turn);
        L('walk',1.98,[852,777,864,777,864.12,799,859,801]);
        L('walk',2.53,[780,818,786,818,790,815,797,814,807,818,814,824]);
        L('walk',3.08,[836,808,836,818,843,818,848,820,861,819]);
        A('pave',[810,817,813,858,849,860,850,848,855,836,864,836,864,822,839,814]);
        A('yard',[863,807,865,753,914,751,917,781,929,785,927,799,909,803,903,809,878,811]);
        A('yard',[866,824,866,858,882,858,883,824]);
        A('yard',[892,822,892,848,917,848,918,823]);
        L('walk',1.71,[882,836,891,836,892,830]);
        L('walk',1.84,[865,811,901,812,923,814,918,799]);
        boundary([731,805,728,855,794,856,796,860,886,864,889,856,925,858,928,797,934,789,930,752,867,751,865,770,860,775],1.44,'Fence',.091);
        boundary([864,821,916,820,925,816],1.21,'Fence',0);
        L('walk',1.51,[806,810,809,815,831,815,838,815]);
        // D85 tree canopies on the oval island, and the large tree at
        // the west door. Retain its position during redevelopment.
        for(const [u,v,h] of [[843,783,9.3],[838.5,787,8.9],[841,792,7.89],[842.6,797,10.1],[847,795,8.2],[849,789,10.14],[848,785,8.68],[850.4,799,7.12]]){
          T(u,v,h,h*.352,Math.round(14593+u*3+v));
        }
        for(let j=0;j<7;j++)T(924.3,755+j*7.7,7.81+j*.31,3.4,418556+j);
        if(Y>=1994)A('parking',[729,810,764,811.1,762,853,726.1,852.5]);
        L('service',3.66,[745,802.9,745,811,744,849.73]);
      }
    }
    if(Y>=2012){
      part('yard',827,762,846,794);
      if(Y>=2013){
        boundary([826,801,848,803,848,765,868,758,925,759],1.5,'Fence',.12);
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
    if(Y>=1967)T(798.5,824.5,11.4,3.83,728);
    if(Y>=1939&&Y<1967)grove(939,757,20,78,28,5412);
  }
  // Southern junction M08/M11. Northern reach M09/M12. The oval symbol is
  // represented only as a sunken rim, with no suggested purpose.
  if(Y>=1959&&Y<1965){
    A('rough',[729,218,761,226,799,205,832,191,841,145,823,111,821,82,791,48,767,43,741,78,731,137]);
  }
  if(Y>=1932){
    // The square on the south sheet has a consistent setback from
    // Loddon Bridge Road. D63 distinguishes garden from carriageway.
    const lawn=[703,-14,712,-8,721,-3,734,-2,746,-12,728,-28,706,-26];
    A(Y<1959?'grass':'garden',lawn);
    L(Y<1965?'track':'service',3.08,[697,-17,711,-12,722,-11,727,-13,731,-18,737,-19]);
    L('walk',1.26,[737,-19,736.8,-18.3]);
    if(Y>=1974){
      boundary([703,-25,705,-34,724,-27,730,-29,746,-16,749,-11],1.54,'Hedge',0);
      boundary([701,-13,729,10],1.19,'Hedge',0);
      boundary([700,-7,702,-12],1.45,'Hedge',0);
      for(const [x,y,h] of [[706,-10,5.67],[715,-6,7.18],[709,-27,6.83],[717,-23,4.87]])
        T(x,y,h,h*.34,atGrid(x,y,919));
    }
  }
  if(Y>=1959&&Y<1974){
    // In 1965 access through the farm edge has changed. Preserve the
    // outbuilding strip by the sheet edge in both views (M08 and M11).
    if(Y<1965){
      boundary([705,-49,735,-28,744,-36,764,-27,762,-21,778,-4],1.15,'Hedge',.07);
      boundary([699,0,702,-12],1.34,'Hedge',0);
      boundary([706,-21,710,-33,712,-81,731,-94],1.27,'Hedge',.09);
      A('hay',[709,-52,735,-30,745,-36,765,-28,786,0,838,0,797,-54,760,-89,715,-101]);
      row(747,-11,0,0,1,40,4.64,3.1,'shed',2.35);
      row(809,-3,3.84,-.8,2,-13,3.71,6,'shed',2.35);
    }else{
      L('service',3.52,[703,-43,718,-35,734,-40]);
      boundary([704,-48,715,-53,720,-68,740,-100,751,-104],1.22,'Hedge',.12);
      boundary([721,-33,746,-12,755,-5],1.1,'Hedge',.08);
    }
    if(Y<1967){
      A('rough',[715,208,744,206,744,175,751,166,765,153,773,125,755,83,746,46,732,43,728,87,709,126]);
      L('track',2.6,[707,42,733,51,744,91,752,130,763,165]);
    }
  }
  const plots={area:A,line:L,boundary,tree:T,prop:P,row,oval,sites,lines};
  rivermead(Y,plots);
  frontages(Y,plots);
  if(Y>=1956){
    const a=80*RAD,at=(u,v)=>[575+u*Math.cos(a)-v*Math.sin(a),458+v*Math.cos(a)+u*Math.sin(a)];
    L('service',4.5,[600.7,450.9,587.3,453.4]);
    L('service',4.5,[571,504.4,568.7,489.6,584.2,487.1]);
    boundary([...at(-15.41,11),...at(-15.41,26.5),...at(12,26.5),...at(12,12)],1.65,'Hedge',.09);
    if(Y>=2019)boundary([...at(-16.3,12),...at(-16.3,26.9),...at(12.7,26.9)],1.71,'Fence',0);
    // Keep bays independent of the dates of the refits (D01, D04).
    const car=(x,y,heading,hue)=>P(Y<1974?'Saloon':'Car',...at(x,y),a+heading,.965,null,hue);
    car(-9.325,-10.52,-Math.PI/2,'#47616b');
    car(11.945,-10.52,Math.PI/2,Y<1974?'#385248':'#9a4838');
    if(Y>=1974){
      car(-6.735,-10.52,Math.PI/2,'#afad9f');
      car(25.2,2.435,0,'#344356');
      car(25.2,4.985,Math.PI,'#d2c5b3');
      car(28.99,-11.12,Math.PI/2,'#856957');
      car(32.9,.725,0,'#495452');
      car(4.175,-10.52,Math.PI/2,'#414545');
    }
    if(Y>=2014)L('mini',2,[608,497,609,497]);
  }
  if(Y>=1932&&Y<1967)row(493,390,6,19,2,90,11,7);
  garage(Y,{line:L,area:A,prop:P,boundary});
  nursery(Y,weather,{line:L,area:A,boundary,tree:T});
  valley(Y,{line:L,area:A,boundary,row,grove,oval,tree:T});
  if(Y>=1849){P('Signal',538,-328,-.19);P('Signal',748,-393,-.26);}
  const landing=sites.find(s=>s.model==='BoatHouse');
  if(landing){
    const [e,n]=landing.xy,a=landing.yaw*RAD;
    L('track',1.78,[531,-451,536,-457,e-3.4*Math.sin(a),n+3.4*Math.cos(a)]);
  }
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
  // The yard and river side are aligned on B28. Earlier plans have
  // larger registration residuals. Their distinctive sign, separate range
  // and landing survive as individual pieces rather than a single block.
  const locate=(x,y,a)=>[...inn([x,y]),a-.541052];
  if(Y<1932)P('Cart',...locate(-13.7,6.25,.471),.97);
  if(Y>=1932&&!(Y===2007&&weather==='flood')){
    const kind=Y<1956?'Motor':Y<1974?'Saloon':Y<1996?'Estate':'Tourer';
    if(Y<1999){
      P(kind,...locate(-16.83,3.44,.158),.955,null,'#475660');
      if(Y>=1956)P(kind,...locate(-17.54,7.31,.13),.962,null,'#9a6250');
    }
  }
  if(Y<1959){
    // B16, V23 and M08. Soft apron at the door, between the road
    // and the break in the fence. Extent and surface are illustrative.
    A('yard',inn([-22.4,-18.72,6.51,Y<1918?-21.33:-19.4,6.47,-5.7,-15.25,-3.6,-19.85,-6.2]));
    boundary(inn([-16,-11,-17,-2,-16,16]),1.04,'Fence',0);
    boundary(inn([5.44,-10.62,9.77,-10,11.46,1.23,11.26,29]),.857,'Fence',0);
    A('grass',inn([6,-9.3,9.4,-9.8,11,4,10,31,4,30,4.4,8,5.9,5.6]));
    L('walk',1.68,inn([2.21,Y<1918?-21.51:-18.76,1.16,-10.21,-3.98,-9.66,-15.56,-5.21]));
  }else if(Y<1999){
    boundary(inn([7.7,-11.3,10.1,2.66,10.72,29]),.993,'Fence',0);
  }
  for(let j=0;j<7;j++){
    const [x,y]=inn([8.39+.71*Math.sin(j*4.1),j*3.09+5]);
    if(Y<1999)T(x,y,2.6+.6*Math.sin(j*7.2),1.25,9944+j,1);
  }
  A('yard',inn([-25,23,-26,13,-23,1,-16,-10,-6,-11,5,-7,6,2,0,15,-1,24,-21,26]));
  if(Y>=1959){
    L('walk',2.37,inn([-24,-13,-8,-13,6,-12,8,-8,9,5,12,25]));
    boundary(inn([-25,-11,-11,-11]),.89,'Fence',.04);
  }
  if(Y>=1999){
    A('pave',inn([-4,24,-4,7,4,2,10,2,11,20,11,27,3,27]));
    A('garden',inn([10,4,15,3,17,34,5,32,3,27,10,27]));
    if(Y>=2010)A('pave',inn([-12,-11,7,-11,8,-6,9,2,-8,4,-12,-1]));
    if(Y>=2019)boundary(inn([10,3,11,26,-1,27]),.89,'Fence',0);
    if(Y===2007&&weather==='flood')A('flood',inn([3.8,-10,6,-14,31,-15,32,38,8,32,3.7,26,3.6,20,4.12,9,5.2,4]));
  }
  if(Y>=1996)parking(P,rng(19961115),Y,T,boundary);
  stationAccess(Y,{A,L,P,T,boundary});
  riverside(Y,weather,{L,A,H,P,T});
  interchange(Y,{A,L,P,T});
  meadows(Y,weather,{P,A,L,H,T,areas,lines,boundary,row});
  // Start the riverbank flowers beyond the north side of the landing.
  if(Y>=1932&&Y<1939)for(let i=2;i<13;i++){
    P('Kingcups',543+i*.71,-459+i*1.11,1.04,.94+hash(i+51)*.3);
  }
  // M01, M06, M28 and M29. The two 1959 cottage groups carry
  // different names. No precise spot is inferred for either well.
  function plot(x,y,a){
    const c=Math.cos(a*RAD),s=Math.sin(a*RAD);
    return coords=>coords.flatMap(([u,v])=>[x+u*c-v*s,y+u*s+v*c]);
  }
  if(Y<1967){
    boundary([109,1057,146,1048,183,1038,223,1013,216,967,201,948,134,928,97,923],1.17,'Hedge',.14);
    boundary([139,875,161,895,202,927,239,956],1.24,'Hedge',.12);
    if(Y<1959){grove(28,904,52,38,62,1734);grove(6,1021,57,164,213,611)}
    if(Y>=1932){
      row(131,1049,-2.79,-11.85,7,-75,8.53,7.54,'home',7.4);
      for(let i=0;i<8;i++)boundary([125-i*2.71,1056-i*11.85,201-i*2.76,1038-i*11.3],1.08,'Hedge',.018);
    }
    L('path',1.49,[159,801,173,821,193,839,233,872,277,903,313,939,340,962]);
  }
  if(Y>=1871){
    A('grass',[93,901,134,902,139,875,108,864,99,878]);
    const front=plot(109,885,-104);
    boundary([93,901,134,902,139,875,108,864],1.04,'Hedge',.14);
    if(Y<2007){
      row(106.18,920.8,0,0,1,-92,7.75,7.62,'home',6.21);
      boundary([94,938,128,939,134,902],1.067,'Hedge',.15);
      if(Y>=1932)row(74,936,0,0,1,94,7.52,9.16,'home',6.47);
    }
    if(Y<1967){
      boundary([94,898,95.71,891.35],.83,'Hedge',.081);
      boundary([98.1,882.97,102,874.68],.84,'Hedge',.02);
      row(111,897.4,0,0,1,-98,4.61,2.59,'shed',2.914);
    }
    boundary([95,905,105,902,133,902],1.33,'Hedge',.065);
    if(Y<1967)boundary([97.2,887.7,102.4,886.4,104.42,886],.74,'Fence',0);
    if(Y>=2011)boundary([96.84,894.6,98.95,891.4,101.95,888],1.62,'Hedge',0);
    L(Y<2007?'track':'service',Y<2007?1.62:3.49,[98,870.2,102,872.4,106,873,110,873.8,111.88,876.13,113.97,880.11]);
    L(Y<2007?'track':'path',1.21,[90,890,97,889,103.66,892,109,893.4]);
    if(Y>=2011)A('gravel',front([[6,-10],[11,-9],[11,7.43],[8,7.43],[7,-3],[6,-3]]));
    const f=plot(318,675,-39.7);
    boundary(f([[-15.9,-8.4],[-15.9,12.1],[-12,17.1],[-1,16],[13.8,18],[13.8,-7]]),1.13,'Hedge',.11);
    A('garden',f([[-13,-8.28],[13.6,-8.28],[13.6,6.6],[-13,6.6]]));
    for(const [x,y] of [[-11.4,-7.44],[-9.75,-7.41],[-4.54,-7.29],[-2.577,-6.848]]){
      const [e,n]=f([[x,y]]);
      T(e,n,2.09,1.151,19734+Math.floor(x*76));
    }
    L(Y<2007?'track':'path',1.13,f([[-6.953,-13.486],[-6.953,-2.18]]));
    if(Y>=2007){
      A('gravel',f([[1,-10.05],[13.5,-10.05],[13.5,-2.256],[1,-2.256]]));
      boundary(f([[-14,-8.25],[-9.4,-8.25]]),1.17,'Hedge',0);
      P('CarDetail',...f([[3.682,-5.49]]),-129.7*RAD,1,null,'#b8b8b2');
    }
  }
  if(Y>=1963){
    const f=plot(149.7,841.7,-46.4);
    A('grass',f([[-29,-16.1],[14,-17.09],[28,-9.71],[25,17.9],[-27.5,18.08]]));
    A('yard',f([[-5.65,-12.793],[22.607,-13.41],[29.34,-9.419],[27.78,17.013],
      [19.02,17],[19.02,5.659],[4.65,5.61],[4.63,-7.811],[-5.583,-8.22]]));
    L('path',1.618,f([[-5.38,-23.47],[-5.47,-12.89],[-4.89,-5.18]]));
    L('service',3.978,f([[22.562,-17.861],[20.711,-11.967],[16.131,-8.782]]));
    L('path',2.68,f([[-27.931,-21.881],[-26.824,-9.37],[-26.828,10.2]]));
    if(Y>=1982){
      boundary(f([[-26.21,-15.294],[-8.27,-15.364]]),1.13,'Hedge',0);
      A('pave',f([[-7.09,-12.084],[-1.7,-11.813],[-1.7,-4.73],[-7.88,-4.83]]));
      L('path',1.889,f([[-26.68,-12.748],[-8.67,-12.694],[-4.371,-11.896]]));
      const e=f([[-29.244,12.079],[25.819,18.873]]);
      boundary(e,1.437,'Hedge',0);
    }
    const spot=Y<1974?'SaloonDetail':Y<1995?'EstateDetail':'CarDetail';
    for(let j=0;j<4;j++)if(j!==1||Y>1990)
      P(spot,...f([[24.26,-5.33+2.51*j]]),(-46.4+j%2*180)*RAD,1,null,['#8e2d20','#7c99ad','#4c4949','#c8c1b1'][j]);
  }
  northLake(Y,{A,L,P,T,boundary});
  shoppingStreet(Y,{A,P,L,T,row,boundary});
  if(Y>=1959){
    if(Y<1974){
      A('yard',[181,1309,195,1262,213,1263,201,1311]);
      if(Y>=1966)row(188.46,1289.84,0,0,1,17.2,2.68,7.11,'shed',2.56);
    }else if(Y<2011){
      A('yard',[170,1306,183,1243,219,1251,203,1309]);
      if(Y>=2009)boundary([176,1298,195,1301,211,1251,185,1243,176,1298],2,'Fence',0);
    }
    if(Y>=1966&&Y<2009)L('service',3.34,[177,1238,187,1240,214,1248,224,1251]);
  }
  if(Y<1974){
    if(Y>=1959){
      // M19. The modern base already has the houses. Add the long gardens.
      for(let i=0;i<9;i++)boundary([242+11.4*i,1287+2.53*i,261+11.46*i,1226+2.68*i],1.24,'Hedge',.038);
      boundary([207,1282,233,1201,364,1239,337,1326],1.41,'Hedge',.19);
    }
  }else{
    if(Y<1986){
      // Pool and printing works on M21 sit south of the actual car park.
      A('parking',[210,1304,237,1308,250,1268,355,1294,363,1265,263,1241,228,1230,217,1267]);
      A('yard',[225,1222,263,1234,282,1189,244,1177,230,1199]);
      L('service',4.6,[206,1315,212,1285,221,1276,225,1261,231,1236,242,1201,243,1186]);
      L('service',4.35,[225,1262,253,1267,350,1288]);
      L('service',4.35,[231,1244,285,1257,342,1272]);
      boundary([224,1230,263,1240,288,1194,281,1188],1.27,'Fence',.045);
      row(267,1222,1,0,1,-62,18.6,7.16,'shed',3.14);
    }else{
      A('pave',[213,1214,229,1222,267,1234,279,1196,244,1183,221,1190]);
      L('walk',2.46,[224,1244,230,1227,247,1229,254,1228]);
      P('Bench',259,1229,.3);
    }
  }
  memorialGround(Y,{A,P,L,T,row,boundary,oval});
  // The 2007 observation is local to one weekend. The flood patches
  // are teaching illustrations, never a delimited water or risk surface.
  if(Y===2007&&weather==='flood'){
    function pool(level,p){
      // Soften the corners of the illustrative outlines. Ground and
      // bridge surfaces higher than the local plane will remain visible.
      for(let n=0;n<2;n++){
        const ring=[];
        for(let i=0;i<p.length;i+=2){
          const j=(i+2)%p.length;
          for(const t of [.172,.828])ring.push(p[i]+(p[j]-p[i])*t,p[i+1]+(p[j+1]-p[i+1])*t);
        }
        p=ring;
      }
      A('flood',p).level=level;
    }
    // P01, P03, P05. Do not carry the water over the road bridge or railway.
    pool(3.988,[532,-463,543,-468,556,-490,575,-493,583,-458,593,-432,613,-419,641,-366,626,-346,
      609,-356,591,-379,578,-386,557,-411,556,-420,544,-438,533,-446]);
    pool(3.688,[608,-353,626,-310,641,-291,659,-233,671,-226,678,-198,695,-201,744,-214,796,-192,834,-161,
      858,-163,867,-209,848,-246,859,-279,849,-331,826,-376,810,-386,759,-375,742,-364,679,-353,632,-349]);
    // J17, Sunday 22 July. Leave the central approach and doors above
    // the mirror of water. No right to infer a level at the entrance.
    pool(4.108,[603,-486,614,-532,657,-531,677,-549,708,-566,743,-562,771,-524,777,-481,771,-450,
      756,-431,738,-453,718,-479,696,-472,684,-460,633,-444,632,-461,610,-461]);
    P('TourerDetail',707.91,-493.48,2.84,.965,null,'#233240');
    // J16. Water crosses the through lanes and the start of Lower
    // Earley Way. The two cars allude to the photo, not a traffic count.
    pool(4.191,[680,-602,701,-626,723,-661,740,-683,725,-710,747,-725,762,-736,771,-764,
      782,-783,795,-782,798,-761,812,-743,816,-716,841,-703,828,-666,812,-640,840,-628,
      836,-604,804,-602,786,-583,767,-551,740,-556,722,-580,705,-573,694,-584]);
    P('CarDetail',770.41,-697.11,1.429,.951,null,'#265988');
    P('EstateDetail',748.12,-676.75,-.769,.955,null,'#b13228');
    A('flood',[968,-42,1112,-71,1447,63,1552,184,1487,248,1402,262,1191,90,1025,18]);
    A('flood',[964,60,992,156,1035,223,1142,280,1135,208,1064,123]);
  }
}
