// Give the painted lines and the actual 3D cars the same grid. Bay widths,
// occupancy and individual cars are illustrative. The service lanes and
// envelopes follow the selected period. Showcase has its own measured rows.
import {bbox,atGrid,hash,tiles,stride} from './geo.js';
import {inside,intersects,openSpace} from './planting.js';
import {cinemaParcel} from './forecourt.js';

const colours=['#d4d0c3','#496471','#485254','#747d7e','#953f30','#344661','#a6a198','#dcdeda','#473d38','#ccd2d1'];
const halfWidth=1.248,halfDepth=2.39;
function overlap(o,x,y,c,s){
  const u=o.x-x,v=o.y-y;
  if(Math.abs(u)>5.4||Math.abs(v)>5.4)return false;
  const a=Math.abs(o.c*c+o.s*s),b=Math.abs(o.c*s-o.s*c);
  const w=halfWidth*(1+a)+halfDepth*b,d=halfDepth*(1+a)+halfWidth*b;
  return Math.abs(u*c+v*s)<d&&Math.abs(u*s-v*c)<w&&
    Math.abs(u*o.c+v*o.s)<d&&Math.abs(u*o.s-v*o.c)<w;
}
export function markParking(scene,prop){
  if(scene.year<1956)return;
  const grid=new Map(),index=(i,j)=>i*2048+j;
  function reserve(area,x,y,a){
    const c=Math.cos(a),s=Math.sin(a);
    for(const d of [-halfDepth,halfDepth])for(const u of [-1.13,1.13]){
      const xx=x+c*d-s*u,yy=y+s*d+c*u;
      if(!inside(xx,yy,area.p)||area.holes.some(h=>inside(xx,yy,h)))return;
    }
    const i=Math.floor(x/6),j=Math.floor(y/6);
    for(let k=i-1;k<=i+1;k++)for(let l=j-1;l<=j+1;l++)
      if(grid.get(index(k,l))?.some(o=>overlap(o,x,y,c,s)))return;
    const col=Math.floor((x+800)/stride),row=Math.floor((2000-y)/stride);
    if(Math.min(col,row)<0||Math.max(col,row)>=tiles)return;
    const t=scene.grid[col+row*tiles];
    if(x>580&&x<699&&y< -573&&y> -730){
      // The documented green dividers in the overflow lanes are raised
      // islands. A rectangle under a verge is not a usable parking bay.
      for(const v of t.areas){
        if(v.k!=='garden'&&v.k!=='play'&&v.k!=='wet')continue;
        for(const r of [-2.33,0,2.33])for(const d of [-1.2,1.2]){
          if(inside(x+r*c-d*s,y+r*s+d*c,v.p))return;
        }
      }
      if(y< -707.78||x>638.4&&x<649.44&&y> -710&&y< -698.7&&scene.year>=2021)return;
    }
    if(t.trees.some(f=>(x-f.x)**2+(y-f.y)**2<4.84))return;
    if(t.props.some(p=>(x-p.x)**2+(y-p.y)**2<5.18))return;
    for(const u of [-1.58,0,1.58]){
      const xx=x+u*c,yy=y+u*s;
      if(!openSpace(t,xx,yy,1.1))return;
      if(t.lines.some(v=>v.flag!==1&&intersects(xx,yy,v.p,v.width*.5+.888)))return;
    }
    const space={x,y,a,c,s};
    const key=index(i,j);
    if(!grid.has(key))grid.set(key,[]);
    grid.get(key).push(space);
    area.spaces.push(space);
    const seed=atGrid(x,y,91679);
    if(scene.year===2007&&scene.weather==='flood'&&x>582&&x<702&&y> -732&&y< -575)return;
    if(scene.year===2007&&scene.weather==='flood'&&t.areas.some(q=>q.k==='flood'&&inside(x,y,q.p)))return;
    if(hash(seed)<(scene.year<1974?.29:scene.year<2000?.42:.53)){
      space.colour=colours[Math.floor(hash(seed+587)*colours.length)];
      prop('Car',x,y,a+(hash(seed+35)>.58?Math.PI:0),.953,null,space.colour);
    }
  }
  for(const area of scene.areas){
    if(area.k!=='parking'||cinemaParcel(area.p))continue;
    area.spaces=[];
    const [l,b,r,t]=bbox(area.p,8),lanes=[];
    const points=(p,callback)=>{
      for(let j=2;j<p.length;j+=2){
        const x=p[j-2],y=p[j-1],u=p[j],v=p[j+1];
        if(Math.max(x,u)<l||Math.min(x,u)>r||Math.max(y,v)<b||Math.min(y,v)>t)continue;
        const len=Math.hypot(u-x,v-y);
        if(len<5)continue;
        callback({x,y,c:(u-x)/len,s:(v-y)/len,len,a:Math.atan2(v-y,u-x)});
      }
    };
    for(const road of scene.lines)if(road.k==='service'&&road.flag!==1)
      points(road.p,line=>lanes.push({...line,w:road.width}));
    // Derive rows from long lanes first. Stop at crossing aisles, public
    // paths, neighbouring buildings, trees and existing street furniture.
    for(const v of lanes.sort((a,b)=>b.len-a.len)){
      const across=v.w*.5+2.83;
      for(let d=1.4;d<=v.len-1.11;d+=2.5)for(const f of [-1,1]){
        reserve(area,v.x+d*v.c-f*across*v.s,v.y+d*v.s+f*across*v.c,v.a+f*Math.PI/2);
      }
    }
    if(area.spaces.length<4){
      // A survey sometimes records just the edge of the hardstanding.
      // Keep the centre free in that case, with a single peripheral row.
      const edges=[];
      points(area.p,line=>edges.push(line));
      const v=edges.sort((x,y)=>y.len-x.len)[0];
      if(!v||Math.min(r-l,t-b)<26)continue;
      for(let d=2.15;d<v.len-2;d+=2.5)for(const f of [-1,1]){
        reserve(area,v.x+d*v.c-2.81*f*v.s,v.y+d*v.s+2.81*f*v.c,v.a+f*Math.PI/2);
      }
    }
  }
}

export function paintParking(c,area,plan){
  for(const v of area.spaces||[]){
    c.save();c.translate(v.x,v.y);c.rotate(v.a);
    c.fillStyle='#d6d3be';
    for(const s of [-1,1])c.fillRect(-2.385,s*1.25-.046,4.77,.092);
    c.fillRect(2.294,-1.25,.091,2.5);
    if(plan&&v.colour){
      c.fillStyle=v.colour;c.fillRect(-2.03,-.866,4.06,1.732);
      c.fillStyle='#495d68';c.fillRect(.54,-.734,.52,1.468);
    }
    c.restore();
  }
}
