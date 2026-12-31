// The materialised frames in tools/blender/estate.py use these same
// entrances, ridgelines and ground levels. No household information.
import {common,greenBounds} from './green.js';
import groups from '../data/rivermead.json' with {type:'json'};
import {RAD,hash,atGrid,clamp,mix} from './geo.js';
export const estateBounds={...greenBounds};
for(const [key,{origin:[a,b,c],plots}] of Object.entries(groups))
  estateBounds[key]=plots.map(([x,y,deg,z,,w,d,h])=>[x-a,y-b,w,d,h+z-c,deg]);

// Replace only those modern envelopes covered by a detailed group. Some
// blocks are partitioned by OSM into narrow strips with shared ridges.
export function replaced(x,y){
  // Shed boxes over the west lock-ups are separate from the eastern court.
  if(Math.hypot(x-721.6,y-157.5)<.6||Math.hypot(x-710.6,y-154.8)<.6)return true;
  if(x<709||x>827||y< -34||y>192)return false;
  return (x>748&&x<772&&y< -11)||
    (x>783&&x<799&&y>=-8&&y<37)||
    (x>744&&x<759&&y>=0&&y<91)||
    (x>786&&x<813&&y>=69&&y<121)||
    (x>817&&y>=121&&y<=141)||
    (x<748&&y>96&&y<=137)||
    (x>752&&x<804&&y>=131&&y<150)||
    (x>770&&x<795&&y>=158&&y<=188);
}

// Regrade just the workshop court. Its level changes very little
// through reuse. Avoid projecting the current site contours into M05.
export function terrace(e,n,z){
  const x=(e-780.66)*.87939-(n-169.36)*.4761,y=(e-780.66)*.4761+(n-169.36)*.87939;
  return mix(z,9.02,clamp((21.2-Math.abs(x))*.28)*clamp((18-Math.abs(y))*.24));
}

// Make a level threshold at the fronts of the mapped 1960s semis.
// The old relief band predates the terracing of this site, and can leave
// a step of over half a metre into the garage. Retain the road gradient.
const fronts=['BendPairs','StreetPairs'].flatMap((key,i)=>
  groups[key].plots.filter(p=>p[4]==='semi').map(([x,y,a,z,,w,d])=>({
    x,y,c:Math.cos(a*Math.PI/180),s:Math.sin(a*Math.PI/180),z,w,d,start:i?1967:1965
  })));
export function thresholds(e,n,z,year){
  for(const p of fronts){
    if(year<p.start||Math.abs(e-p.x)>16||Math.abs(n-p.y)>16)continue;
    const u=(e-p.x)*p.c+(n-p.y)*p.s,v=(n-p.y)*p.c-(e-p.x)*p.s;
    const weight=clamp((p.w*.5+2.3-Math.abs(u))/2.6)*clamp((p.d*.5+7.1+v)/5.8)*clamp((p.d*.5+2.6-v)/3);
    if(weight>0)z=mix(z,p.z-.04,weight);
  }
  return z;
}

