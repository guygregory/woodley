import layout from '../data/viaduct.json' with {type:'json'};

// Metric deck cuts for the Blender solids in flyover.py. Keep the same
// positions in 3D, the projected overlays and the planting mask.
const [e,n,z]=layout.origin;
function ranges(name){
  const q=layout[name].path,parts=[];
  for(let i=1;i<q.length;i++){
    const [x,y,h,w]=q[i-1],[u,v,g,t]=q[i];
    parts.push([.5*(x+u)-e,.5*(y+v)-n,Math.hypot(x-u,y-v)+.43,.5*(w+t),Math.max(h,g)+1.11-z,Math.atan2(v-y,u-x)*180/Math.PI]);
  }
  return parts;
}
export const roads={NorthFlyover:ranges('north'),SouthFlyover:ranges('south'),RiverFeeder:ranges('ramp'),
  CurvedSlip:ranges('bend'),BusSlip:ranges('bus')};
export const elevated=new Set([32880819,32880822,153237955,153237959,-15]);

// Keep passengers and road traffic on their own surface. The small
// crossfall is repeated from the section, independent of the land below.
export function motorway(Y,show,add){
  if(Y<1974)return;
  for(const [axis,side] of [['north',1],['south',-1]]){
    const q=layout[axis].path;
    let at=side===1?31.46:12.55,j=0;
    const gaps=[41.17,22.89,57.343,47.733,17.924,44.707,29.343,51.286];
    const colors=[0x395169,0x9e4836,0x74797d,0xe2dfd5,0x616966,0x464143,0xc6c3bb,0x436657];
    for(let i=1;i<q.length;i++){
      const [x,y,h]=q[i-1],[u,v,g]=q[i],d=Math.hypot(u-x,v-y),a=Math.atan2(v-y,u-x);
      while(at<d){
        const index=(j+(side<0?4:0))%8;
        const lane=side*([2,5].includes(index)?-1.922:1.93);
        const X=x+(u-x)*at/d-lane*Math.sin(a),Y0=y+(v-y)*at/d+lane*Math.cos(a);
        const z=h+(g-h)*at/d+.032+lane*(side>0?-.019:.021);
        const car=Y<1995?'Estate':'Car';
        if(show.visible(X,Y0,z,6))add(show.px>1.3?car+'Detail':car,X,Y0,z,a+(side===1?0:Math.PI),1,1,1,colors[index]);
        at+=gaps[index];
        j++;
      }
      at-=d;
    }
  }
}

// Join the generalised surface network at the two surveyed end sections.
// Keep the hard shoulders on the approach. Narrow only the slip towards
// its west merge. In either direction, front of each vehicle is +X.
export function tieIn(id,p,Y,L){
  if(Y<1974)return false;
  switch(id){
    case 85444279:
      L('main',14.84,[...p.slice(0,-2),527.8,-282.47,558.68,-287.8],0,id);
      break;
    case 32880823:
      L('main',14.78,[552.56,-304.6,518.99,-299.03,...p.slice(2)],0,id);
      break;
    case 153237952:
      L('main',8.746,[549.08,-317.65,528.81,-313.91,511.04,-310.33,493.81,-305.23,
        478.89,-299.27,464.35,-292.86,454.5,-288.9],0,id);
      break;
    case 153237958:
      L('main',15.92,[878.71,-270.01,903.43,-263.31,...p.slice(2)],0,id);
      break;
    case 66789138:
      L('main',14.71,[...p.slice(0,-2),873.01,-290.91],0,id);
      break;
    case 239597449:
      L('main',14.71,p,0,id);
      break;
    default:return false;
  }
  return true;
}
