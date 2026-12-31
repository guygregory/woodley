// J16 and J17 show water above the road and car park. Represent those
// observations as a surface through the scene so the kerbs, wheels and
// taller islands can break the surface. These simplified local levels are
// illustrative and must not be used to estimate flood depths or hazard.
import * as T from 'three';

export function inundation(areas){
  const result=[];
  for(const {k,p,level} of areas){
    if(k!=='flood'||level==null)continue;
    const loop=[];
    for(let i=0;i<p.length;i+=2)loop.push(new T.Vector2(p[i],p[i+1]));
    // CCW in the east/north plane. Convert to renderer coordinates at
    // the last step, after using the same triangle order for Blender.
    for(const face of T.ShapeUtils.triangulateShape(loop,[])){
      for(const i of face)result.push(loop[i].x-800,level,400-loop[i].y);
    }
  }
  return result;
}

// Reflect the view, not a picture of a different date. Orthographic rays
// remain parallel, so the projection of each water fragment in the reflected
// camera works at any local height. No duplicate rendering during gestures,
// in plan-like views, or if no water feature crosses the frame.
const mirror=new T.Matrix4().makeScale(1,-1,1);
const colour=new T.Color();
export class Reflection {
  constructor(low){
    this.limit=low?542:958;
    this.camera=new T.OrthographicCamera();
    this.camera.matrixAutoUpdate=false;
    this.uniforms={
      riverMap:{value:null},riverProjection:{value:new T.Matrix4()},
      riverStrength:{value:0},riverPixel:{value:new T.Vector2()}
    };
  }
  render(renderer,scene,camera,frame,active,fast){
    const u=this.uniforms;
    u.riverStrength.value=0;
    const {v,px,W,H,visible}=frame;
    if(fast||px<1.44||v.pitch>69)return;
    // Test the bounds of the short line segments. A long river can
    // cross dozens of tiles, only a few of which contain the channel.
    let found=false;
    outer:for(const tile of active){
      for(const a of tile.areas){
        if(!['lake','wet','flood'].includes(a.k))continue;
        if(!a.waterBox){
          let x=Infinity,X=-Infinity,y=Infinity,Y=-Infinity;
          for(let i=0;i<a.p.length;i+=2){
            x=Math.min(x,a.p[i]);X=Math.max(X,a.p[i]);
            y=Math.min(y,a.p[i+1]);Y=Math.max(Y,a.p[i+1]);
          }
          a.waterBox=[(x+X)/2,(y+Y)/2,a.level??3.4,Math.hypot(X-x,Y-y)*.5+2];
        }
        if(visible(...a.waterBox)){found=true;break outer}
      }
      for(const {k,p,width} of tile.lines){
        if(k!=='river'&&k!=='stream')continue;
        for(let j=2;j<p.length;j+=2){
          const a=p[j-2],b=p[j-1],c=p[j],d=p[j+1];
          if(visible((a+c)*.5,(b+d)*.5,3.4,Math.hypot(a-c,b-d)*.5+width*.5+2)){
            found=true;break outer;
          }
        }
      }
    }
    if(!found)return;
    const scale=Math.min(1,this.limit/Math.max(W,H));
    const w=Math.ceil(W*scale),h=Math.ceil(H*scale);
    this.target??=new T.WebGLRenderTarget(w,h,{
      colorSpace:T.SRGBColorSpace,generateMipmaps:false
    });
    this.target.setSize(w,h);
    u.riverMap.value=this.target.texture;
    u.riverPixel.value.set(1/w,1/h);
    const cam=camera.isPerspectiveCamera?(this.lens??=new T.PerspectiveCamera()):this.camera;
    cam.matrixAutoUpdate=false;
    // Put the eye below the water, looking up. Flip the camera's local
    // vertical to retain a right-handed frame and reflect the asymmetric
    // classroom margins as well as the scene.
    const mid=frame.water??Math.min(17,Math.max(2.3,v.level));
    cam.matrix.makeScale(1,-1,1).setPosition(0,mid*2,0);
    cam.matrix.multiply(camera.matrixWorld).multiply(mirror);
    cam.matrixWorldNeedsUpdate=true;
    cam.near=camera.near;cam.far=camera.far;
    cam.projectionMatrix.copy(camera.projectionMatrix);
    cam.projectionMatrix.elements[13]*=-1;
    cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
    cam.updateMatrixWorld(true);
    u.riverProjection.value.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);
    const alpha=renderer.getClearAlpha(),old=renderer.getRenderTarget();
    renderer.getClearColor(colour);
    try{
      renderer.setClearColor(0,0);
      // Layer 1 contains just the landscape, including water. It would
      // block the virtual eye and sample the current render target.
      renderer.setRenderTarget(this.target);
      renderer.render(scene,cam);
      // The mirror sees the very same shadow casters as the normal view.
      renderer.shadowMap.autoUpdate=false;
      u.riverStrength.value=T.MathUtils.smoothstep(px,1.44,3.04)*
        (1-T.MathUtils.smoothstep(v.pitch,53,69));
    }finally{
      renderer.setRenderTarget(old);
      renderer.setClearColor(colour,alpha);
    }
  }
  dispose(){this.target?.dispose()}
}