export function street(Y,{area:A,line:L,boundary,tree:T,prop:P,row,oval,sites}){
  if(Y<1959)return;
  if(Y<1997){
    // The old return at the end of the lane encloses open ground. The
    // oval to its west has hachures and still has no established use.
    L('service',4.26,[751,252,746,244,745,236,746,225,749,220,756,215,764,214,771,216,776,221,780,231,784,240]);
    L('track',2.57,[760,214,758,206,767,204]);
    L('track',2.61,[769.5,215.5,770,207,770,194]);
    A('grass',[747,242,750,226,755,219,764,217,772,221,780,237]);
    A('rough',oval(735,222.5,16.6,31.6,.041));
    A('earth',oval(735,222.5,10.2,23.4,.059));
    A('grass',oval(735,222.5,5.9,17.5,.048));
    boundary([718,249,722,236,723,204,733,187,757,192],1.13,'Hedge',.03);
    boundary([743,192,751,191,760,189,765,194],1.26,'Fence',.022);
    if(Y<1974)boundary([723,204,719,191,706,165,708,130,717,84,730,47,728,33],1.31,'Hedge',.09);
    row(720.4,248.4,2.73,-.34,6,-7.1,2.68,5.02,'shed',2.07);
  }
  if(Y<2002){
    // In use by M09. A 2001 inspector saw the high boundary walls.
    L(Y<1974?'track':'service',4.06,[815.9,225.6,807,205,802,194,797.3,185,792.6,179.2,785.5,173.1,783.2,171.5]);
    A('yard',[758,166,768,193,779,187,794,181,802.4,172.9,790,149]);
    if(Y<1974)A('sand',[741,205,751,216,765,209,777,191,785,179,755,163,745,183]);
    boundary([790,149,757,166,761,172],1.59,'Fence',.008);
    boundary([805,205,798,192,793,185],1.49,'Fence',.02);
    if(Y>=1967&&Y<1997){
      // Semi and bank of garages on the other side of the approach.
      row(779.11,195.55,2.82,-1.4,6,-26.7,2.77,5.24,'shed',1.98);
      L('service',3.43,[799.1,189.4,793.2,192.71,779.1,199.81]);
    }
    const truck=Y<1974?'Saloon':Y<1995?'Estate':'Car';
    P(truck,788.5,168.7,-2.09,1,null,'#565d59');
    P(truck,776.1,177.4,-.496,.976,null,'#626963');
  }else{
    A('yard',[773.51,174.54,785.74,192.24,796.4,192.4,804.91,183.16,795.81,165.6,780.78,174.18]);
    L('service',4.16,[791.4,171.5,787.86,173.33,784.89,174.92,781.8,176.43]);
    boundary([759,166,790,149],1.82,'Fence',0);
    for(let i=0;i<10;i++){
      const x=760.5+i*2.99;
      T(x,166.76-i*1.602,3.05+hash(i+12)*3.81,1.32+hash(i+77)*.9,9251+i);
    }
    for(const [x,y,a,col] of [[799.2,175.2,-28,'#647688'],[800.7,179,-28,'#bebcb2'],[796.1,168.9,-28,'#5d6f74'],[788.2,182.4,61,'#963d44']])
      P('Car',x,y,a*RAD,.976,null,col);
  }
  if(Y<1967)return;
  // Facing lock-ups. Their plots and the service lane remain in step
  // when the western part of the through road comes into the model.
  L('service',4.46,[790,121.14,797,125.7,802.2,128.66,806.7,132,809.15,136.79,811.14,138.46,815.2,137.74,831.92,129.14],0,31671360);
  A('pave',[808.71,140.31,815,141.83,833.93,132.23,831.66,126.48,815.01,134.2,811.28,135.32]);
  if(Y<1974){
    A('grass',[711,178,754,158,766,107,775,82,767,29,724,8,714,77]);
    A('pave',[770,102,776,91,785,98,793,116,798,121,790,126,784,120,779,116,
      783.3,115,785,113,778.18,100.76,775.44,101.7,774.1,104.7]);
    A('grass',[771,101,777,98,787,115,781,118]);
    T(782.6,112.8,8.7,3.55,223);T(778.4,105.8,7.22,2.92,347);
  }
  for(const [x,y,xx,yy] of [[801,76,833,65],[805,88,836,78],[806,106,841,92],[818,114,845,104]])
    boundary([x,y,xx,yy],1.16,'Hedge',.025);
  if(Y>=1974){
    common(Y,{area:A,line:L,boundary,prop:P,tree:T,sites});
    // Rivermead Open Space. D74 labels a playground. R07 calls it a
    // fenced grassed area. The evidence gives no apparatus inventory.
    boundary([781.66,45.71,780.29,35.37,787.8,33.2,798.97,61.11,785.5,69.84,781.95,48.52],1.06,'Fence',0);
    L('walk',1.46,[778.1,47.53,782.5,46.92]);
    for(const [x,y] of [[782.4,36.88],[795.14,60.15],[787.29,66.42]])T(x,y,4.25,1.55,atGrid(x,y,871));
    // Meet the ends of the stepped terrace paths at their modelled
    // setbacks. Keep the long shared paths off the carriageways.
    for(const p of [[757.414,106.946,764.07,109.12,767.76,111.7],
      [764.89,133.1,764.3,132,774.7,126.2,783.4,117.42],
      [757.31,93.69,765.08,70.29,766.94,55.81,766.8,40.37,766.94,29.82,767.16,20.3,771.36,17.33],
      [758.41,90.4,764.65,93.04,771.56,101.37],[762.09,78.93,776.91,80.41]])
      L('walk',1.31,p);
  }
}

// Project the drive onto the nearest edge of the street. A short lead
// perpendicular to the walls stops sloping drives cutting the next plot.
function pavement(start,angle,lines){
  const [x,y]=start;
  let dist=26,result=start;
  for(const {i,p,width} of lines){
    if(i!==31671357&&i!==31671359&&i!==31671360)continue;
    for(let j=0;j<p.length-2;j+=2){
      const dx=p[j+2]-p[j],dy=p[j+3]-p[j+1];
      const t=clamp(((x-p[j])*dx+(y-p[j+1])*dy)/(dx*dx+dy*dy||1));
      const u=p[j]+t*dx-x,v=p[j+1]+t*dy-y,length=Math.hypot(u,v);
      if(length>dist||u*Math.sin(angle)-v*Math.cos(angle)<-1)continue;
      dist=length;
      const q=Math.max(0,1-width*.46/length);
      result=[x+u*q,y+v*q];
    }
  }
  return result;
}

