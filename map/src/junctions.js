// Detailed, present-day positions from the 29 December extract. See
// tools/landscape/junctions.py, research/valley.md, T09 §3.2.3 and P04.
// The display dates refer to photographs and reports, not installation.
import data from '../data/junctions.json' with {type:'json'};

export function section(id,year){
  const road=data.ways[id];
  return road&&year>=(road.oneway?2021:2016)?road:null;
}
export function pavedWidth(road,width){
  return road?.oneway?road.lanes*(road.lanes>2?3.22:3.56):width;
}

// Offset a polyline to the left of the direction of travel. Interpolate
// along normals so the lane marks follow the curves of the ring.
function offset(p,d){
  const out=[];
  for(let i=0;i<p.length;i+=2){
    const a=Math.max(i-2,0),b=Math.min(i+2,p.length-2);
    const dx=p[b]-p[a],dy=p[b+1]-p[a+1],r=d/(Math.hypot(dx,dy)||1);
    out.push(p[i]-r*dy,p[i+1]+r*dx);
  }
  return out;
}
export function roadFurniture(year,lines,prop){
  if(year<2016)return;
  for(const {i,width} of lines){
    const road=section(i,year);
    if(!road)continue;
    for(const [,kind,x,y,a] of road.fixtures){
      const place=(name,u,v,delta=0)=>prop(name,x+u*Math.cos(a)-v*Math.sin(a),
        y+u*Math.sin(a)+v*Math.cos(a),a+delta);
      if(kind==='traffic_signals'){
        place('TrafficLights',.79,width/2+.52);
        if(road.oneway)place('TrafficLights',1,-width/2-.52);
      }else if(road.oneway){
        for(const s of [-1,1])for(const u of [-3.1,3.1]){
          place('CrossingRail',u,s*(width/2+.69));
        }
      }
    }
  }
  if(year>=2021)for(const [,x,y] of data.bus)prop('BusStop',x,y,-.22);
}

const paint='#eeecdc';
export function markings(c,road,{p,width:w},detail,{outline,rect,local}){
  const n=road.lanes;
  if(road.oneway){
    for(let j=1;j<n;j++)outline(c,offset(p,(.5-j/n)*w),.123,paint,[1.92,3.52]);
  }else outline(c,p,.146,paint,[3,6]);
  if(!detail)return;
  const arrow=commands=>{
    if(commands.includes('through')){
      outline(c,[-3,0,1.35,0],.212,paint);
      outline(c,[.46,.497,1.41,0,.46,-.497],.249,paint);
    }
    for(const d of [-1,1]){
      if(!commands.includes(d===1?'left':'right'))continue;
      outline(c,[-3,0,-.807,0,.133,.896*d],.224,paint);
      outline(c,[-.714,.91*d,.15,.933*d,.146,.19*d],.236,paint);
    }
  };
  for(const [,kind,x,y,a] of road.fixtures){
    local(c,x,y,a);
    if(kind==='traffic_signals'){
      const k=road.oneway?1:.5;
      rect(c,0,(1-k)*w*.5,.252,w*k,paint);
      if(road.oneway&&road.arrows)road.arrows.split('|').forEach((turn,i)=>{
        local(c,-5.197,w*(.5-(i+.5)/n));arrow(turn);c.restore();
      });
    }else{
      // Toucan crossing, with staggered refuges between carriageways.
      for(const d of [-1,1]){
        outline(c,[1.527*d,-w*.5,1.527*d,w*.5],.219,paint,[.242,.53]);
        rect(c,0,d*(w*.5+.504),3.11,.865,'#b5755e');
      }
    }
    c.restore();
  }
}
