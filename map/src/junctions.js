// Detailed, present-day positions from the 29 December extract. See
// tools/landscape/junctions.py, research/valley.md, T09 §3.2.3 and P04.
// The display dates refer to photographs and reports, not installation.
import data from '../data/junctions.json' with {type:'json'};

// Keep the same centre lines between dated observations. J16 shows the
// central road and signals in July 2007. T09 §3.2.3 describes the later
// crossing details. Blue-arrow islands at the north junction use J15.
// Data for earlier years is generalised from the M22 linework.
const early={},after={},north={};
for(const [i,road] of Object.entries(data.ways)){
  if(!road.oneway)continue;
  early[i]={oneway:true,lanes:2,fixtures:[]};
  after[i]={...road,arrows:null,fixtures:road.fixtures.filter(([,k])=>k==='traffic_signals')};
}
const northIds=[55338996,116176950,2972871,224543232,224543239,153237962,153237964,
  2972897,1140185980,32554613,116545584,32554612,1140185979];
for(const i of northIds)north[i]={oneway:true,lanes:2,fixtures:[]};
north[224543232]={oneway:true,lanes:2,arrows:'through|through;right',
  fixtures:[[0,'traffic_signals',835.517,-375.488,.761]]};
north[224543239]={oneway:true,lanes:2,arrows:'through|through',
  fixtures:[[0,'traffic_signals',830.42,-372.575,.775]]};
north[153237964]={oneway:true,lanes:2,arrows:null,
  fixtures:[[0,'traffic_signals',867.52,-341.038,-1.112]]};
north[153237962]={oneway:true,lanes:2,arrows:null,
  fixtures:[[0,'traffic_signals',856.756,-373.913,2.473]]};
north[116545584]={oneway:true,lanes:2,arrows:null,
  fixtures:[[0,'traffic_signals',885.825,-377.261,3.105]]};