export function gardens(Y,{area:A,line:L,boundary,tree:T,prop:P,sites,lines}){
  if(Y<1965)return;
  for(const {model} of sites)for(const [x,y,angle,,ty,w,d,,v,drive] of groups[model]?.plots||[]){
    const a=angle*RAD,c=Math.cos(a),s=Math.sin(a),seed=atGrid(x,y,45367);
    const pt=(u,t)=>[x+u*c-t*s,y+u*s+t*c];
    const quad=(u,t,w,h)=>[...pt(u,t),...pt(u+w,t),...pt(u+w,t+h),...pt(u,t+h)];
    const side=d*.5,front=-side-drive;
    if(ty==='garages'||ty==='sub')continue;
    const count=ty==='row'?v:ty==='end'?1:ty==='gables'&&v===3?3:2,step=w/count;
    // Illustrative low planting on the window side. Derive it from
    // the same plot as the openings and keep drives and doors clear.
    function border(u,i){
      const k=seed+i*129;
      if(hash(k+112)<.19)return;
      P('GardenBorder',...pt(u,-side-.93),a+hash(k)*.48,.68+.35*hash(k+32),null,
        hash(k+73)<.43?'#eee5cd':'#e5f5f0');
    }
    if(ty==='semi')for(const sign of [-1,1]){
      for(let i=0;i<3;i++)border(sign*(1.06+i*.948),sign*(i+1));
    }
    if(ty==='block')for(const sign of [-1,1]){
      for(let i=0;i<5;i++)border(sign*(2.79+i*.997),sign*(i+1));
    }
    if(ty==='row'||ty==='end')for(let i=0;i<count;i++){
      const u=step*(i+.5-count/2)-step*.183*(i%2?-1:1);
      for(const j of [-1,1])border(u+j*.487,i*3+j);
    }
    if(ty!=='gables'){
      A('turf',quad(-w*.5,front,w,d+drive+3.31));
      if(ty==='block'){
        const end=pt(0,-side-2.68);
        L('walk',1.41,[...pt(0,-side),...end,...pavement(end,a,lines)]);
      }
      if(ty==='semi'||ty==='short'){
        for(const sign of [-1,1]){
          const u=sign*w*(ty==='semi'?.37:.273);
          // Keep the full width clear of the hedge before turning out.
          const outer=pt(u,front-.04),edge=pavement(outer,a,lines);
          const tip=pt(u,-side+.23),dx=1.27*c,dy=1.27*s;
          A('pave',[tip[0]-dx,tip[1]-dy,tip[0]+dx,tip[1]+dy,
            outer[0]+dx,outer[1]+dy,edge[0]+dx,edge[1]+dy,edge[0]-dx,edge[1]-dy,
            outer[0]-dx,outer[1]-dy]);
          if(ty==='semi'&&hash(seed+sign*4543)<(Y<1974?.28:.68)){
            const k=Y<1974?'Saloon':Y<1996?'Estate':hash(seed)>.41?'Car':'Tourer';
            P(k,...pt(u,-side-3.21),a+sign*Math.PI*.5,.943,null,['#444b54','#963e3a','#a7afab','#567876','#b5a077'][Math.floor(hash(seed+sign)*5)]);
          }
          boundary([...pt(.37*sign,front+.36),...pt(sign*(Math.abs(u)-1.59),front+.36)],.81,'Hedge',0);
        }
        boundary([...pt(0,front+.33),...pt(0,-side-.084)],.71,'Hedge',0);
      }
      if(ty==='row'||ty==='end'){
        for(let i=0;i<count;i++){
          const u=step*(i+.5-count/2)+step*.267*(i%2?-1:1);
          L('walk',1.084,[...pt(u,-side-.26),...pt(u,front)]);
        }
        L('walk',1.22,[...pt(-w/2,front),...pt(w/2,front)]);
      }
    }
    for(let i=0;i<count;i++){
      const u=i*step-w*.5;
      const len=ty==='gables'?6.76:ty==='row'?7.26:ty==='end'||ty==='short'?13.16:5.1;
      if(ty==='end'||ty==='short'||ty==='row'){
        boundary([...pt(u,side+len),...pt(u+step,side+len)],1.14,'Hedge',0);
        const first=pt(u+.33,-side+.11),second=pt(u+.33,-side-3.81);
        boundary([...first,...second],.797,'Hedge',0);
      }
      if(ty!=='gables'||angle>120)boundary([...pt(u,side+.21),...pt(u,side+len)],1.16,'Fence',0);
      if(ty!=='gables'&&hash(seed+i*72)<.63)T(...pt(u+.72,side+len-.7),3.05+hash(seed*i+782)*1.6,1.18+hash(seed+i)*.48,seed+i);
    }
  }
}
