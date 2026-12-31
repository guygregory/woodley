// Representative train placements, one per scene and track. No claim that a
// particular service was photographed standing at the Loddon crossing.
// Nominal lengths here include the coupling gap, not just the body shell.
import {stationRail} from './station.js';
import {railBed} from './rail.js';
const rev=Math.PI;
const onRoute=[
  [2005,[['DesiroCab',20.34],['DesiroTrailer',20.34],['DesiroTrailer',20.34],['DesiroCab',20.34,rev]]],
  [1993,[['VepCab',20.12],['VepTrailer',20.12],['VepTrailer',20.12],['VepCab',20.12,rev]]],
  [1982,[['Second',19.68],['Buffet',19.68],['Brake',19.68,rev]]],
  [1965,[['TadMotor',18.38],['TadCentre',18.38],['TadTrailer',20.01,rev]]],
  [1939,[['BilMotor',19.735],['BilTrailer',19.735,rev]]],
];
const steam=[
  [1928,[['U',11.72],['UTender',6.06],...Array(3).fill(['UCoach',19.58])]],
  [1884,[['Stirling',10.16],['StirlingTender',6.04],...Array(4).fill(['StirlingCoach',10.55])]],
  [1849,[['Early',7.19],['EarlyTender',4.12],...Array(4).fill(['EarlyCoach',7.09])]]
];
const stock=(list,y)=>list.find(([date])=>date<=y)?.[1];

// Match the slightly different centre lines on each side of the brick
// arches. Distances run east from the centre of the river.
const tracks=[
  [[574.1,-346.1],[611.9,-356.8],[655.3,-369.6],[780.3,-406.6]],
  [[575.8,-342.5],[612.1,-353.1],[656.3,-365.5],[781.1,-403.4]]
];
function river(d,side){
  const p=tracks[side<0?0:1],x=626.68+.9612*d;
  const j=x<p[1][0]?0:x<p[2][0]?1:2;
  const [a,b]=p[j],[u,v]=p[j+1];
  return [x,b+(x-a)*(v-b)/(u-a),railBed(x),Math.atan2(v-b,u-a)];
}
export function trains(Y,visible,add){
  if(Y<1849)return;
  function place(route,units,x,side){
    let offset=x;
    for(const [type,length,turn=0] of units){
      const [e,n,z,a]=route(offset-side*length*.5,side);
      if(visible(e,n,z+2,18)){
        const key=type==='U'&&Y<1948?'Southern':type;
        add('Rail'+key,e,n,z+.154,a+(side<0?rev:0)+turn);
      }
      offset-=side*length;
    }
  }
  if(Y<1965)place(river,stock(steam,Y),Y<1884?-4:-19,-1);
  if(Y>=1939)place(river,stock(onRoute,Y),Y<1965?12:29,1);
  // V38 places a yellow cab at the Reading end. Hold its position across
  // time to compare cab shapes. V51 records a London-bound example of
  // the later design, not the direction of every train of that type.
  if(Y>=1986)place(stationRail,stock(onRoute,Y),-28.41,-1);
}
