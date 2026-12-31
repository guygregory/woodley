import {clamp,RAD} from './geo.js';

// This convention is also used for the labels, measuring scale and plan view.
// Heading is the clockwise rotation of the top of screen from true grid north.
// Objects are kept on a common north/east grid when scrubbing years.
export function project(v,W,H,left=0,bottom=0,flat=false){
  const yaw=v.heading*RAD,pitch=(flat?90:v.pitch)*RAD,c=Math.cos(yaw),s=Math.sin(yaw);
  const sin=Math.sin(pitch),cos=Math.cos(pitch);
  const cx=(W+left)/2,cy=(H-bottom)/2;
  const px=Math.min(W-left,(H-bottom)*1.62)/v.span;
  const h=v.level??0;
  function screen(x,y,z=h){
    const u=x-v.x,t=y-v.y;
    return [cx+(u*c+t*s)*px,cy-((-s*u+c*t)*sin+(z-h)*cos)*px];
  }
  function map(x,y,z=h){
    const u=(x-cx)/px,t=((cy-y)/px-(z-h)*cos)/sin;
    return [v.x+c*u-s*t,v.y+s*u+c*t];
  }
  function ground(x,y,level){
    let [e,n]=map(x,y);
    for(let i=0;i<4;i++)[e,n]=map(x,y,level(e,n));
    return [e,n];
  }
  function visible(x,y,z,r){
    const [u,t]=screen(x,y,z),k=r*px;
    return u+k>=0&&t+k>=0&&u-k<=W&&t-k<=H;
  }
  function frame(camera){
    const scale=1/px,d=4650;
    camera.left=-cx*scale;camera.right=(W-cx)*scale;
    camera.top=cy*scale;camera.bottom=-(H-cy)*scale;
    camera.position.set(v.x-800+d*s*cos,h+d*sin,400-v.y+d*c*cos);
    camera.up.set(-s*sin,cos,-c*sin);
    camera.lookAt(v.x-800,h,400-v.y);camera.updateProjectionMatrix();camera.updateMatrixWorld();
  }
  return {v,W,H,s,c,sin,cos,cx,cy,px,screen,map,ground,visible,frame};
}

// The two 1959 water birds are less than half a metre long. Permit
// a close look at the plumage without inflating their physical size.
export const minSpan=5,maxSpan=4600,minPitch=14;
export function limits(view){
  view.x=clamp(view.x,-675,2275);view.y=clamp(view.y,-1080,1880);
  view.heading=((view.heading%360)+360)%360;
  view.pitch=clamp(view.pitch,minPitch,90);view.span=clamp(view.span,minSpan,maxSpan);
  return view;
}
