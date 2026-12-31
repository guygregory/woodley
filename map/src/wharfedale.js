// V65–V83. One grid (30G, in metres) for the car park, deck and
// parking places. The bridge to the business park is a separate asset.
import approach from '../data/turning.json' with {type:'json'};
export const hub=[998.84,-451.04,-25.64];
const [east,north,angle]=hub,a=angle*Math.PI/180,c=Math.cos(a),s=Math.sin(a);
const pos=(x,y)=>[east+x*c-y*s,north+x*s+y*c];
const road=pts=>pts.flatMap(([x,y])=>pos(x,y));
const oldLanes=new Set([32556129,372525374,372525375,372525376,372525377,635770647,
  664224879,664224905,664224906,574182427,574182431,635770645,1025629277]);
export function changeAtStation(id,Y){
  if(id===56694013||id===210444138||id===1316117631)return true;
  if(id===210444139&&Y<2011)return true;
  if(Y<2010&&[210444147,331886040,331886041,1044742201,1044742202,1316119219,1316119225].includes(id))return true;
  if(id===574182427||id===574182431)return Y<2015||Y>=2021;
  // J46. C03 and C04 replace just the head of the old approach. The
  // centreline on the outside road and the tracks do not move.
  if(Y>=2023&&[32555244,32555245,32555246,574183143,664223792,664223794].includes(id))return true;
  // The eastern end of the loop remains connected to the station.
  return Y>=2021&&oldLanes.has(id)&&![372525375,635770647,664224905,664224906].includes(id);
}

export function parkingGrade(e,n,z,year){
  const x=(e-east)*c+(n-north)*s,y=(n-north)*c-(e-east)*s;
  // Short incline to the through road, flat bus pad at the level of
  // the photographed shelter. Do not spread the grade under the railway.
  if(year>=2023&&e>1131&&e<1195&&n< -464){
    const fade=Math.min(1,(e-1131)/8,(1195-e)/8,(-464-n)/14,
      (n+553)/6,(n+532+(e-1137)*.48)/8);
    if(fade>0)z+=(4.287+Math.max(0,n+520)*.0129-z)*fade;
  }
  const slab=Math.min(x+4,150-x,y+5,37-y);
  if(slab>0)z+=(4.17-z)*Math.min(1,slab*.25);
  return z;
}

// The modern podium would put a substantial platform under the 1987
// warehouse. Take that out of earlier views and keep one level plaza
// by the foot of the short stair. Preserve the lower level of the road.
const th=-3.7*Math.PI/180,ct=Math.cos(th),st=Math.sin(th);
const square=(x,y)=>[1306.18+ct*x-st*y,-464.8+st*x+ct*y];
export function plazaGrade(e,n,z,Y){
  const x=(e-1306.18)*ct+(n+464.8)*st,y=(n+464.8)*ct-(e-1306.18)*st;
  const edge=Math.min(x+108.42,31.736-x,134-y,y+46.23,.522*x+y+45.214,x+.83*y+96);
  if(edge>0){
    if(Y<2010)z+=(Math.min(z,4.331)-z)*Math.min(1,edge/9.74);
    else z+=(Math.min(z,7.319)-z)*Math.min(1,edge/6.34);
  }
  return z;
}

