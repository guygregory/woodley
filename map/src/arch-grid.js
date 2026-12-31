// Sample the road under the railway more closely than the 3.125 m DTM.
// This refines the modelled cut at the wing walls, not the source survey.
// A ring of fans joins the fine patch to the unchanged 200 m tile grid.
// Share the topology and datum with the packed Blender landscapes.
export function archGrid({e,n},rows,year){
  if(year<1849||e!==400||n!==-200||rows<32)return null;
  const positions=[],indices=[],lookup=new Map();
  const density=512/rows,step=200/rows;
  function vertex(i,j){
    const key=i+1024*j;
    if(!lookup.has(key)){
      lookup.set(key,positions.length/2);
      positions.push(i/512,j/512);
    }
    return lookup.get(key);
  }
  function fine(i,j){
    return Math.abs(e+(i+.5)*step-562.464)<14+step/2&&
      Math.abs(n-(j+.5)*step+341.064)<17+step/2;
  }
  function cell(x,y,d){
    const a=vertex(x,y),b=vertex(x+d,y),c=vertex(x,y+d),f=vertex(x+d,y+d);
    indices.push(a,c,b,b,c,f);
  }
  for(let j=0;j<rows;j++)for(let i=0;i<rows;i++){
    const x=i*density,y=j*density;
    if(fine(i,j)){
      for(let v=y;v<y+density;v++)for(let u=x;u<x+density;u++)cell(u,v,1);
    }else{
      const edges=[fine(i-1,j),fine(i,j+1),fine(i+1,j),fine(i,j-1)];
      if(!edges.includes(true)){cell(x,y,density);continue}
      const centre=vertex(x+density/2,y+density/2);
      const sides=[[0,0,0,1],[0,1,1,0],[1,1,0,-1],[1,0,-1,0]];
      sides.forEach(([a,b,dx,dy],s)=>{
        const stride=edges[s]?1:density;
        const at=t=>vertex(x+a*density+dx*t,y+b*density+dy*t);
        for(let t=0;t<density;t+=stride)indices.push(centre,at(t),at(t+stride));
      });
    }
  }
  return {positions,indices};
}
