// Remove spurious laser returns over roofs and water. Clip the illustrative
// boundaries where historical and surveyed lines disagree.
import {inPark} from './loddonpark.js';
import {linesOfTowers,brushesTower} from './electricity.js';
import {obstructsPath} from './meadow.js';
import {ranges} from './footprints.js';
import {clamp,hash,rng,stride,atGrid} from './geo.js';

export function inside(x,y,p){
  let yes=false;
  for(let i=0,j=p.length-2;i<p.length;j=i,i+=2){
    if((p[i+1]>y)!==(p[j+1]>y)&&x<(p[j]-p[i])*(y-p[i+1])/(p[j+1]-p[i+1])+p[i])yes=!yes;
  }
  return yes;
}
export function intersects(x,y,p,r){
  for(let i=2;i<p.length;i+=2){
    const u=p[i-2],v=p[i-1],dx=p[i]-u,dy=p[i+1]-v;
    if(x<Math.min(u,p[i])-r||x>Math.max(u,p[i])+r||y<Math.min(v,p[i+1])-r||y>Math.max(v,p[i+1])+r)continue;
    const s=clamp(((x-u)*dx+(y-v)*dy)/(dx*dx+dy*dy||1));
    const a=x-u-s*dx,b=y-v-s*dy;
    if(a*a+b*b<r*r)return true;
  }
  return false;
}
function roadOrRiver(tile,x,y,r){
  for(const v of tile.lines){
    if(v.k==='path'||v.k==='walk')continue;
    if(intersects(x,y,v.p,v.width*.5+r))return true;
  }
  return false;
}
function inland(tile,x,y){
  return !tile.areas.some(a=>(a.k==='lake'||a.k==='wet')&&inside(x,y,a.p)&&!a.holes.some(h=>inside(x,y,h)));
}
const clearance={
  StudHouse:[11,8],FarmCourt:[9,8],Pheasantry:[17,9],
  ColemansFarm:[9,10],WestCartShed:[16,3],CrossBarn:[20,5],FarmWings:[11,28],
  MeadowBridge:[19,2.3],MoorWorks:[18,14],
  FiveGuys:[20,12],OrderLanes:[7,8],HeightBar:[5,2],Cinema:[54,35],GardenCourt:[9.7,18],SouthCourt:[9.7,18],TeaRooms:[8.2,10],DanceHall:[11,4.7],Cubicles:[23.8,3.2],
  SeniorSchool:[42,21],Library:[16,14],AdviceBuilding:[6,4.6],SmallWorkshop:[6,3.5],
  Cooperative:[5.1,11.3],WiderShop:[12.6,14.2],PublicConveniences:[3,6],GarageRow:[16.7,2.8],
  MarketStore:[13.5,28.9],LibraryParade:[14.6,7.43],ParadeWorks:[14.8,20.8],PrintingWorks:[12,6],SwimmingPool:[16,7],
  WestBlock:[5.1,3.5],WestStore:[5.7,3.7],WestRange:[15.8,4.1],WestEnd:[14.5,4.1],
  TwoCourts:[17,17],EastAnnexe:[10,8.21],EastBlock:[9.5,4],CoronationHall:[7,14],
  LanesFarm:[7,7],LanesBarn:[10.3,4],LanesEast:[13,3.35],LanesWest:[9.69,3.15],LanesSouth:[9.6,5.29],ChapelHall:[10.1,4.7],
  PitTank:[2.6,2.5],Windpump:[3,4],LowerHouse:[7,7],LowerSheds:[6,3.6],Plot416:[10,6],PitShed:[9,4],
  GoodCompanions:[17.7,11.4],TheGeorge:[8,5],InnReturn:[7,6],InnNorth:[12,9],Stable:[11,5.6],RiversideTables:[5,9],Courtyard:[5,9],InnDeck:[12,7],RiverFence:[5,6],GardenWillow:[5,5],RivermeadFarm:[6.3,6.3],RoadsideCottage:[5.7,4],
  EarlyBank:[6.11,5.5],Clock:[.92,.92],OakwoodCentre:[16.3,21]
};
export function openSpace(tile,x,y,margin=.93){
  // Do not put trees inside the public site models. Some models have
  // irregular footprints so keep individual ranges and roofless parts open.
  for(const site of tile.sites){
    const r=clearance[site.model],row=ranges[site.model];if(!r&&!row)continue;
    const dx=x-site.xy[0],dy=y-site.xy[1];
    const a=site.yaw*Math.PI/180;
    const u=dx*Math.cos(a)+dy*Math.sin(a),v=dy*Math.cos(a)-dx*Math.sin(a);
    // OfficeSquare is the outdoor floor of the plaza. The planted
    // trees sit in shallow beds on top, in the gaps between the offices.
    if(site.model==='OfficeSquare')continue;
    if(r&&Math.abs(u)<r[0]&&Math.abs(v)<r[1])return false;
    if(row)for(const [ox,oy,w,d,,yaw=0] of row){
      const c=Math.cos(yaw*Math.PI/180),s=Math.sin(yaw*Math.PI/180);
      if(Math.abs((u-ox)*c+(v-oy)*s)<w*.5+margin&&Math.abs((v-oy)*c-(u-ox)*s)<d*.5+margin)return false;
    }
  }
  for(const h of tile.homes){
    const dx=h.x-x,dy=h.y-y;
    if(Math.abs(dx)+Math.abs(dy)>h.w+h.d+6)continue;
    const s=Math.sin(h.a),c=Math.cos(h.a);
    if(Math.abs(dx*c+dy*s)<.5*h.w+margin&&Math.abs(dy*c-dx*s)<.5*h.d+margin)return false;
  }
  return true;
}
export function gardens(scene,tree){
  const Y=scene.year;
  function plant(x,y,count,w,d,size,factor=1){
    const random=rng(atGrid(x,y,8131));
    for(let i=0;i<count;i++){
      const tx=x+random()*w,ty=y+random()*d,h=size*(.5+random()*.9);
      tree(tx,ty,h,h*(.3+.16*random())*factor,Math.floor(random()*439531));
    }
  }
  // Trees and small shrubs make garden division and the banks legible.
  if(Y<1965){
    plant(552,852,14,49,26,8.3);plant(499,765,12,99,47,7.65);
    if(Y>=1939){
      plant(680,836,18,221,1,9.5);
      plant(661,728,22,167,3,8.1);
    }
    plant(642,579,17,4,152,9.7);
    plant(856,683,15,73,33,7.4);
    plant(664,-97,13,60,57,8.7);plant(704,-24,10,1.2,42,6.2);
    plant(724,-41,8,8,7,6.2);plant(715,25,8,4,80,7.7);
    plant(691,127,12,29,85,7.12);
    plant(799,-12,7,57,9,6.15);
    plant(723,-68,6,36,4,6.9);
    if(Y>=1959)plant(791,240,25,131,24,7.8);
    plant(476,20,35,12,424,9.2);
    plant(25,870,42,101,201,12.2);
  }
  if(Y>=1939){
    plant(674,790,11,56,3.5,8.4);
    plant(716,804,8,36,4.21,8.93);
    plant(721,667,16,5,120,11.69);
    plant(698,684,12,14,94,7.3);
    plant(736,674,14,96,2.2,6.9);
    plant(846,671,14,71,2.5,8.1);
    plant(897,684,15,13,72,13.21);
    plant(728,732,17,2,4.6,3.57);
    plant(718,746,18,1,17,3.48);
    plant(741,766,6,3,11,2.71);
    plant(828,779,8,3,6,3.31);
    plant(751,749,9,5,1.7,2.45);
    plant(817,750,8,6,3,2.28);
    plant(748,787,5,6,1.8,2.32);
    plant(731,809,7,49,1.7,3.6);
    if(Y<2012){
      if(Y>=1974)plant(798,838,5,9.1,4.16,6.75);
      plant(727,852,9,66,5.16,9.46);
      plant(778,867,12,78,4.1,9.94);
      plant(913,778,6,5,21,9.7);
      if(Y>=1974)plant(882,736,6,2,31,11.08);
      plant(930,708,21,28,107,11.48);
    }
  }
  if(Y>=1956){
    plant(546,454,8,8,34,9.4);
    plant(585,476,6,12,13,4.6);
    plant(558,430,7,24,4,6.4);
  }
  if(Y>=1959&&Y<1974){
    plant(710,37,12,4,128,7.4);
    plant(707,177,5,7,19,7.9);
    plant(805,176,6,15,28,6.33);
    plant(746,74,13,3,49,2.3);
  }
  if(Y>=1974)plant(125,1112,6,6,36,5.5);
  if(Y>=1986)plant(236,1182,5,13,7,5.4);
  if(Y>=2004)plant(207,1333,5,4,8,4.27);
  for(const {x,y,a,w,d,ty,seed} of scene.homes){
    if(ty==='shed'||ty==='block'||x< -440||x>1930||y< -895||y>1740)continue;
    if(hash(1771*seed)>.45)continue;
    const dx=(hash(seed*478)-.5)*w,dy=d*.5+5.4+hash(seed*468)*4.41;
    const cx=x+Math.cos(a)*dx-Math.sin(a)*dy,cy=y+Math.sin(a)*dx+Math.cos(a)*dy;
    const h=2.1+hash(seed*784)*5.19;
    if(Y<1974&&cx>716&&cx<790&&cy>8&&cy<177)continue;
    if(cx>745&&cx<900&&cy>679&&cy<803)continue;
    tree(cx,cy,h,h*.41,seed*4,Math.floor(hash(seed*152)*7));
  }
  for(const road of scene.lines){
    if(road.k!=='river')continue;
    const p=road.p,rel=18;
    for(let i=2;i<p.length;i+=2){
      const u=p[i-2],v=p[i-1],dx=p[i]-u,dy=p[i+1]-v;
      const d=Math.hypot(dx,dy);
      for(let j=0;j<Math.floor(d/4.1);j++){
        const random=rng(atGrid(u,v,13031+j*85483));
        const t=(j+.25)*4.1/d,r=(random()*rel+9.8)*(random()>.45?1:-1);
        const x=u+dx*t+r*dy/d,y=v+dy*t-r*dx/d;
        if(x>533&&x<582&&y>-469&&y< -388)continue;
        const h=(random()<.65?6.2:2.58)*(1+random()*1.21);
        tree(x,y,h,h*.43,Math.round(random()*174582));
      }
    }
  }
  function tileAt(x,y){
    const j=Math.floor((x+800)/stride),k=Math.floor((2000-y)/stride);
    return j<0||j>=16||k<0||k>=16?null:scene.grid[j+k*16];
  }
  const trees=new Set(),power=linesOfTowers(Y);
  for(const v of scene.trees){
    if(v.seed===634404||v.seed===634403){trees.add(v);continue}
    if(inPark(v.x,v.y,Y))continue;
    if(brushesTower(v,power)||obstructsPath(v,Y))continue;
    // Leave the five arch faces and the two low river views legible.
    // Keep the riverside path and railway clear of tree crowns.
    if(v.y< -286&&v.y> -546&&v.x>485&&v.x<709){
      const x=(v.x-626.68)*.96055-(v.y+359.25)*.27816,y=(v.y+359.25)*.96055+(v.x-626.68)*.27816;
      if(Y>=1849&&Math.abs(x)<46&&Math.abs(y)<9)continue;
      if(Y>=1849&&Math.abs(x-.21*y)<29&&y> -67&&y<8&&v.h>3.2)continue;
      const u=(v.x-552)*.84805-(v.y+473)*.52992,t=(v.y+473)*.84805+(v.x-552)*.52992;
      if(Math.abs(u)<27&&Math.abs(t)<12)continue;
      if(u> -43&&u< -12&&t>6&&t<18)continue;
      if(u>3&&u<42&&t>=7&&t<55&&v.h>3.6){
        v.r*=3.6/v.h;
        v.h=3.6;
      }
      if(Math.abs(u)<24&&t> -56&&t< -8&&v.h>4.1)continue;
    }
    if(Y>=1963&&v.x>119&&v.x<177&&v.y>817&&v.y<872){
      const x=(v.x-149.7)*.68962-(v.y-841.7)*.72417,y=(v.x-149.7)*.72417+(v.y-841.7)*.68962;
      if(x> -28&&x<29&&y> -15&&y<16)continue;
    }
    if(Y>=2007&&v.x>137&&v.x<152&&v.y>1147&&v.y<1175){
      if((v.seed>=311117&&v.seed<=311120)||v.seed===312155)trees.add(v);
      continue;
    }
    if(Y>=1991&&v.x>600&&v.x<683&&v.y< -559&&v.y> -747)continue;
    if(Y>=1928&&Y<1959&&v.x>546&&v.x<619&&v.y< -590&&v.y> -716){
      if(Y>=1939&&v.x>548&&v.x<579&&Math.abs(v.y+640)<13)continue;
      if(v.x>565&&v.y> -627)continue;
      if(Y>=1932&&v.x>572-.174*(v.y+630))continue;
    }
    if(Y>=1956&&v.x>543&&v.x<608&&v.y>433&&v.y<503){
      const dx=v.x-575,dy=v.y-458;
      const u=.173648*dx+.984808*dy,t=.173648*dy-.984808*dx;
      if(u> -16&&u<36&&t> -21&&t<(u>14?12.5:25.6))continue;
    }
    if(Y>=1939&&v.x>728&&v.x<842&&v.y>748&&v.y<803)continue;
    if(Y>=2019&&v.x>736&&v.x<820&&v.y>726&&v.y<761)continue;
    const t=tileAt(v.x,v.y);
    if(t&&v.x>895&&v.x<1710&&v.y> -100&&v.y<780&&
      t.lines.some(l=>l.k==='path'&&intersects(v.x,v.y,l.p,l.width*.5+.31)))continue;
    if(t&&!roadOrRiver(t,v.x,v.y,.68)&&inland(t,v.x,v.y)&&
      openSpace(t,v.x,v.y,v.x>513&&v.x<887&&v.y> -402&&v.y< -242?Math.max(v.r*1.16,.93):.93))trees.add(v);
  }
  const hedges=new Set();
  for(const h of scene.hedges){
    const x=(h.x+h.x2)*.5,y=(h.y+h.y2)*.5,t=tileAt(x,y);
    if(!t||roadOrRiver(t,x,y,.26)||!inland(t,x,y))continue;
    if(x>867&&x<904&&y>780&&y<813)continue;
    if(x>752&&x<820&&y>747&&y<802&&Y>=1939)continue;
    if(!openSpace(t,x,y,.1)||!openSpace(t,.2*x+.8*h.x,.2*y+.8*h.y,0)||
       !openSpace(t,.2*x+.8*h.x2,.2*y+.8*h.y2,0))continue;
    hedges.add(h);
  }
  scene.trees=Array.from(trees);scene.hedges=Array.from(hedges);
  for(const t of scene.grid){
    t.trees=t.trees.filter(v=>trees.has(v));
    t.hedges=t.hedges.filter(v=>hedges.has(v));
  }
}
