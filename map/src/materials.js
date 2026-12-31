import {fresh} from './files.js';
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';

export async function modelLibrary(inventory,base){
  const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  const result=new Map();
  await Promise.all(['landmarks','streets'].map(async id=>{
    const path=fresh('map/models/'+id+'.glb');
    const {scene}=await loader.loadAsync(base?new URL(path,base).href:path);
    scene.updateMatrixWorld(true);
    scene.traverse(node=>{
      if(!node.isMesh)return;
      const key=inventory.dimensions[node.name]?node.name:node.parent.name;
      if(!inventory.dimensions[key])throw new Error('Unknown Blender asset '+key);
      const g=node.geometry.clone();
      // Meshopt may use scaled integer positions. Materialise the node
      // transform in floating point before applying the survey placement.
      for(const k of ['position','normal']){
        const a=g.getAttribute(k),v=new Float32Array(a.count*3);
        for(let i=0;i<a.count;i++){v[i*3]=a.getX(i);v[i*3+1]=a.getY(i);v[i*3+2]=a.getZ(i)}
        g.setAttribute(k,new T.BufferAttribute(v,3));
      }
      g.applyMatrix4(node.matrixWorld);
      g.computeBoundingBox();g.computeBoundingSphere();
      const size=g.boundingBox.getSize(new T.Vector3());
      const [w,d,h]=inventory.dimensions[key];
      if(Math.max(Math.abs(w-size.x),Math.abs(h-size.y),Math.abs(d-size.z))>.035)
        throw new Error('Scale check failed for '+key);
      result.set(key,g);
    });
  }));
  if(result.size!==Object.keys(inventory.dimensions).length)throw new Error('Incomplete model library');
  return result;
}

// The metre-based UV bands encode brick, pantile, glass, sheet roofing,
// timber and foliage in a single colour-preserving Blender material.
const noise=`
float hash21(vec2 p) {
  vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
  p3+=dot(p3,p3.yzx+33.33);
  return fract((p3.x+p3.y)*p3.z);
}
float noise2(vec2 p) {
  vec2 i=floor(p),f=fract(p);
  f=f*f*(3.-2.*f);
  return mix(mix(hash21(i),hash21(i+vec2(1,0)),f.x),
             mix(hash21(i+vec2(0,1)),hash21(i+1.),f.x),f.y);
}
`;
const vertex=`
varying vec3 vScene;
varying vec2 vDesign;
`;
const world=`
#include <begin_vertex>
vec4 woodley=vec4(position,1.);
#ifdef USE_INSTANCING
  woodley=instanceMatrix*woodley;
#endif
vScene=(modelMatrix*woodley).xyz;
vDesign=uv;`;
const surface=`
float typeId=floor((vDesign.x+128.)/256.);
vec2 uvLocal=vec2(vDesign.x-256.*typeId,vDesign.y);
vec2 gpos=vScene.xz+vScene.y*vec2(.3,.87);
float grain=hash21(floor(gpos*19.));
float crisp=1.-smoothstep(.08,.31,length(fwidth(gpos)));
if (typeId>.5 && typeId<2.5) {
  bool clay=typeId>=1.5;
  vec2 course=uvLocal/(clay?vec2(.214,.298):vec2(.254,.106));
  course.x+=mod(floor(course.y),2.)*.5;
  vec2 within=fract(course);
  float variation=hash21(floor(course))-.5;
  float edge=smoothstep(.018,.075,within.y);
  float mortar=1.-edge*smoothstep(.01,.061,within.x);
  float line=smoothstep(.77,.99,within.y);
  float tile=1.+variation*.23-mortar*.27+line*.13;
  float brick=1.+variation*.24+mortar*.28;
  diffuseColor.rgb*=mix(1.,clay?tile:brick,crisp);
  diffuseColor.rgb*=.955+.085*noise2(gpos*1.2);
} else if (typeId>2.5 && typeId<3.5){
  float shine=clamp(.06*vScene.y,.0,.74);
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.41,.56,.62),.09+shine*.24);
  diffuseColor.rgb+=.027*noise2(gpos*.87);
} else if (typeId>3.5 && typeId<5.5){
  float strips=1.-smoothstep(.0,.08,fract(typeId>4.5?uvLocal.y*5.5:uvLocal.x*3.2));
  diffuseColor.rgb*=1.-.2*strips*crisp;
} else if(typeId>5.5 && typeId<6.5){
  float mottling=(noise2(gpos*1.83)-.45)*.4;
  diffuseColor.rgb*=1.+mottling+crisp*(grain-.47)*.35;
}
diffuseColor.rgb*=1.+(grain-.5)*.064*crisp;
if(typeId>1.5&&typeId<2.5)diffuseColor.rgb*=vec3(.8,.86,.88);

`;

export function architecture(){
  const m=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide});
  m.onBeforeCompile=shader=>{
    shader.vertexShader=vertex+shader.vertexShader.replace('#include <begin_vertex>',world);
    shader.fragmentShader=vertex+noise+shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+surface);
  };
  m.customProgramCacheKey=()=> 'woodley-metre-v2';
  return m;
}

const land=`
vec2 p=vScene.xz;
float green=smoothstep(.006,.085,diffuseColor.g-diffuseColor.r);
float water=smoothstep(.02,.127,min(diffuseColor.g,diffuseColor.b)-diffuseColor.r);
float grain=hash21(floor(p*16.0));
float viewScale=length(fwidth(p));
float detail=1.-smoothstep(.21,.78,viewScale);
float cover=(noise2(p*.087)-.5)*.13+(noise2(p*.38)-.5)*.123+(noise2(p*.025)-.5)*.17;
diffuseColor.rgb*=1.+cover*(.49+green*.62)+(.063+green*.16)*(grain-.5)*detail;
diffuseColor.rgb+=vec3(.012,.005,.0)*(green*.68)*noise2(p*1.67);
if(water>.05) {
  float ripple=pow(noise2(p*vec2(1.51,8.1)),3.);
  diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*(.76+.36*noise2(p*.114))+
                          (vec3(.071,.097,.09)*ripple)*detail,water);
}
`;
export function groundMaterial(texture){
  const m=new T.MeshLambertMaterial({map:texture});
  m.onBeforeCompile=shader=>{
    shader.vertexShader=vertex+shader.vertexShader.replace('#include <begin_vertex>',world);
    shader.fragmentShader=vertex+noise+shader.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n'+land);
  };
  m.customProgramCacheKey=()=> 'woodley-land-v1';
  return m;
}