export function interchange(Y,{A,L,T,P}){
  if(Y>=1987&&Y<2010){
    const hard=pts=>pts.flatMap(([x,y])=>square(x,y));
    A(Y===2009?'earth':'yard',hard([[-96,24],[-57,-12],[2,-32],[21,-31],[22,109],[-95,108]]));
    if(Y<2009){
      A('parking',hard([[-41,49],[16,49],[15,65],[-42,65]]));
      L('service',5.266,hard([[32,55],[-37,55],[-42,60],[-44,112]]));
      L('service',5.35,hard([[31,22],[25,16],[25,-7],[21,-14]]));
    }
  }
  if(Y>=2010){
    for(const [x,y] of [[-29,38.641],[-24.12,54.335],[-14.43,64.217],[-19.983,57.277],
      [-21.283,82.531],[-20.484,90.33],[-29.937,93.342],[-24.63,105.183],[-57.314,14.146],[-66.422,12.951]]){
      T(...square(x,y),5.627,2.719,Math.round(x*1820+y),4);
    }
    for(const [x,y] of [[-16.18,37.361],[-53.63,22.811],[-11.026,69.419]]){
      P('TownSeat',...square(x,y),th,1,7.526);
    }
  }
  if(Y<2011)return;
  L('walk',2.98,[1174.1,-494.1,1179.1,-493.73,1179.3,-492.4]);
  L('walk',2.33,[1179.1,-493.73,1184.8,-487.4,1187.6,-479.07,1190.2,-472.2,1187.6,-471.53]);
  if(Y<2015)return;
  if(Y<2021){
    P('TownBus',...pos(192.135,-.035),a-Math.PI*.491,1,4.34);
    P('BusStop',...pos(196.574,-4.281),a-Math.PI/2);
  }
  if(Y<2021)return;
  // Preserve access from the old end. OSM car space polygons still
  // include pre-works lanes through parts of the present structure.
  A('parking',road([[-69,-14.88],[-69,11],[-47,15.71],[-10,16.16],[-10,-16]]));
  L('service',4.62,road([[-10.5,-9.76],[-61.99,-10.298],[-61.4,6.47],[-11.48,9.95]]));
  L('service',4.97,road([[-11.48,9.95],[-11.035,-10.148]]));
  if(Y<2023){
    A('earth',road([[-7,-13],[1,-16],[154,-17],[165,-8],[163,26],[148,33],[28,31.2],[19,18],[-7,14.41]]));
    return;
  }
  A('yard',road([[-10,-17],[137,-17],[156,-14],[161,-7],[160,21],[151,34],[68,34],
    [24,27],[21,17],[-10,16.38]]));
  A('pave',road([[142,-8],[152,-13],[180,-12],[189,-14],[200,-14],[202.8,29],[199,32],
    [187,21],[180.6,13.75],[174.6,15.87],[166.41,25.38],[151.4,33.63],[147.65,9.27],[148,-3]]));
  A('garden',road([[148,34.17],[139,38.06],[112.2,45.81],[95.96,36.21],[123.7,33.42]]));
  L('walk',2.33,road([[-6.75,1.025],[1.922,-1.08],[31.39,-1.421],
    [87.91,-1.468],[141.474,-1.425],[162.875,-3.291],[167.04,-3.31]]));
  L('walk',3.03,road([[148.38,33.1],[118.748,41.43],[116.87,45.53],[154.265,46.375],[167.59,33.45]]));
  for(const [x,y] of [[123,37.1],[130,37.43],[139,36.19],[78.15,37.17],[72.167,35.5],
    [54.23,33.67],[35.24,31.467],[28.43,26.485],[23.175,20.886],[9.23,21.17],[203.314,0],[206,14.184]]){
    T(...pos(x,y),5.613,2.011,83634+Math.round(x*100));
  }
  const angle=-81.7*Math.PI/180;
  A('pave',[1131.9,-519,1141.41,-507.94,1148.51,-496.2,1178.42,-491.71,
    1196.72,-502.77,1192.21,-556.84,1183.61,-558.97,1159.4,-546.63,1144.72,-540.98]);
  A('garden',approach.bank);
  L('service',8.08,[1168.9,-444.6,1168.2,-455.9,1167.38,-466.3,1167.28,-473.72]);
  L('walk',3.17,approach.walk);
  L('walk',2.46,[1183.23,-550.91,1181.38,-554.31,1178.35,-556.05]);
  for(const [i,[x,y]] of approach.plants.entries())T(x,y,3.718+i*.154,1.301,73467+i,2+i%3);
  for(const [x,y] of approach.lamps)P('Lamp',x,y,angle);
  P('BusStop',approach.stop[0]+.653,approach.stop[1],angle);
  if(Y>=2024)P('TownBus',...approach.bus,angle,1,4.347);
  for(let x=11.3;x<144;x+=12.32)P('Lamp',...pos(x,-1.891),a-Math.PI/2);
  if(Y===2023)return;
  // The reopening report concerns the service. Parking occupancy is an
  // example, on the same bays in each later year. Keep rail heights clear.
  const colours=['#b8b3ad','#60423c','#4d6574','#bec1bd','#cdcbc0','#284052','#4f4c47','#89433b'];
  for(const [l,n,y,z] of [[33.88,40,13.77,7.293],[33.88,40,18.76,7.293],[71.38,27,2.53,7.293],
      [4.91,6,2.56,7.293],[8.98,5,13.72,7.293],[106.38,13,29.728,7.293],
      [33.88,40,13.72,4.186],[33.88,40,18.76,4.186],[71.38,27,2.53,4.186]]){
    for(let i=0;i<n;i++){
      const x=l+2.5*i,key=Math.round(143*x+83*y+77*z);
      if((key*419)%101>(z>6?23:44))continue;
      P('CarDetail',...pos(x,y),a+(key%2?1:-1)*Math.PI/2,1,z,colours[key%colours.length]);
    }
  }
}

