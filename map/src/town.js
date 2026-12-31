import * as T from 'three';
import {stride,hash,RAD,clamp,terrain} from './geo.js';
import {architecture,groundMaterial,modelLibrary} from './materials.js';
import {paintTile} from './paint.js';
import {railBed} from './rail.js';
import {inside} from './planting.js';
import {section} from './junctions.js';
import {infrastructure} from './structures.js';

const vehiclePalette=['#8a3224','#745f45','#caa56e','#c8bfaa','#4d7571','#435555','#a86335','#dee0cd','#52647b','#463c37'];
const kBody=new T.Quaternion(),kMatrix=new T.Matrix4(),kPosition=new T.Vector3(),kScale=new T.Vector3(),Y=new T.Vector3(0,1,0);
function matrix(x,y,height,a,w,h,d){
  kBody.setFromAxisAngle(Y,a);
  kPosition.set(x-800,height,400-y);kScale.set(w,h,d);
  return kMatrix.compose(kPosition,kBody,kScale);
}
// The browser and Blender scene exporter share one set of placements. The
// receiver consumes tint before the next call, as the colour object is reused.
export function layout(scene,map,emit){
  const flood=scene.areas.filter(a=>a.k==='flood');
  const hue=new T.Color();
  function add(key,x,y,z,a=0,w=1,h=1,d=1,tint=null){
    if((key==='Car'||key==='Saloon')&&flood.length&&z<8&&flood.some(v=>inside(x,y,v.p)))return;
    emit(key,x,y,z,a,w,h,d,tint instanceof T.Color?tint:hue.set(tint??0xffffff));
  }
  const g=scene.ground,m=map.px,v=map.v;
  const detail=m>1.28&&!map.fast;
  const mid=m>.8;
  for(const site of scene.sites){
    const {xy:[x,y],yaw,level,model}=site;
    const [w,d,h]=scene.inventory.dimensions[model];
    const z=level??g(x,y);
    if(!map.visible(x,y,z+h*.5,Math.max(w,d,h)+19))continue;
    add(model,x,y,z,yaw*RAD);
  }
  // Large public and commercial buildings retain their individual polygons.
  const structure=infrastructure(scene,map,add);
  for(const b of scene.homes){
    if(b.ty==='block')continue;
    const {x,y,a,w,d,h,ty,seed,variant,drive}=b;
    const z=g(x,y);
    if(!map.visible(x,y,z+h*.44,Math.max(w,d)+36))continue;
    const [sw,sd,sh]=scene.inventory.homes[ty];
    const lod=detail&&m*h>22?2:mid?1:0;
    const clr=hue.setRGB(1,.99,.97).multiplyScalar(.88+hash(342*seed)*.22);
    add(ty+variant+'_'+lod,x,y,z,a,w/sw,h/sh,d/sd,clr);
    if(ty==='shed'||!mid)continue;
    const u=Math.cos(a),t=Math.sin(a);
    function near(key,dx,dy,rot,sx,sz,sy,col=null){
      const e=x+u*dx-t*dy,n=y+t*dx+u*dy;
      add(key,e,n,g(e,n),a+rot,sx,sz,sy,col);
    }
    // Front boundaries and side fences are illustrations. They deliberately
    // stop short of the carriageway instead of implying cadastral boundaries.
    if(drive>2.5&&drive<16){
      near('Hedge',-w*.22,-d/2-drive+.69,0,w*.52,.77+hash(seed)*.57,1.07);
      near('Hedge',-w*.48,-d/2-drive*.5,Math.PI/2,drive,.89,.62);
      if(scene.year>=1956&&detail&&drive>4.9&&w>5&&hash(seed*1687)<(v.year>1980?.52:.22))
        near(v.year<1974?'Saloon':'Car',w*.27,-d/2-2.72,-Math.PI/2,1,1,1,vehiclePalette[Math.floor(hash(seed*17)*vehiclePalette.length)]);
    }
    if(detail){
      near('Fence',w*.49,d/2+3.25,Math.PI/2,6.48,1.12,1.1);
      near('Hedge',0,d/2+6.78,0,w,1.04,.68);
    }
  }
  for(const {x,y,r,h,kind,seed} of scene.trees){
    const z=g(x,y);
    if(!map.visible(x,y,z+h*.5,Math.max(h,r*2)+22))continue;
    const lod=detail&&h*m>29?2:m>.85?1:0;
    const tint=hue.setRGB(.92+hash(seed)*.21,.95+hash(seed*224)*.15,.91+hash(seed*348)*.19);
    add('Oak'+kind+'_'+lod,x,y,z,hash(seed*23)*6.28,r/3.45,h/10,r/3.6,tint);
  }
  for(const a of scene.hedges){
    const x=(a.x+a.x2)/2,y=(a.y+a.y2)/2,z=g(x,y);
    if(!map.visible(x,y,z,24)||m<.49)continue;
    add(a.type,x,y,z,Math.atan2(a.y2-a.y,a.x2-a.x),Math.hypot(a.x2-a.x,a.y2-a.y)+.04,a.h/1.11,1.19);
  }
  for(const {model,x,y,a,s,z,color} of scene.props)
    if(map.visible(x,y,z??g(x,y),24))add(model,x,y,z??g(x,y),a,s,s,s,color);
  if(mid&&v.year>=1932){
    const old=v.year<1974;
    for(const {k,p,width,flag,i} of scene.lines){
      if(!['street','main','lane'].includes(k)||flag===1)continue;
      const spec=section(i,v.year);
      let next=11;
      for(let j=2;j<p.length;j+=2){
        const x=p[j-2],y=p[j-1],dx=p[j]-x,dy=p[j+1]-y,l=Math.hypot(dx,dy);
        if(l<.05)continue;
        const a=Math.atan2(dy,dx),c=dx/l,s=dy/l;
        while(next<l){
          const idx=Math.round((x+c*next)*21+(y+s*next)*31);
          const mul=hash(idx*527)<.49?-1:1;
          const u=x+c*next,t=y+s*next;
          if(map.visible(u,t,10,45)){
            const clear=!spec?.fixtures.some(([,k,x,y])=>Math.hypot(x-u,y-t)<(k==='crossing'?5.4:3.21));
            if(clear&&v.year>=1956&&width>4.4&&hash(idx*13)<.86){
              let xx=u-s*(width/2+1.23),yy=t+c*(width/2+1.23);
              add('Lamp',xx,yy,g(xx,yy),a,1,1,1);
            }
            const probability=(k==='main'?.63:k==='lane'?.38:.17)*(v.year<1956?.24:old?.66:1);
            if(clear&&hash(idx*171+137)<probability&&width>=4.3){
              const lane=spec?.oneway&&spec.lanes===3?Math.floor(hash(idx*13)*3)-1:mul;
              const side=lane*width*(spec?.oneway&&spec.lanes===3?1/3:.24);
              const xx=u-s*side,yy=t+c*side;
              add(old?'Saloon':'Car',xx,yy,g(xx,yy)+.08,a+(!spec?.oneway&&mul<0?Math.PI:0),1,1,1,
                vehiclePalette[Math.floor(hash(idx*3)*vehiclePalette.length)]);
            }
          }
          next+=k==='main'?27:31.5;
        }
        next-=l;
      }
    }
  }
  if(scene.year>=1849){
    const angle=-Math.atan(.296),steam=v.year<1967;
    const x=690,y=-369.6-(x-655.3)*.296;
    if(map.visible(x,y,10,125)){
      for(let a=0;a<4;a++){
        const shift=(a*18.46-(steam&&a>0?3.49:0))*Math.cos(angle);
        const xx=x-shift,yy=y+shift*.296;
        add(a===0&&steam?'Engine':'Wagon',xx,yy,railBed(xx)+.158,angle,1,1,1);
      }
    }
  }
  return structure;
}

