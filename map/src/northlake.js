// North Lake. Local National Grid metres. M28 and M30 surveyed 1959,
// checked against M01 and M06. T21 describes a marshy western edge.
// The earlier shoreline, level and date of the original dam are estimates.
import {inside} from './planting.js';
import {clamp,mix,rng} from './geo.js';

const shore=[-351,880,-335,870,-312,860,-299,871,-291,871,-280,859,-270,851,-250,843,-224,840,
  -206,830,-183,828,-153,832,-132,829,-121,820,-119,810,-108,805,-84,805,-61,800,-24,799,
  -4,808,2,810,13,816,27,823,33,831,43,837,54,844,62,856,72,856,83,852,90,843,
  100,824,106,795,120,767,131,745,153,713,187,671,187,660,182,656,173,652,158,652,
  137,671,132,671,125,663,127,645,113,645,98,652,78,656,70,653,69,645,48,651,
  32,648,2,646,-10,645,-30,647,-49,647,-48,656,-34,667,-45,680,-47,671,-48,661,
  -54,656,-65,641,-98,659,-132,667,-142,688,-159,706,-181,724,-207,738,-225,771,
  -237,783,-252,785,-271,802,-285,813,-284,802,-290,838,-305,849,-321,859,-340,866,-351,878,-351,880];
const east=[34.5,806.2,35,812.4,43.4,819.7,50.2,813.5,44.6,810.2,39.5,803.4,34.5,806.2];
const long=[-242,821,-235,821,-193,811,-196,798,-211,802,-225,811,-242,818,-242,821];
const little=[-258,824,-261,818,-255,808,-246,800,-232,796,-211,801,-224,809,-243,821,-258,824];
const islands=[east,long,little];
const level=16.13;

// The present DTM measures the *filled* site. Hold the water level through
// changes of relief layer. Only blend within a short distance of its bank.
export function distance(x,y,p){
  let d=1e8;
  for(let i=2;i<p.length;i+=2){
    const u=p[i-2],v=p[i-1],a=p[i]-u,b=p[i+1]-v;
    const f=clamp(((x-u)*a+(y-v)*b)/(a*a+b*b));
    d=Math.min(d,(x-u-a*f)**2+(y-v-b*f)**2);
  }
  return Math.sqrt(d);
}
export function lakeGrade(x,y,z,year){
  if(year>=1967||x< -375||x>213||y<616||y>918)return z;
  const within=inside(x,y,shore);
  let h=level;
  if(within){
    for(const p of islands)if(inside(x,y,p))h+=Math.min(distance(x,y,p)*.274,.92);
  }else{
    const d=distance(x,y,shore);
    if(d>25)return z;
    h=mix(h+Math.min(.69,d*.126),z,clamp((d-2)/23));
  }
  if(year>=1960)h=mix(h,z,clamp((year-1960)/6));
  return h;
}

export function northLake(year,{A,L,P,T,boundary}){
  if(year>=1967)return;
  if(year>=1960){
    A('earth',shore,...islands);
    L('track',4.1,[105,860,93,844,89,797,42,742,-68,713,-189,769,-196,788]);
    return;
  }
  const wood=[-467,999,-258,959,-226,891,-137,850,-12,818,72,875,93,858,128,804,
    168,761,252,691,306,644,250,591,151,495,-256,485,-513,581,-467,999];
  A('wood',wood);
  for(const island of islands)A('grass',island);
  A('lake',shore,...islands);
  L('stream',2.04,[-468,910,-422,885,-381,878,-361,880,-350,879]);
  // Retain the rides south of the lake and the path down to the sluice.
  L('path',2.56,[146,815,130,810,139,787,163,743,203,683,187,659,158,646,134,639,
    109,631,53,628,-41,635,-69,642,-106,654,-156,651,-185,649,-208,647,-245,664,
    -279,693,-317,708,-467,720]);
  L('track',2.72,[-295,840,-286,759,-280,690,-277,618,-274,527]);
  L('path',2.12,[-67,642,-48,588,-25,545,21,493]);
  boundary([189,671,191,665,188,659,168,653,157,654],.74,'Fence',0);
  // Use object seeds independent of changes to the housing stock.
  const r=rng(271936);
  for(let i=0;i<4220;i++){
    const x=r()*817-507,y=489+r()*507,h=r()*11+7,seed=i*4172+9293;
    if(!inside(x,y,wood)||inside(x,y,shore)||year>=1950&&y>833-.24*x&&x<20)continue;
    T(x,y,h,h*(.271+.142*r()),seed);
  }
  for(let j=0;j<islands.length;j++){
    const q=islands[j];
    for(let i=2;i<q.length;i+=2){
      const x=(q[i-2]+q[i])*.35+q[4]*.3,y=(q[i-1]+q[i+1])*.35+q[5]*.3;
      if(i%4===2)T(x,y,6+r()*7,3.5+r(),i*78+9992*j);
    }
  }
  const reeds=rng(71200);
  for(let i=0;i<103;i++){
    const x=-262+reeds()*165,y=650+reeds()*169;
    if(!inside(x,y,shore)||distance(x,y,shore)>24)continue;
    P('LakeReeds',x,y,reeds()*6.28,.88+reeds()*.59,level);
  }
  // T21 includes wild *and* kept birds. A sample group shows the scale
  // of a teal. The positions and number of birds are illustrative only.
  if(year>=1936){
    const flock=rng(1030);
    for(const [x,y,n] of [[31,797,13],[-206,790,10],[-164,756,8],[-109,713,6]]){
      for(let i=0;i<n;i++){
        const t=i*2.4,r=.93*Math.sqrt(i);
        P(i%3?'TealDuck':'TealDrake',x+r*1.6*Math.sin(t),y+r*Math.cos(t),-.59+flock()*1.24,.96+flock()*.09,level+.01);
      }
    }
  }
}
