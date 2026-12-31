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
varying float vAboveBase;
`;
const world=`
#include <begin_vertex>
vec4 woodley=vec4(position,1.);
#ifdef USE_INSTANCING
  woodley=instanceMatrix*woodley;
#endif
#if defined(USE_COLOR) && defined(USE_INSTANCING_COLOR)
  if(uv.x>1920.)vColor.rgb=color.rgb;
#endif
vAboveBase=position.y;
vScene=(modelMatrix*woodley).xyz;
vDesign=uv;`;
// A line on a repeating grid. When its spacing becomes sub-pixel the
// result converges to its coverage instead of flashing as the camera moves.
const relief=`
float seam(float unit, float width, float footprint) {
  float d=abs(fract(unit+.5)-.5);
  float edge=max(footprint*.48,.003);
  float c=clamp((width*.5+edge-d)/(2.*edge),0.,1.);
  c=min(c,width/(2.*edge));
  return mix(c,width,smoothstep(.26,.78,footprint));
}
`;
const surface=`
float bandId=floor((vDesign.x+128.)/256.);
float typeId=mod(bandId,8.);
vec2 uvLocal=vec2(vDesign.x-256.*bandId,vDesign.y);
vec2 gpos=vScene.xz+vScene.y*vec2(.349,.817);
vec2 metre=max(fwidth(uvLocal),vec2(.0001));
float viewScale=length(fwidth(vScene));
float crisp=1.-smoothstep(.049,.27,viewScale);
float grain=hash21(floor(gpos*38.))-.5;
float field=noise2(gpos*.92)-.5;
float patina=noise2(gpos*3.44)-.5;
float visibility=1.-smoothstep(.23,1.12,viewScale);
float dryBase=smoothstep(.015,.71,vAboveBase+field*.24);
if (typeId>.5 && (typeId<2.5 || (typeId>3.5 && typeId<4.5))) {
  bool clay=typeId>=1.5&&typeId<2.5;
  bool slate=typeId>3.5;
  // English stock brick with a 10 mm joint. Plain tiles and slate have
  // a shorter visible gauge than the length of the tile under the lap.
  vec2 size=slate?vec2(.251,.178):clay?vec2(.166,.11):vec2(.225,.075);
  vec2 course=uvLocal/size;
  course.x+=mod(floor(course.y),2.)*.5;
  vec2 footprint=metre/size;
  vec2 cell=floor(course);
  float unitNoise=hash21(cell)-.5;
  float second=hash21(cell+151.6)-.5;
  float individual=1.-smoothstep(.52,2.,max(footprint.x,footprint.y));
  if (clay||slate) {
    float overlap=seam(course.y,.107,footprint.y);
    float lip=seam(course.y-.108,.069,footprint.y);
    float gap=seam(course.x,.039,footprint.x);
    vec3 change=vec3(.35*unitNoise+.058*second,.31*unitNoise,.27*unitNoise-.073*second);
    diffuseColor.rgb*=1.+change*individual;
    diffuseColor.rgb*=1.-.55*overlap-.41*gap+.36*lip;
    vec2 st=gpos*vec2(.54,.79);
    float weather=noise2(st)-.5;
    float moss=smoothstep(.16,.67,weather+.51*field+.29*patina);
    diffuseColor.rgb*=1.+(.18*weather+.16*field+.13*patina)*visibility;
    float wash=noise2(uvLocal*vec2(5.4,.737)+floor(course.x)*.15)-.5;
    diffuseColor.rgb*=1.+(.29*wash+.129*patina)*individual;
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.112,.059),moss*.41);
    if(clay)diffuseColor.rgb*=vec3(.864,.934,.962);
  } else {
    float joint=seam(course.y,.122,footprint.y);
    float head=seam(course.x,.041,footprint.x);
    float edge=seam(course.y-.094,.062,footprint.y);
    vec3 base=diffuseColor.rgb;
    // Bed joints stay fine at map scale. Separate warm and overfired
    // faces only when the lens can resolve an individual brick.
    vec3 facing=base*(1.+vec3(.49*unitNoise+.081*second,.455*unitNoise+.24*second,.41*unitNoise+.28*second)*individual);
    vec3 mortar=mix(base,vec3(.422,.366,.286),.73);
    float fired=smoothstep(.409,.5,second)*individual;
    facing*=1.-vec3(.38,.32,.18)*fired;
    float pointing=max(joint,head);
    diffuseColor.rgb=mix(facing,mortar,pointing*.78);
    float runoff=noise2((vScene.xz+vScene.y*.027)*3.86)-.51;
    diffuseColor.rgb*=1.-.26*edge+.088*seam(course.y+.097,.055,footprint.y);
    diffuseColor.rgb*=(1.+(.18*field+.16*patina+.139*runoff)*visibility)*(.73+.27*dryBase);
  }
} else if (typeId>2.5 && typeId<3.5){
  // A pane intercepts different light above its sill and under the eaves.
  diffuseColor.rgb*=.45+.113*field+.1*patina;
} else if (typeId>4.5 && typeId<5.5){
  float gaps=seam(uvLocal.x/.142,.056,metre.x/.142);
  float fibre=noise2(vec2(96.,1.3)*uvLocal);
  float board=hash21(vec2(floor(uvLocal.x/.142),2.))-.5;
  diffuseColor.rgb*=1.-.46*gaps+crisp*(.22*(fibre-.5)+.23*board)+.11*field;
  diffuseColor.rgb*=.81+.19*dryBase;
} else if(typeId>5.5 && typeId<6.5){
  vec2 stem=vScene.xy+vec2(vScene.z*.433,-vScene.z*.581);
  float crown=noise2(gpos*2.28)-.48;
  float spray=noise2(stem*5.152)-.482;
  float leaf=noise2(gpos*11.548)-.503;
  float light=smoothstep(-.083,.147,leaf+spray*.61+.281*grain);
  float sunlitPatch=smoothstep(.01,.273,crown+.66*spray+.481*field);
  float volume=.858+.27*field+.384*crown+.252*spray+.176*sunlitPatch;
  diffuseColor.rgb*=max(.193,volume+(.39*leaf+.343*grain+.61*(light-.41))*crisp);
  diffuseColor.rgb+=vec3(.021,.014,.003)*max(0.,crown+field+leaf*crisp);
  // At close range allow gaps at the rim of a spray. The coherent
  // branch mass is left intact in the middle distance for stability.
  if(crisp>.081){
    float rim=1.-abs(dot(normalize(vNormal),normalize(vViewPosition)));
    if(grain*.68+spray*.88+leaf*.95<-.866+.461*rim*crisp)discard;
  }
} else {
  diffuseColor.rgb*=1.+(.061*patina+.049*field)*visibility;
}
diffuseColor.rgb*=1.+grain*.098*crisp;
`;

// Reflect the sky and nearby trees. Use the same surroundings for neighbouring
// panes and keep the treeline anchored to the building as the year changes.
const light=`
vec3 wn=inverseTransformDirection(normal,viewMatrix);
if (typeId>2.5 && typeId<3.5){
  vec3 incident=isOrthographic?inverseTransformDirection(vec3(0.,0.,-1.),viewMatrix):normalize(vScene-cameraPosition);
  vec3 reflected=reflect(incident,wn);
  float grazing=pow(1.-max(0.,dot(-incident,wn)),3.);
  float pane=dot(vScene.xz,vec2(-wn.z,wn.x));
  vec2 street=vec2(pane*.207,vScene.y*.17)+vec2(dot(reflected.xz,vec2(-wn.z,wn.x))*3.,reflected.y*2.);
  float high=clamp(.26+.125*vAboveBase+.67*reflected.y,.0,1.);
  float cloud=noise2(street*vec2(.63,1.62));
  float canopy=noise2(street*vec2(1.,.39))*.59+noise2(street*2.67)*.26+.081*field;
  float sky=smoothstep(canopy-.061,canopy+.06,high);
  vec3 trees=mix(vec3(.057,.092,.079),vec3(.19,.205,.179),canopy);
  vec3 airy=mix(vec3(.271,.39,.49),vec3(.61,.678,.73),cloud);
  vec3 sceneLight=mix(trees,airy,sky);
  // A darker room behind the lower lights, with a broken reflection of
  // the tree canopy. Window normals are measured in world space.
  float shade=smoothstep(.03,.86,noise2(vec2(pane*.83,vScene.y*.317)));
  float glimmer=smoothstep(.66,.87,noise2(street*vec2(3.31,8.63)));
  outgoingLight*=.57+.36*shade;
  sceneLight=mix(sceneLight,trees,.49*glimmer*crisp);
  float horizon=1.-smoothstep(.004,.021,abs(high-canopy));
  vec3 glint=vec3(.014,.016,.019)*horizon;
  outgoingLight+=sceneLight*(.237+.451*grazing)+glint;
} else if(typeId>5.5 && typeId<6.5) {
  outgoingLight+=diffuseColor.rgb*.079*max(0.,-wn.y);
} else if(typeId>1.5 && typeId<4.5) {
  outgoingLight+=vec3(.011,.012,.014)*pow(max(0.,wn.y),4.);
}
`;

export function architecture(){
  const m=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide});
  m.onBeforeCompile=shader=>{
    shader.vertexShader=vertex+shader.vertexShader.replace('#include <begin_vertex>',world);
    shader.fragmentShader=vertex+noise+relief+shader.fragmentShader
      .replace('#include <color_fragment>','#include <color_fragment>\n'+surface)
      .replace('#include <opaque_fragment>',light+'\n#include <opaque_fragment>');
  };
  m.customProgramCacheKey=()=> 'woodley-metre-v4';
  return m;
}

const land=`
vec2 p=vScene.xz;
float green=smoothstep(.005,.069,diffuseColor.g-diffuseColor.r)*(1.-smoothstep(-.025,.097,diffuseColor.b-diffuseColor.r));
float water=smoothstep(.031,.157,min(diffuseColor.g,diffuseColor.b)-diffuseColor.r);
float grain=hash21(floor(p*31.0))-.5;
float viewScale=length(fwidth(p));
float detail=1.-smoothstep(.132,.58,viewScale);
float field=noise2(p*.045)-.5;
float rough=noise2(p*.468)-.5;
float broken=noise2(p*1.876)-.5;
float fine=noise2(p*8.832)-.5;
float cover=field*.257+rough*.175+broken*.154;
diffuseColor.rgb*=1.+cover*(.49+green*.62)+((.135+green*.11)*grain+(.13+green*.18)*fine)*detail;
if(green>.02&&water<.6) {
  float band=sin(.87*p.y+.287*p.x+.5*field);
  float sun=clamp(.32+field+.57*broken+.257*band,0.,1.);
  diffuseColor.rgb+=green*vec3(.039,.017,.002)*sun;
  diffuseColor.rgb*=mix(vec3(1.),vec3(.838,.93,.815),green);
  float tufts=noise2(p*vec2(14.735,8.56)+broken)-.46;
  float dry=smoothstep(.061,.476,.428*rough+field+.36*fine);
  diffuseColor.rgb*=1.+green*detail*(.366*tufts+.127*broken);
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.451,.386,.127),dry*green*.25);
}else if(water<.05){
  float aggregate=noise2(p*18.2)-.5;
  float worn=smoothstep(.17,.72,field+rough*.76+broken*.49);
  diffuseColor.rgb*=1.+(.16*aggregate+.21*(worn-.38))*detail;
}
if(water>.05) {
  vec3 flow=mix(vec3(.032,.06,.049),vec3(.075,.154,.155),.57+field);
  diffuseColor.rgb=mix(diffuseColor.rgb,flow,water*.922);
}
`;
const reflectionUniforms=`
uniform sampler2D riverMap;
uniform mat4 riverProjection;
uniform float riverStrength;
uniform vec2 riverPixel;
`;
const reflection=`
// Surface colour remains in shadow. The reflected sky and faces of the
// dated models bring light back under a bridge. Use restrained, stationary
// wavelets in east/north metres so a date change doesn't move the water.
if (water>.018) {
  vec3 eye=isOrthographic?normalize(vec3(viewMatrix[0].z,viewMatrix[1].z,viewMatrix[2].z)):normalize(cameraPosition-vScene);
  float grazing=1.-abs(eye.y);
  float fresnel=.277+.621*pow(grazing,1.88);
  vec2 rippleSpace=p*vec2(.98,3.841)+rough*.87;
  float ripple=noise2(rippleSpace)-.5;
  float glint=noise2(rippleSpace*2.934)-.5;
  vec3 sky=mix(vec3(.198,.331,.459),vec3(.617,.675,.737),
               smoothstep(-.059,.423,field+.22*rough+.066*ripple));
  vec3 reflected=sky;
  if (riverStrength>.001) {
    vec4 q=riverProjection*vec4(vScene,1.);
    vec2 ruv=.5+.5*q.xy/q.w;
    vec2 offset=vec2(.38*ripple+.26*glint,.56*ripple+glint*.414+.51*broken);
    vec2 sampleAt=ruv+offset*riverPixel*(.689+6.13*detail);
    vec4 sceneView=texture2D(riverMap,sampleAt);
    vec2 edge=min(1.-sampleAt,sampleAt);
    float strength=smoothstep(.001,.027,min(edge.x,edge.y))*riverStrength;
    // The render target is transparent where the reflected eye sees sky.
    reflected=mix(sky,sceneView.rgb,strength*sceneView.a);
  }
  float crest=pow(clamp(.48+glint+.21*ripple,0.,1.),7.);
  vec3 shimmer=vec3(.173,.191,.201)*crest*detail;
  outgoingLight=mix(outgoingLight,reflected,water*fresnel);
  outgoingLight+=shimmer*water;
}
`;

export function groundMaterial(texture,uniforms){
  const m=new T.MeshLambertMaterial(texture?{map:texture}:{color:0x659e9a,side:T.DoubleSide});
  m.onBeforeCompile=shader=>{
    Object.assign(shader.uniforms,uniforms);
    shader.vertexShader=vertex+shader.vertexShader.replace('#include <begin_vertex>',world);
    shader.fragmentShader=vertex+noise+reflectionUniforms+shader.fragmentShader
      .replace('#include <map_fragment>','#include <map_fragment>\n'+land)
      .replace('#include <opaque_fragment>',reflection+'\n#include <opaque_fragment>');
  };
  m.customProgramCacheKey=()=> 'woodley-land-v4';
  return m;
}