function placement(scene,resource,material,map,objects){
  const piles=new Map();
  const structure=layout(scene,map,(key,x,y,z,a,w,h,d,color)=>{
    let pile=piles.get(key);
    if(!pile){pile={matrices:[],tints:[]};piles.set(key,pile)}
    pile.matrices.push(...matrix(x,y,z,a,w,h,d).elements);
    pile.tints.push(color.r,color.g,color.b);
  });
  const stone=new T.Mesh(structure,objects.masonry);
  stone.castShadow=true;stone.receiveShadow=true;
  objects.group.add(stone);objects.temp.push(structure);
  for(const [key,pile] of piles){
    const n=pile.matrices.length/16;
    const mesh=new T.InstancedMesh(resource.get(key),material,n);
    mesh.name=key;
    mesh.instanceMatrix.array.set(pile.matrices);
    mesh.instanceColor=new T.InstancedBufferAttribute(new Float32Array(pile.tints),3);
    mesh.frustumCulled=false;
    mesh.receiveShadow=true;mesh.castShadow=true;mesh.matrixAutoUpdate=false;
    objects.group.add(mesh);
  }
}

function surface(tile,g,step){
  const rows=Math.round(64/step),vertices=[],uv=[],idx=[],normals=[];
  for(let j=0;j<=rows;j++)for(let i=0;i<=rows;i++){
    const u=i/rows,v=j/rows;
    const x=tile.e+u*stride,y=tile.n-v*stride;
    const p=vertices.length/3;
    vertices.push(x-800,g(x,y),400-y);
    uv.push(u,1-v);
    const a=g(x-2,y)-g(x+2,y),b=g(x,y+2)-g(x,y-2),len=Math.hypot(a,b,4);
    normals.push(a/len,4/len,b/len);
    if(i<rows&&j<rows)idx.push(p,p+rows+1,p+1,p+1,p+rows+1,p+rows+2);
  }
  const geo=new T.BufferGeometry();
  geo.setAttribute('position',new T.Float32BufferAttribute(vertices,3));
  geo.setAttribute('normal',new T.Float32BufferAttribute(normals,3));
  geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));
  geo.setIndex(idx);return geo;
}
function empty(o){
  for(const item of o.group.children)item.dispose?.();
  o.group.clear();
  for(const geo of o.temp)geo.dispose();
  o.temp=[];
}
export class Town {
  static async create(canvas,data,options={}){
    const models=await modelLibrary(data.inventory,options.base);
    return new Town(canvas,data,models,options);
  }
  constructor(canvas,data,models,options={}){
    this.low=!!options.low;
    this.canvas=canvas;this.data=data;this.models=models;
    const renderer=this.renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance',alpha:true,logarithmicDepthBuffer:false,preserveDrawingBuffer:true});
    renderer.setClearColor(0xe5e7d9,0);renderer.outputColorSpace=T.SRGBColorSpace;
    renderer.shadowMap.enabled=true;
    renderer.shadowMap.type=T.PCFSoftShadowMap;
    const scene=this.scene=new T.Scene();
    this.camera=new T.OrthographicCamera(-100,100,100,-100,.01,10200);
    this.material=architecture();
    this.visibleMeshes=new Map();
    this.objects={group:new T.Group(),temp:[],masonry:new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})};
    scene.add(this.objects.group);
    this.hemi=new T.HemisphereLight(0xe3efff,0xe4d6bc,1.34);
    this.sun=new T.DirectionalLight(0xfff3df,2.87);
    this.sun.castShadow=true;
    const dim=!this.low&&renderer.capabilities.maxTextureSize>=4096&&(globalThis.innerWidth||1100)>780?2048:1024;
    this.sun.shadow.mapSize.set(dim,dim);
    this.sun.shadow.bias=-.00014;
    this.sun.shadow.normalBias=.076;
    this.sun.shadow.camera.near=10;
    this.sun.shadow.camera.far=5100;
    this.rim=new T.DirectionalLight(0xd2e6ff,.24);
    this.rim.position.set(70,39,-100);
    scene.add(this.hemi,this.sun,this.sun.target,this.rim);
    this.basis=null;
    this.frameId=0;
    this.generation=0;
    this.stats={};
  }
  change(year,weather){
    if(this.basis?.year===year&&this.basis?.weather===weather)return;
    this.basis=terrain(this.data,year,weather);
    this.generation++;
  }
  draw(frame,fast=false){
    const {renderer,sun,scene,camera,basis,objects}=this;
    const {W,H,v,px}=frame;
    const quality=Math.min(this.dpr||globalThis.devicePixelRatio||1,this.low?1.42:1.65,Math.sqrt((this.low?1250000:2850000)/(W*H)));
    if(W!==this.width||H!==this.height||quality!==this.quality){
      this.width=W;this.height=H;this.quality=quality;
      renderer.setPixelRatio(quality);renderer.setSize(W,H,false);
    }
    frame.frame(camera);
    const step=px>.95?1:px>.55?2:4;
    const pixels=px>7?2048:px>3.4?1280:px>1.8?768:px>.9?480:px>.47?256:128;
    this.frameId++;
    let textures=0;
    const active=[];
    for(const t of basis.grid){
      const x=t.e+100,y=t.n-100;
      if(!frame.visible(x,y,15,151))continue;
      active.push(t);
    }
    const limit=Math.max(128,Math.round(Math.sqrt((this.low?10800000:24500000)/Math.max(active.length,1))/64)*64);
    const res=Math.min(pixels,limit);
    for(const t of active){
      let info=this.visibleMeshes.get(t.id);
      if(info&&info.generation===this.generation&&fast){
        info.frame=this.frameId;info.node.visible=true;continue;
      }
      if(info&&(info.generation!==this.generation||info.step!==step||!fast&&info.pixels!==res)){
        this.drop(t.id);info=null;
      }
      if(!info){
        const size=fast?Math.min(256,res):res;
        const texture=new T.CanvasTexture(paintTile(t,basis,size));
        texture.colorSpace=T.SRGBColorSpace;
        texture.anisotropy=this.low?2:4;
        const geo=surface(t,basis.ground,step);
        const node=new T.Mesh(geo,groundMaterial(texture));
        node.name='Tile '+t.id;node.receiveShadow=true;
        scene.add(node);
        info={node,pixels:size,generation:this.generation,step};
        this.visibleMeshes.set(t.id,info);
      }
      info.frame=this.frameId;info.node.visible=true;
      textures+=res*res;
    }
    for(const [id,t] of this.visibleMeshes)if(t.frame!==this.frameId){
      if(!fast||t.generation!==this.generation||this.frameId-t.frame>4)this.drop(id);
      else t.node.visible=false;
    }
    const dir=sun.shadow.camera;
    const d=clamp(v.span*1.46,124,1670);
    dir.left=dir.bottom=-d*.5;dir.right=dir.top=d*.5;
    dir.updateProjectionMatrix();
    const [ax,ay]=frame.map(W/2,H/2);
    sun.target.position.set(ax-800,v.level,400-ay);
    sun.position.copy(sun.target.position).add(new T.Vector3(-938,984,121));
    sun.castShadow=px>.59;
    renderer.shadowMap.autoUpdate=true;
    const anchor=this.last;
    if(!fast||!anchor||anchor.gen!==this.generation||
       Math.hypot(v.x-anchor.x,v.y-anchor.y)>Math.max(9,v.span*.07)||
       Math.abs(v.heading-anchor.heading)>6||Math.abs(anchor.pitch-v.pitch)>5||Math.abs(v.span-anchor.span)>.09*v.span){
      this.last={...v,gen:this.generation};
      empty(objects);placement(basis,this.models,this.material,{...frame,fast},objects);
    }
    renderer.render(scene,camera);
    this.stats={draws:renderer.info.render.calls,faces:renderer.info.render.triangles,tiles:active.length,pixels:res,models:this.models.size};
  }
  drop(id){
    const {node}=this.visibleMeshes.get(id);
    this.scene.remove(node);node.geometry.dispose();node.material.map.dispose();node.material.dispose();
    this.visibleMeshes.delete(id);
  }
  dispose(){
    empty(this.objects);
    for(const key of this.visibleMeshes.keys())this.drop(key);
    this.material.dispose();this.objects.masonry.dispose();
    this.renderer.dispose();
  }
}