const divided=new Set([85444279,32880823,153237958,66789138,239597449,153237952]);
const motorway={oneway:true,lanes:2,carriageway:true,fixtures:[]};
export function section(id,year){
  if(year>=1974&&divided.has(id))return motorway;
  if(year>=2016&&north[id])return north[id];
  const road=data.ways[id];
  if(!road)return null;
  if(!road.oneway)return year>=2016?road:null;
  if(year>=2021)return road;
  if(year>=2007)return after[id];
  return year>=1974?early[id]:null;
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
  if(year<2007)return;
  // The overhead signal type on the near arm is already present in J16.
  // The precise cantilever and the other placements are illustrative.
  if(year>=2016){
    for(const [x,y,a] of [
      [854.697,-362.759,-.851],[864.961,-373.256,-1.459],[877.408,-351.764,2.678],
      [882.776,-370.123,-2.531],[843.481,-389.854,-.793],[864.665,-344.502,2.708]]){
      prop('Refuge',x,y,a);
    }
    prop('BlueDirections',854.376,-340.749,.063);
    prop('KeepLeft',856.877,-367.886,-.755);
    prop('KeepLeft',873.111,-360.171,2.346);
    prop('KeepLeft',846.671,-383.591,-.769);
    for(const [x,y,a] of [[854.162,-330.48,1.629],[827.116,-393.419,1.146],
      [789.837,-493.372,1.302],[802.19,-456.357,1.27],[778.773,-527.772,1.255],
      [850.483,-380.646,.584],[898.998,-372.821,-.27]]){
      prop('TwinLamp',x,y,a);
    }
    for(const [x,y,a] of [[824.68,-372.85,.79],[844.062,-340.544,1.627],
      [876.609,-338.662,-1.082],[862.543,-393.771,3.101]]){
      prop('TallLamp',x,y,a);
    }
  }
  if(year>=2022){
    prop('WarningPlate',633.37,-545.89,.804);
    prop('TallLamp',633.37,-545.89,2.369);
    prop('TallLamp',654.79,-545.748,-.709);
    prop('TallLamp',597.758,-497.991,-.642);
  }
  for(const [x,y,a] of [[763.471,-612.517,-1.624],[764.582,-581.187,-1.477],
    [764.817,-648.162,-1.466],[771.995,-698.082,1.516]]){
    prop('TwinLamp',x,y,a);
  }
  for(const [x,y,a] of [[743.071,-580.868,.481],[807.507,-610.811,-1.451],
    [724.393,-638.778,1.399],[749.655,-659.895,2.911],[791.522,-652.84,2.514],
    [785.613,-561.577,-1.156],[760.402,-682.314,1.898],[694.813,-594.796,.618]]){
    prop('TallLamp',x,y,a);
  }
  for(const [x,y,a] of [[771.027,-539.034,2.986],[782.356,-681.796,.192],
    [747.649,-679.803,.392],[837.794,-612.943,-1.858],[690.031,-594.196,.78]]){
    prop('Refuge',x,y,a);
  }
  // Shorten the runs at the noses of islands. The printed line includes
  // bends, so a constant offset from a crossing can run into the next lane.
  const nearby=lines.filter(l=>l.flag!==1&&['street','main','lane','service'].includes(l.k)&&
    l.p.some((x,j)=>!(j%2)&&x>600&&x<975&&l.p[j+1]> -760&&l.p[j+1]< -296));
  function verge(x,y,r){
    for(const {p,width} of nearby){
      const limit=width*.5+r;
      for(let j=2;j<p.length;j+=2){
        const a=p[j-2],b=p[j-1],u=p[j]-a,v=p[j+1]-b;
        if(x<a+Math.min(0,u)-limit||x>a+Math.max(0,u)+limit||
           y<b+Math.min(0,v)-limit||y>b+Math.max(0,v)+limit)continue;
        const t=Math.max(0,Math.min(1,((x-a)*u+(y-b)*v)/(u*u+v*v||1)));
        if((x-a-t*u)**2+(y-b-t*v)**2<limit*limit)return false;
      }
    }
    return true;
  }
  for(const {i,width} of lines){
    const road=section(i,year);
    if(!road)continue;
    for(const [,kind,x,y,a] of road.fixtures){
      const c=Math.cos(a),s=Math.sin(a);
      const point=(u,v)=>[x+u*c-v*s,y+u*s+v*c];
      const place=(name,u,v)=>{
        const guard=name==='CrossingRail';
        for(const d of [0,.24,.471,.71]){
          const side=v+Math.sign(v)*d;
          if(guard){
            if(!verge(...point(u-1,side),.106)||!verge(...point(u+1,side),.106))continue;
          }else if(!verge(...point(u,side),.195))continue;
          prop(name,...point(u,side),a);
          break;
        }
      };
      if(kind==='traffic_signals'){
        if(i!==224543232)place('TrafficLights',.79,width/2+.52);
        if(i===55338999)place('SignalArm',-.076,width/2+.922);
        if(road.oneway&&i!==224543239)place('TrafficLights',1,-width/2-.52);
      }else if(road.oneway){
        for(const s of [-1,1])for(const u of [-5.361,-3.301,3.301,5.361]){
          place('CrossingRail',u,s*(width/2+.69));
        }
      }
    }
  }
  if(year>=2021)for(const [,x,y] of data.bus)prop('BusStop',x,y,-.22);
}

const paint='#eeecdc';
export function markings(c,road,{p,width:w,i},detail,{outline,rect,local}){
  const n=road.lanes;
  if(road.carriageway){
    outline(c,p,.171,'#e7e3d4',[2.961,6.075]);
    for(const s of [-1,1]){
      const trim=i===153237952?p.slice(0,-4):p;
      outline(c,offset(trim,s*4.109),.18,'#e6e2d2');
      if(detail&&i!==153237952)outline(c,offset(p,s*(w*.5-.15)),.249,'#8e8b7f');
    }
    return;
  }
  if(detail&&road.oneway&&p.length>=8){
    // A thin road edging only on longer approaches, free of junctions.
    for(const s of [1,-1])outline(c,offset(p.slice(2,-2),s*(w*.5-.291)),.105,'#d5d0bb');
  }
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
  if(i===224543232||i===224543239){
    local(c,p[2],p[3],i===224543232?.658:.857);
    for(const s of [-1,1]){
      local(c,1.783,1.694*s);arrow(i===224543239?'through':s>0?'through':'right');c.restore();
    }
    c.restore();
  }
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
