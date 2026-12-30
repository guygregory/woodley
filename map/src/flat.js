import {terrain,stride} from './geo.js';
import {paintTile} from './paint.js';
export class Plan {
  constructor(canvas,data){
    this.canvas=canvas;this.ctx=canvas.getContext('2d');this.data=data;
    this.flat=true;this.tiles=new Map();
  }
  change(year,weather){
    if(this.basis?.year===year&&this.basis?.weather===weather)return;
    this.basis=terrain(this.data,year,weather);this.tiles.clear();
  }
  draw(frame,fast=false){
    const {W,H,px,c,s}=frame;
    const ctx=this.ctx,factor=Math.min(2,devicePixelRatio||1);
    if(this.canvas.width!==Math.round(W*factor)||this.canvas.height!==Math.round(H*factor)){
      this.canvas.width=Math.round(W*factor);this.canvas.height=Math.round(H*factor);
    }
    ctx.resetTransform();ctx.clearRect(0,0,this.canvas.width,this.canvas.height);ctx.scale(factor,factor);
    const pixels=px>5?1536:px>2?896:px>.83?432:px>.4?256:128;
    const needed=new Set();
    for(const t of this.basis.grid){
      if(!frame.visible(t.e+100,t.n-100,0,148))continue;
      needed.add(t.id);
      let tile=this.tiles.get(t.id);
      if(!tile||(!fast&&tile.width!==pixels)){
        tile=paintTile(t,this.basis,fast?Math.min(pixels,256):pixels,true);this.tiles.set(t.id,tile);
      }
      const [x,y]=frame.screen(t.e,t.n);
      ctx.save();ctx.transform(c,s,-s,c,x,y);ctx.drawImage(tile,-.4,-.4,stride*px+.8,stride*px+.8);ctx.restore();
    }
    for(const k of this.tiles.keys())if(!needed.has(k))this.tiles.delete(k);
  }
}
