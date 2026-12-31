// Build a finite work area from the *same* dated geometry as the public
// viewer. Called by make_scene.py on localhost. No WebGL or GPU is needed.
import {inundation} from '../../map/src/water.js';
import {layout} from '../../map/src/town.js';
import {archGrid} from '../../map/src/arch-grid.js';
import {dataFiles,terrain,stride} from '../../map/src/geo.js';
import {paintTile} from '../../map/src/paint.js';
import {cameras,shortPlaces,extraViews,pairCameras} from '../../map/src/collection.js';

let scene,tiles;
function dataURL(array){
  const bytes=new Uint8Array(array.buffer,array.byteOffset,array.byteLength);
  let raw='';
  for(let n=0;n<bytes.length;n+=24576)raw+=String.fromCharCode(...bytes.subarray(n,n+24576));
  return btoa(raw);
}
window.buildScene=async function({year,weather,bounds,pixels,area}){
  const [west,south,east,north]=bounds;
  const contains=(x,y)=>x>=west&&x<east&&y>=south&&y<north;
  scene=terrain(await dataFiles(),year,weather);
  tiles=scene.grid.filter(t=>contains(t.e+stride/2,t.n-stride/2));
  const sources=Object.fromEntries(scene.sites.map(a=>[a.model,a]));
  const instances=[];
  const m={px:pixels,v:{year},fast:false,
    visible:(x,y,z,r)=>x+r>=west&&x-r<=east&&y+r>=south&&y-r<=north};
  const faces=layout(scene,m,(key,x,y,z,a,w,h,d,colour,pitch,roll)=>{
    if(contains(x,y))instances.push([key,x-800,y-400,z,a,w,d,h,colour.r,colour.g,colour.b,pitch,roll]);
  });
  const mesh=[],tints=[];
  const pos=faces.getAttribute('position').array,col=faces.getAttribute('color').array;
  for(let n=0;n<pos.length;n+=9){
    const cx=800+(pos[n]+pos[n+3]+pos[n+6])/3,cy=400-(pos[n+2]+pos[n+5]+pos[n+8])/3;
    if(!contains(cx,cy))continue;
    for(let i=n;i<n+9;i+=3){
      mesh.push(pos[i],-pos[i+2],pos[i+1]);tints.push(col[i],col[i+1],col[i+2],1);
    }
  }
  // Clip the same level water to the edge of a partial Blender scene.
  const water=[],surface=inundation(scene.areas);
  for(let i=0;i<surface.length;i+=9){
    let points=[];
    for(let j=i;j<i+9;j+=3)points.push([surface[j]+800,400-surface[j+2]]);
    for(const [axis,boundary,sign] of [[0,west,1],[0,east,-1],[1,south,1],[1,north,-1]]){
      const fresh=[];
      for(let k=0;k<points.length;k++){
        const a=points[k],b=points[(k+1)%points.length];
        const s=(a[axis]-boundary)*sign,t=(b[axis]-boundary)*sign;
        if(s>=0)fresh.push(a);
        if(s*t<0)fresh.push(a.map((x,j)=>x+(b[j]-x)*s/(s-t)));
      }
      points=fresh;
    }
    if(points.length>=3)water.push(points.map(([x,y])=>[x-800,y-400,surface[i+1]]));
  }
  const viewpoints=[];
  function camera(name,[x,y,span,heading,pitch]){
    if(contains(x,y)&&!viewpoints.some(v=>v[0]===name))viewpoints.push([name,x-800,y-400,scene.ground(x,y),span,heading,pitch]);
  }
  // Start the compact Rivermead Road download on the two terraces.
  if(area==='road'&&year===2027){
    const [,name,,view]=extraViews.find(([,label])=>label==='Across the green');
    camera(name,view);
  }
  for(const id of ['school','road','companions','bridge','fields','showcase','precinct','crockhamwell','library','oakwood']){
    camera(shortPlaces[id],cameras[id]);
    if(id==='school'&&year>=2025)camera('Rivermead at play',pairCameras.playground);
    if(id==='bridge'){
      if(year>=2016)camera('The George from the road',[537,-446,36,282,18]);
      else camera('The George',[539,-442,56,281,22]);
      if(year>=2019)camera('The George from the river',[543,-437,50,73,34]);
    }
  }
  for(const [place,name,pair,view] of extraViews){
    if((view||pairCameras[pair])[5]===year)camera(name,view||pairCameras[pair]);
  }
  camera('Two courtyards',[784,779,126,8,64]);
  camera('Rivermead Farm corner',[752,-4,143,15,44]);
  camera('The bend',[778,105,128,18,46]);
  camera('The whole area',[(west+east)/2,(north+south)/2,Math.max((north-south)*1.73,(east-west)*1.08),0,90]);
  return {year,weather,bounds,instances,sources,viewpoints,water,tileCount:tiles.length,
    coordinates:dataURL(new Float32Array(mesh)),colours:dataURL(new Float32Array(tints))};
};

window.groundTile=function({id,size,steps}){
  const tile=tiles[id],x=tile.e,y=tile.n;
  const cv=paintTile(tile,scene,size);
  const heights=[],patch=archGrid(tile,steps,scene.year);
  if(patch){
    const q=patch.positions;
    for(let i=0;i<q.length;i+=2)heights.push(scene.ground(x+stride*q[i],y-stride*q[i+1]));
  }else for(let j=0;j<=steps;j++)for(let i=0;i<=steps;i++)
    heights.push(scene.ground(x+stride*i/steps,y-stride*j/steps));
  return {east:x-800,north:y-400,steps,heights,patch,png:cv.toDataURL('image/png').split(',')[1]};
};
