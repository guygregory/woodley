// Short-range occlusion for close-ups. A single depth buffer
// includes the current year's terrain, temporary fittings and Blender meshes.
// Never store a later shadow (e.g. from a roof panel) in a shared texture.
import * as T from 'three';

const vertexShader=`
void main(){gl_Position=vec4(position.xy,0.,1.);}
`;
const fragmentShader=`
uniform sampler2D colour;
uniform highp sampler2D depthMap;
uniform vec2 pixel;
uniform float scaleZ;
uniform vec2 lens;
float dz;
uniform float radius;
uniform float fade;
float heightAt(vec2 uv){
  float d=texture2D(depthMap,uv).x;
  return lens.x>0.?lens.x*lens.y/(lens.y-d*(lens.y-lens.x)):d;
}
// Use the flatter of the adjacent slopes at an edge. The opposite sample
// may belong to the roof several metres above the point being shaded.
float derivative(float centre,float positive,float negative){
  float a=centre-positive,b=negative-centre;
  return abs(a)<abs(b)?a:b;
}
float contact(vec2 uv,float z){
  vec3 normal=normalize(vec3(
    -derivative(z,heightAt(uv+vec2(pixel.x,0.)),heightAt(uv-vec2(pixel.x,0.)))*dz,
    -derivative(z,heightAt(uv+vec2(0.,pixel.y)),heightAt(uv-vec2(0.,pixel.y)))*dz,1.));
  // Stratify the directions on a spiral. Quantise tap centres so that
  // unoccluded level surfaces also stay unoccluded at a shallow pitch.
  float jitter=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
  float phase=.89*jitter;
  vec2 ray=vec2(cos(phase),sin(phase));
  const mat2 turn=mat2(-.737369,.675490,-.675490,-.737369);
  float cover=0.;
  for(int i=0;i<TAPS;i++){
    float a=(float(i)+.6)/float(TAPS);
    vec2 delta=floor(ray*(1.25+a*a*radius)+.5);
    float rise=(z-heightAt(uv+pixel*delta))*dz;
    vec3 v=vec3(delta,rise);
    float d2=max(.1,dot(v,v));
    float altitude=dot(v,normal)*inversesqrt(d2);
    float strength=max(0.,altitude-.087);
    float falloff=1./(1.+2.*d2/(radius*radius));
    cover+=strength*falloff;
    ray=turn*ray;
  }
  return clamp(cover*(2.76/float(TAPS)),0.,.54)*fade;
}
void main(){
  vec2 uv=gl_FragCoord.xy*pixel;
  vec4 c=texture2D(colour,uv);
  float z=heightAt(uv);
  dz=lens.x>0.?scaleZ/max(lens.x,z):scaleZ;
  if (z<(lens.x>0.?lens.y*.995:.9999)) {
    float ao=contact(uv,z);
    c.rgb*=vec3(1.)-ao*vec3(1.,.99,.92);
  }
  gl_FragColor=c;
  #include <colorspace_fragment>
}
`;

// Reuse buffers between dates and release them with the map. The long range
// views are dominated by trees smaller than a pixel and need no such pass.
export class Contacts {
  constructor(low){
    this.low=low;
    this.uniforms={
      pixel:{value:new T.Vector2()},scaleZ:{value:1},lens:{value:new T.Vector2()},radius:{value:1},fade:{value:1},
      colour:{value:null},depthMap:{value:null}
    };
    this.shader=new T.ShaderMaterial({vertexShader,fragmentShader,defines:{TAPS:low?10:18},
      uniforms:this.uniforms,depthWrite:false,depthTest:false,toneMapped:false});
    const g=this.geometry=new T.BufferGeometry();
    g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,3,-1,0,-1,3,0],3));
    this.quad=new T.Mesh(g,this.shader);
    this.quad.frustumCulled=false;
    this.camera=new T.Camera();
    this.size=new T.Vector2();
  }
  render(renderer,scene,camera,fast){
    renderer.getDrawingBufferSize(this.size);
    const {x:w,y:h}=this.size;
    const f=camera.isPerspectiveCamera?h*.5*camera.projectionMatrix.elements[5]:0;
    const px=f?f/25:w/(camera.right-camera.left);
    if(fast||px<1.95||!w||!h){
      renderer.render(scene,camera);
      return;
    }
    if(!this.target){
      this.target=new T.WebGLRenderTarget(w,h,{
        colorSpace:T.SRGBColorSpace,
        samples:this.low?0:Math.min(4,renderer.capabilities.maxSamples),
        generateMipmaps:false,depthTexture:new T.DepthTexture(w,h,T.UnsignedIntType)
      });
    }
    this.target.setSize(w,h);
    const u=this.uniforms;
    u.pixel.value.set(1/w,1/h);
    u.lens.value.set(f?camera.near:0,camera.far);
    u.scaleZ.value=f||px*(camera.far-camera.near);
    u.radius.value=T.MathUtils.clamp(px*2.18,6,45);
    u.fade.value=T.MathUtils.smoothstep(px,1.95,4.35);
    u.colour.value=this.target.texture;
    u.depthMap.value=this.target.depthTexture;
    renderer.setRenderTarget(this.target);
    renderer.render(scene,camera);
    renderer.setRenderTarget(null);
    // Retain the scene counters for diagnostics in the worker.
    renderer.info.autoReset=false;
    try {renderer.render(this.quad,this.camera)}
    finally {renderer.info.autoReset=true}
  }
  dispose(){
    this.target?.dispose();this.shader.dispose();this.geometry.dispose();
  }
}
