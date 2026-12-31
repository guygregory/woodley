import {clearTraffic,suspension} from './traffic.js';
import {archGrid} from './arch-grid.js';
import {Reflection,inundation} from './water.js';
import {Contacts} from './contacts.js';
import * as T from 'three';
import {stride,hash,atGrid,RAD,clamp,terrain} from './geo.js';
import {architecture,groundMaterial,modelLibrary} from './materials.js';
import {paintTile} from './paint.js';
import {trains} from './trains.js';
import {margins3D} from './shore.js';
import {inside} from './planting.js';
import {frontage,pathsFor,vacant} from './plots.js';
import {section} from './junctions.js';
import {infrastructure} from './structures.js';

const vehiclePalette=['#8a3224','#745f45','#caa56e','#c8bfaa','#466f67','#566b8e','#a86335','#dee0cd','#52647b','#463c37'];
const kBody=new T.Quaternion(),kMatrix=new T.Matrix4(),kPosition=new T.Vector3(),kScale=new T.Vector3(),kEuler=new T.Euler();
function matrix(x,y,height,a,w,h,d,pitch,roll){
  kBody.setFromEuler(kEuler.set(roll,a,pitch,'YZX'));
  kPosition.set(x-800,height,400-y);kScale.set(w,h,d);
  return kMatrix.compose(kPosition,kBody,kScale);
}
// The browser and Blender scene exporter share one set of placements. The
// receiver consumes tint before the next call, as the colour object is reused.
export function layout(scene,map,emit){
  const flood=scene.areas.filter(a=>a.k==='flood');
  const hue=new T.Color();
  const space=clearTraffic(scene.inventory.dimensions);
  function add(key,x,y,z,a=0,w=1,h=1,d=1,tint=null,followRoad=false){
    if(key==='Lamp'){
      if(scene.year>=1849&&x>547&&x<578&&Math.abs(y+341.06+.258*(x-562))<13.45)return;
      if(scene.year>=1973&&x>787&&x<840&&Math.abs(y+415.63+.344*(x-812))<10)return;
      if(scene.year>=2016&&(x>795&&x<919&&y> -391&&y< -325||x>=770&&x<826&&y>=-526&&y<=-390))return;
      if(scene.year>=2007&&x>663&&x<831&&y> -706&&y< -526)return;
      if(scene.year>=2022&&x>591&&x<672&&y> -566&&y< -490)return;
    }
    if(key==='Lamp'&&scene.year>=1974&&x>527&&x<891&&y> -358&&y< -236){
      // Do not grow ground-level lighting through the overpass.
      if(x<576||x>809&&Math.abs(y+294-.225*(x-823))<29.1)return;
    }
    if(key==='Car'||key==='Saloon'){
      if(m<.57)return;
      if(flood.length&&z<8&&flood.some(v=>inside(x,y,v.p)))return;
      const choice=hash(atGrid(x,y,1932));
      key=scene.year<1956?'Motor':scene.year<1974?'Saloon':
        scene.year<1996||scene.year<2007&&choice<.51?'Estate':
        choice<.33?'Tourer':'Car';
    }
    let pitch=0,roll=0;
    if(/^(Car|Saloon|Estate|Tourer|Motor)(Detail)?$/.test(key)){
      if(detail&&m>2.25&&!key.endsWith('Detail'))key+='Detail';
      if(followRoad){
        const fit=suspension(key,x,y,a,w,d,g);
        if(!fit)return;
        ({z,pitch,roll}=fit);
      }
    }
    if(!space(key,x,y,z,a,w,d))return;
    emit(key,x,y,z,a,w,h,d,tint instanceof T.Color?tint:hue.set(tint??0xffffff),pitch,roll);
  }
  // A comparison can reuse a camera for two years. Date cars and lamps
  // from the loaded scene even when a perspective camera has no date.
  const g=scene.ground,m=map.px,year=scene.year;
  const detail=m>1.28&&!map.fast;
  const mid=m>.8;
  for(const site of scene.sites){
    const {xy:[x,y],yaw,level,model}=site;
    const [w,d,h]=scene.inventory.dimensions[model];
    const z=level??g(x,y);
    // Site origins are shared between phases. For example, the stairs
    // are over 80 m from the platform datum. Cull on the actual mesh.
    const [dx,dy,lo,hi]=site.bounds||[0,0,0,h],angle=yaw*RAD;
    if(!map.visible(x+dx*Math.cos(angle)-dy*Math.sin(angle),y+dx*Math.sin(angle)+dy*Math.cos(angle),
      z+(lo+hi)*.5,Math.hypot(w,d,h)*.5+19))continue;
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
    function near(i,key,dx,dy,rot,sx,sz,sy,col=null){
      const e=x+u*dx-t*dy,n=y+t*dx+u*dy,car=key==='Car';
      if(!vacant(scene,b,i,e,n,a+rot,car?3.73:sx,car?1.91:sy*.86))return;
      add(key,e,n,g(e,n),a+rot,sx,sz,sy,col,car);
    }
    const doors=frontage(b),s=Math.sign(doors[0]),semi=doors.length===2;
    if(drive>2.5&&drive<16){
      const reach=pathsFor(b,scene.year);
      const hedge=semi?w*.75-reach-.27:w*.75-reach*.5-.19;
      if(hedge>.82)near(0,'Hedge',semi?0:s*(-w*.49+hedge*.5),-d/2-drive+.71,0,hedge,.77+hash(seed)*.57,.81);
      if(!semi)near(1,'Hedge',-s*w*.475,-d/2-drive*.5,Math.PI/2,drive-.83,.89,.62);
      if(scene.year>=1956&&detail&&drive>6.2&&reach>=2.22){
        for(const [k,door] of doors.entries()){
          if(hash(seed*1687+813*k)<(year>1980?.52:.22))
            near(2+k,'Car',w*door,-d/2-3.46,-Math.PI/2,1,1,1,vehiclePalette[Math.floor(hash(seed*17+17*k)*vehiclePalette.length)]);
        }
      }
    }
    if(detail){
      near(4,'Fence',w*.49,d/2+3.45,Math.PI/2,6.11,1.12,1.1);
      near(5,'Hedge',0,d/2+6.78,0,w,1.04,.68);
    }
  }
  for(const {x,y,r,h,kind,seed} of scene.trees){
    const z=g(x,y);
    if(!map.visible(x,y,z+h*.5,Math.max(h,r*2)+22))continue;
    const lod=detail&&h*m>29?2:m>.85?1:0;
    const tint=hue.setRGB(.92+hash(seed)*.21,.95+hash(seed*224)*.15,.91+hash(seed*348)*.19);
    add('Oak'+kind+'_'+lod,x,y,z,hash(seed*23)*6.28,r/3.45,h/10,r/3.6,tint);
  }
  margins3D(scene,map,add);
  for(const a of scene.hedges){
    const x=(a.x+a.x2)/2,y=(a.y+a.y2)/2,z=g(x,y);
    if(!map.visible(x,y,z,24)||m<.49)continue;
    add(a.type,x,y,z,Math.atan2(a.y2-a.y,a.x2-a.x),Math.hypot(a.x2-a.x,a.y2-a.y)+.04,a.h/1.11,1.19);
  }
  for(const {model,x,y,a,s,z,color} of scene.props)
    if(map.visible(x,y,z??g(x,y),24))add(model,x,y,z??g(x,y),a,s,s,s,color,z==null);
  if(mid&&year>=1932){
    const old=year<1974;
    const recent=new Map();
    const edge=(u,t,r,colour=null)=>{
      for(const item of recent.get(Math.floor(u/22)*2048+Math.floor(t/22))||[]){
        if((colour===null||colour===item.colour)&&(item.x-u)**2+(item.y-t)**2<r*r)return item;
      }
      return null;
    };
    for(const {k,p,width,flag,i} of scene.lines){
      if(!['street','main','lane'].includes(k)||flag===1)continue;
      const spec=section(i,year);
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
            const clear=!(year>=2026&&Math.hypot(u-498,t+438)<10.7)&&!spec?.fixtures.some(([,k,x,y])=>Math.hypot(x-u,y-t)<(k==='crossing'?5.4:3.21));
            if(clear&&!spec?.carriageway&&year>=1956&&width>4.4&&hash(idx*13)<.86){
              let xx=u-s*(width/2+1.23),yy=t+c*(width/2+1.23);
              add('Lamp',xx,yy,g(xx,yy),a,1,1,1);
            }
            const probability=(k==='main'?.63:k==='lane'?.38:.17)*(year<1956?.24:old?.66:1);
            if(clear&&hash(idx*171+137)<probability&&width>=4.3){
              const lane=spec?.oneway&&spec.lanes===3?Math.floor(hash(idx*13)*3)-1:mul;
              const side=spec?.carriageway?lane*1.941:lane*width*(spec?.oneway&&spec.lanes===3?1/3:.24);
              const xx=u-s*side,yy=t+c*side;
              if(!edge(xx,yy,5.31)&&!map.nearLens?.(xx,yy)){
                let k=Math.floor(hash(idx*3)*vehiclePalette.length);
                for(let s=0;s<5&&edge(xx,yy,19.7,k);s++)k=(k+3)%vehiclePalette.length;
                const car={x:xx,y:yy,colour:k};
                const i=Math.floor(xx/22),j=Math.floor(yy/22);
                for(let e=i-1;e<=i+1;e++)for(let n=j-1;n<=j+1;n++){
                  const bucket=e*2048+n;
                  if(!recent.has(bucket))recent.set(bucket,[]);
                  recent.get(bucket).push(car);
                }
                add(old?'Saloon':'Car',xx,yy,g(xx,yy)+.048,a+(!spec?.oneway&&mul<0?Math.PI:0),1,1,1,
                  vehiclePalette[k],true);
              }
            }
          }
          next+=k==='main'?27:31.5;
        }
        next-=l;
      }
    }
  }
  trains(scene.year,map.visible,add);
  return structure;
}

