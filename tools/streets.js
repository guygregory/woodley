// Author perspective comparison pictures directly from the site library.
// A fixed eye and target in the same National Grid frame preserve parallax
// exactly, even in a year with no buildings. This camera is for the pictures
// only. Never project an archive plan onto a perspective view.
import * as T from 'three';
import {Town} from '../map/src/town.js';
import {dataFiles,RAD} from '../map/src/geo.js';
import {autoWeather} from '../map/src/collection.js';

const canvas=document.createElement('canvas');
const fragment=`
varying vec3 ray;
uniform vec3 sunlight;
float hash(vec2 xy){
  vec3 v=fract(xy.xyx*vec3(.1031,.103,.0973));
  v+=dot(v,v.yzx+33.33);
  return fract((v.x+v.y)*v.z);
}
float noise(vec2 xy){
  vec2 p=floor(xy),f=fract(xy);
  f=f*f*(3.-2.*f);
  return mix(mix(hash(p),hash(p+vec2(1.,0.)),f.x),
             mix(hash(p+vec2(0.,1.)),hash(p+vec2(1.)),f.x),f.y);
}
void main(){
  vec3 v=normalize(ray);
  float h=max(0.,v.y);
  float glow=max(0.,dot(sunlight,v));
  vec3 mist=vec3(.733,.799,.84);
  vec3 azure=mix(vec3(.193,.414,.677),vec3(.069,.212,.477),h);
  vec3 sky=mix(mist,azure,1.-exp(-5.12*h));
  vec2 q=vec2(12.2,4.11)+v.xz*vec2(.659,.788)/(h+.072);
  float cloud=0.;
  for(int i=0;i<7;i++){
    cloud+=pow(.535,float(i))*(noise(q)-.5);
    q=mat2(1.623,1.367,-1.367,1.623)*q+vec2(.187);
  }
  float c=smoothstep(.024,.479,cloud)*smoothstep(0.,.153,h);
  vec3 vapour=mix(vec3(.62,.721,.793),vec3(1.,.974,.925),smoothstep(.071,.507,cloud+.145*h));
  sky=mix(sky,vapour,c);
  sky+=vec3(.256,.217,.186)*(pow(glow,12.)+.46*pow(glow,137.));
  gl_FragColor=vec4(sky,1.);
  #include <colorspace_fragment>
}`;
const sunDirection=new T.Vector3();
function sky(){
  const dome=new T.Mesh(new T.SphereGeometry(370,38,22),new T.ShaderMaterial({
    uniforms:{sunlight:{value:sunDirection}},
    vertexShader:`varying vec3 ray;
    void main(){
      ray=position;
      gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
    }`,
    fragmentShader:fragment,depthWrite:false,side:T.BackSide}));
  dome.layers.set(1);dome.frustumCulled=false;dome.renderOrder=10000;
  return dome;
}

function glass(town,dome,recipe,W,H){
  const {eye,look,fov=60,water,light=[-817,999,533],far=260}=recipe;
  const camera=town.camera;
  const [x,y,z]=look,[e,n,h]=eye;
  const length=Math.hypot(x-e,y-n,z-h);
  const width=2*length*Math.tan(fov*.5*RAD);
  const px=W/width;
  // Aerial map comparisons need shadows over the complete survey crop.
  // Keep the small ground-level frusta for thin roof and window details.
  const survey=h>200;
  const span=Math.max(29,Math.min(width*.898,survey?924:131));
  const v={x,y,year:town.basis.year,level:z,span,heading:Math.atan2(x-e,y-n)/RAD,pitch:Math.atan2(h-z,length)/RAD};
  camera.fov=2*Math.atan(H/W*Math.tan(fov*.5*RAD))/RAD;
  camera.aspect=W/H;
  camera.near=survey?2:.174;camera.far=Math.max(427,far);
  camera.position.set(e-800,h,400-n);
  camera.up.set(0,1,0);
  camera.lookAt(x-800,z,400-y);
  camera.updateProjectionMatrix();
  camera.updateMatrixWorld(true);
  dome.position.copy(camera.position);
  dome.scale.setScalar(survey?far*.981/370:1);
  sunDirection.fromArray(light).normalize();
  const sun=sunDirection.clone().multiplyScalar(1395);
  const frustum=new T.Frustum().setFromProjectionMatrix(
    new T.Matrix4().multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse));
  const bound=new T.Sphere();
  function visible(ex,ny,rise,r){
    // Allow for shadow-casters above and behind the photographer,
    // especially trees and the reflected face of the opposite bank.
    const d=(ex-e)**2+(ny-n)**2;
    if(d>(far+r)**2)return false;
    if(d<(27+r)**2)return true;
    bound.center.set(ex-800,rise,400-ny);bound.radius=r+18;
    return frustum.intersectsSphere(bound);
  }
  // Match the horizon colour. A short, dense white fog made the far
  // tree crowns look detached from their trunks in the valley.
  town.scene.fog=new T.Fog(0xdee6ec,survey?length*.854:Math.min(62,far*.27),far*.967);
  // Wait for passing traffic to clear the foreground in a street picture.
  // Parked vehicles, trains and the live atlas remain in their own positions.
  const nearLens=(u,t)=>!survey&&(e-u)**2+(n-t)**2<10**2;
  return {W,H,px,v,water,sun,frame:()=>{},map:()=>[x,y],visible,nearLens};
}
async function start(){
  const data=await dataFiles();
  const town=await Town.create(canvas,data);
  const dome=sky();
  town.camera=new T.PerspectiveCamera();
  town.camera.layers.enable(1);
  town.scene.add(dome);
  town.hemi.intensity=1.413;
  town.sun.intensity=3.016;
  const picture=document.createElement('canvas');
  const ctx=picture.getContext('2d');
  window.drawPicture=(id,year,recipe,w=1160,h=706,quality=.925)=>{
    town.dpr=recipe.samples??(w>=1400?1.4:1);
    town.change(year,recipe.weather??autoWeather(id,year));
    town.draw(glass(town,dome,recipe,w,h));
    picture.width=w;picture.height=h;
    ctx.imageSmoothingQuality='high';
    ctx.drawImage(canvas,0,0,w,h);
    return {image:picture.toDataURL('image/webp',quality),...town.stats};
  };
}
start().catch(e=>{console.error(e);window.failed=true});