// J46, V71 C04 and V70. The former loop is still in the base data.
// The new turning head adjoins the eastern end of the car park grid.
export function paintApproach(c,detail,{local,outline,rect,patch,disk,path}){
  const {loop,isle}=approach;
  c.save();c.lineJoin='round';
  outline(c,loop.slice(2).concat(loop.slice(0,2)),.387,'#a19887');
  patch(c,loop,'#81807e');
  patch(c,isle,'#b9aea0');
  outline(c,isle,.238,'#dfd6c2');
  if(detail){
    // North approach table, pale margins on both sides.
    outline(c,[1163.825,-496.13,1172.12,-495.92],6.447,'#a29a8d');
    for(let i=0;i<3;i++){
      const x=1166.83+i*.24,y=-475.21-7*i;
      outline(c,[x,y,x+.09,y-3.1],.122,'#ede5d3');
    }
    for(const y of [-495.9,-496.8]){
      outline(c,[1163.239,y,1163.799,y+.01],.374,'#e3ac78');
      outline(c,[1172.075,y,1172.746,y+.01],.374,'#e3ac78');
    }
    local(c,...approach.bus,-81.7*Math.PI/180);
    outline(c,[-10.893,-1.737,9.28,-1.737],.317,'#ddbc58');
    outline(c,[-10.893,-1.737,-10.893,1.816,9.28,1.816,9.28,-1.737],.105,'#ddbc58',[.86,.73]);
    c.restore();
  }
  local(c,east,north,a);
  c.lineCap='butt';
  // The bus head and motor entrance are separate. C03 gives two
  // facing rows of three badge bays and the short aisle between.
  patch(c,[136.78,-11.12,136.78,-2.135,138.21,-.023,138.215,6.93,145.38,6.92,
    145.38,27.06,134.36,27.06,134.36,32.33,163.52,32.33,163.52,26.28,
    162.84,26.28,162.84,19.13,163.18,19.13,163.18,13.22,154.17,13.22,
    154.17,7.65,157.36,7.65,157.36,3.27,152.99,3.27,152.99,1.69,
    152.47,.57,152.47,-3.6,151.98,-6.287,150.93,-8.12,149.04,-9.81,
    146.71,-10.45,142,-11.66],'#908e89');
  patch(c,[145.72,.273,146.29,.768,149.29,.768,150.13,1.436,152.21,1.436,
    152.796,.273,152.796,-3.22,145.72,-3.22],'#646260');
  for(let j=0;j<8;j++)rect(c,146.14+j*.893,-1.459,.452,3.407,'#f2eddd');
  rect(c,159.49,-8.094,13.071,10.226,'#a6a099');
  rect(c,155.598,5.474,3.384,4.548,'#8494a2');
  if(detail){
    for(let i=0;i<4;i++)rect(c,159.49,-3.13-3.355*i,13.193,.132,'#d7bb88');
    // One way up the aisle, then left onto the lane under the deck.
    patch(c,[149.25,14.02,149.25,17.15,148.81,17.15,149.44,18.43,150.09,17.15,149.66,17.15,149.66,14.02],'#e9e5de');
    patch(c,[149.62,21.55,149.62,22.69,146.67,22.69,146.67,23.13,145.42,22.54,
      146.67,21.88,146.67,22.36,149.26,22.36,149.26,21.55],'#e9e5de');
  }
  for(const v of [13.53,26.73]){
    rect(c,157.929,v+2.577,10.69,5.139,'#aeaaa4');
    for(let k=0;k<=3;k++){
      const u=152.565+k*3.47;
      rect(c,u,v+2.577,.087,5.154,'#f2eee3');
      if(k===3)break;
      rect(c,u+1.665,v,.089,.164,'#fdf8ea');
      if(detail){
        disk(c,u+1.4,v+2.32,.48,'#e9e3c5');
        disk(c,u+1.4,v+2.32,.341,'#a6a197');
        disk(c,u+1.4,v+3.321,.139,'#eee9d7');
        outline(c,[u+1.4,v+3.155,u+1.4,v+2.463,u+1.971,v+2.463,u+2.17,v+2.093],.15,'#efe8d6');
        for(let j=0;j<8;j++)outline(c,[u+2.863,v+.194+j*.62,u+3.42,v+.585+j*.62],.08,'#efe8d6');
      }
    }
  }
  for(const y of [13.53,18.669,26.73,31.869])rect(c,157.79,y,10.44,.099,'#e9e5de');
  if(detail){
    for(let j=0;j<5;j++)rect(c,155.672,3.285+j*1.096,3.278,.089,'#d4d8cf');
    for(let i=0;i<=8;i++)rect(c,159.64,-7.58+i*.671,.151,.36,'#d8c8a9');
  }
  c.restore();c.restore();
}