function placement(scene,resource,material,map,objects){
  const piles=new Map();
  const structure=layout(scene,map,(key,x,y,z,a,w,h,d,color,pitch,roll)=>{
    let pile=piles.get(key);
    if(!pile){pile={matrices:[],tints:[]};piles.set(key,pile)}
    pile.matrices.push(...matrix(x,y,z,a,w,h,d,pitch,roll).elements);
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

function surface(tile,g,step,year){
  const rows=Math.round(64/step),vertices=[],uv=[],normals=[];
  const patch=archGrid(tile,rows,year),idx=patch?.indices||[];
  function sample(u,v){
    const x=tile.e+u*stride,y=tile.n-v*stride;
    vertices.push(x-800,g(x,y),400-y);
    uv.push(u,1-v);
    const r=patch&&Math.abs(x-562)<14&&Math.abs(y+341)<17?.3:2;
    const a=g(x-r,y)-g(x+r,y),b=g(x,y+r)-g(x,y-r),len=Math.hypot(a,b,r*2);
    normals.push(a/len,r*2/len,b/len);
  }
  if(patch){
    const q=patch.positions;
    for(let i=0;i<q.length;i+=2)sample(q[i],q[i+1]);
  }else for(let j=0;j<=rows;j++)for(let i=0;i<=rows;i++){
    const p=vertices.length/3;
    sample(i/rows,j/rows);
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
    this.contacts=new Contacts(this.low);
    this.canvas=canvas;this.data=data;this.models=models;
    const renderer=this.renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance',alpha:true,logarithmicDepthBuffer:false,preserveDrawingBuffer:true});
    renderer.setClearColor(0xe5e7d9,0);renderer.outputColorSpace=T.SRGBColorSpace;
    renderer.shadowMap.enabled=true;
    renderer.shadowMap.type=T.PCFSoftShadowMap;
    const scene=this.scene=new T.Scene();
    this.camera=new T.OrthographicCamera(-100,100,100,-100,.01,10200);
    this.material=architecture();
    this.visibleMeshes=new Map();
    this.reflection=new Reflection(this.low);
    this.camera.layers.enable(1);
    this.objects={group:new T.Group(),temp:[],masonry:new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})};
    scene.add(this.objects.group);
    this.hemi=new T.HemisphereLight(0xe3f0ff,0xe1d3bb,1.27);
    this.sun=new T.DirectionalLight(0xfff1db,2.98);
    this.sun.castShadow=true;
    const dim=!this.low&&renderer.capabilities.maxTextureSize>=4096&&(globalThis.innerWidth||1100)>780?2048:1024;
    this.sun.shadow.mapSize.set(dim,dim);
    this.rim=new T.DirectionalLight(0xd2e6ff,.34);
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
    if(this.pool){
      this.scene.remove(this.pool);
      this.pool.geometry.dispose();this.pool.material.dispose();
      this.pool=null;
    }
    if(weather==='flood'){
      const wet=inundation(this.basis.areas);
      const mesh=new T.BufferGeometry();
      mesh.setAttribute('position',new T.Float32BufferAttribute(wet,3));
      mesh.computeVertexNormals();
      this.pool=new T.Mesh(mesh,groundMaterial(null,this.reflection.uniforms));
      this.pool.name='Flood water • July 2007';
      this.pool.receiveShadow=true;this.pool.layers.set(1);
      this.scene.add(this.pool);
    }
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
        const geo=surface(t,basis.ground,step,basis.year);
        const node=new T.Mesh(geo,groundMaterial(texture,this.reflection.uniforms));
        node.layers.set(1);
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
    const d=clamp(v.span*(1.45+.23/Math.max(.38,Math.sin(v.pitch*RAD))),78,1790);
    // Bias is relative to a shadow texel, not a fixed fraction of a
    // several-kilometre frustum. Keep small eaves and wheels in contact.
    const texel=d/sun.shadow.mapSize.x;
    dir.near=Math.max(10,1395-d*.68-76);
    dir.far=1395+d*.68+76;
    sun.shadow.bias=-.31*texel/(dir.far-dir.near);
    sun.shadow.normalBias=.57*texel;
    dir.left=dir.bottom=-d*.5;dir.right=dir.top=d*.5;
    dir.updateProjectionMatrix();
    const [ax,ay]=frame.map(W/2,H/2);
    sun.target.position.set(ax-800,v.level,400-ay);
    sun.position.copy(sun.target.position).add(frame.sun||new T.Vector3(-817,999,533));
    sun.castShadow=px>.59;
    renderer.shadowMap.autoUpdate=true;
    const anchor=this.last;
    if(!fast||!anchor||anchor.gen!==this.generation||
       Math.hypot(v.x-anchor.x,v.y-anchor.y)>Math.max(9,v.span*.07)||
       Math.abs(v.heading-anchor.heading)>6||Math.abs(anchor.pitch-v.pitch)>5||Math.abs(v.span-anchor.span)>.09*v.span){
      this.last={...v,gen:this.generation};
      empty(objects);placement(basis,this.models,this.material,{...frame,fast},objects);
    }
    this.reflection.render(renderer,scene,camera,frame,active,fast);
    this.contacts.render(renderer,scene,camera,fast);
    renderer.shadowMap.autoUpdate=true;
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
    this.reflection.dispose();
    if(this.pool){this.pool.geometry.dispose();this.pool.material.dispose()}
    this.contacts.dispose();
    this.renderer.dispose();
  }
}
