// R28-B.1.1. One layout for both routes. Coordinates in 393 x 872 dp.
// The optics extend the background below the crop, never the image transform.
let useDepth=true;
const opticalCache=new Map();
const smooth=v=>{let t=lim(v);return t*t*(3-2*t)};
function plan(o,item,realm) {
 const protect=[];
 if(!realm){
   if(o.rect)protect.push(o.rect);
   if(item.extra)protect.push(item.extra.map((z,i)=>z*o.s*(i%2?item.img.height:item.img.width)+(i%2?o.y:o.x)));
 }else{const m=item.cut,s=Math.min(298/m.width,(o.p-197)/m.height);protect.push([(W-m.width*s)/2,115,(W+m.width*s)/2,115+(o.p-204+m.height*s)/2])}
 const floor=Math.max(0,...protect.filter(r=>r[0]<195&&r[2]>12).map(r=>Math.min(o.p,r[3])));
 let line=473+(o.p-lo)*.51;
 const tight= floor>435, sz=tight?58:72;
 let ty=Math.max(line-(tight?65:73),floor+sz*.49+9);
 line=Math.max(line,ty+sz*.57+27);
 const metrics=Math.min(603,line+43),loc=Math.min(671,metrics+80);
 return {line,ty,sz,metrics,loc,noteY:loc+35,noteBottom:Math.min(741,loc+87),protect}
}
function waterSurface(g,item,o,realm,D,layout){
 const {line,protect}=layout,p=o.p;
 const key=JSON.stringify([item.i,realm?item.cut?.src:'',p,o.s,o.x,o.y,o.level,protect,D]);
 if(opticalCache.has(key)){g.drawImage(opticalCache.get(key),0,0,W,H);return}
 const N=W*D,glass=canvas(N,H*D),c=ctx(glass);c.scale(D,D);
 c.drawImage(g.canvas,0,0,W,H);
 const bottom=gradient(c,H,[0,'#007984'],[(line-105)/H,'#27acb0'],[line/H,'#8be5e4'],[(line+75)/H,'#b1f2ef'],[.799,'#cbfaf6'],[1,'#8ae3df']);
 c.fillStyle=bottom;c.fillRect(0,0,W,H);
 // Use only submerged texture below the surface. Keep it calm around the text.
 c.save();c.globalCompositeOperation='screen';c.globalAlpha=.46;
 c.drawImage(waterPic,0,130,506,390,0,line-124,W,H-line+124);c.restore();
 const light=c.createRadialGradient(197,694,0,197,694,295);light.addColorStop(0,'#eafffa4a');light.addColorStop(.7,'#b1f3ed12');light.addColorStop(1,'#8cdedc00');c.fillStyle=light;c.fillRect(0,0,W,H);
 const first=Math.floor((Math.min(p-82,line-170))*D),last=Math.ceil((line+56)*D),rows=last-first;
 const src=g.getImageData(0,first,N,rows).data,layer=c.getImageData(0,first,N,rows),dest=layer.data;
 const env=canvas(40,6),ec=ctx(env);
 ec.drawImage(g.canvas,0,Math.round((p-45)*D),N,40*D,0,0,40,6);
 const field=ec.getImageData(0,0,40,6).data;
 const bell=t=>Math.exp(-t*t);
 const curves=[];
 const far=Math.max(0,...protect.filter(b=>b[2]>216).map(b=>Math.min(b[3],p)+15));
 const rise=Math.min(96,Math.max(29,line-far));
 for(let i=0;i<N;i++){
   const x=(i+.5)/D,u=x/W;
   let guard=0;
   for(let b of protect){
    const outside=Math.max(0,b[0]-x,x-b[2]);
    guard=Math.max(guard,Math.min(p,b[3])+2-130*smooth(outside/66));
   }
   const wave=line-rise*(.29*u+.71*u*u)-4.8*Math.sin(7.1*u)-2.7*Math.sin(14*u+.2)+1.2*Math.sin(19*u+1);
   const top=wave+Math.log1p(Math.exp((guard+11-wave)/7))*7;
   const depth=7.7+5.6*Math.sin(10*u-.2)+1.6*Math.cos(17*u);
   const rail=top+depth,shine=.26+.55*bell((u-.825)/.112)+.34*bell((u-.19)/.085);
   const col=lim(u+.014*Math.sin(u*13))*38.99,idx=4*(Math.floor(col)+40*4),f=col%1;
   const envRGB=[0,1,2].map(k=>field[idx+k]*(1-f)+field[idx+4+k]*f);
   const prism=5.3*Math.sin(12*u+1)+2.2*Math.sin(25*u),split=top+prism+2;
   const start=Math.min(top-84,p-77);
   curves.push(top);
   for(let j=0;j<rows;j++){
    const y=(j+first+.5)/D,id=(j*N+i)*4;
    if(y<=guard||y<start){dest[id]=src[id];dest[id+1]=src[id+1];dest[id+2]=src[id+2];dest[id+3]=255;continue}
    const d=y-top,z=y-rail;
    if(d>56)continue;
    const opacity=smooth((y-guard)/19)*smooth((y-start)/34);
    const meniscus=smooth((d+1.3)/2.3)*smooth((1-z)/2.8);
    const ray=bell((y-split)/.94)*.89*shine+.51*bell((z+8*Math.sin(10*u))/2)*(.46+.42*Math.sin(19*u));
    const glint=lim(shine*(.91*bell(d/.85)+.43*bell(d/3.3)+.45*bell(d/8))+.40*bell(z/.99)+ray+.13*bell((z-3)/4.5));
    const shadow=.065*bell((d-4)/2.5)+.025*bell((z-4)/6);
    const bend=meniscus*(6+2*Math.sin(u*14)),bidx=4*(bounds(j-Math.round(bend*D),0,Math.floor(p*D-first)-1)*N+bounds(i+Math.round(meniscus*prism*D),0,N-1));
    const extend=smooth((y-p+33)/32)*opacity;
    const teal=smooth((y-Math.min(top-64,p-24))/(top-Math.min(top-64,p-24)+18));
    const deep=smooth((d+14)/65);
    const dark=(.61+.16*Math.sin(3*u))*bell((x-88)/137)*bell((y-layout.ty)/78);
    const reflect=.11*meniscus+.05*bell((d-7)/12);
    for(let k=0;k<3;k++){
      const photo=src[bidx+k],ambient=envRGB[k]*(k===0?.78:.86);
      const base=photo+(ambient-photo)*extend;
      const clear=base+((k===0?0:k===1?56:64)-base)*dark;
      const tint=(k===0?62:k===1?204:207);
      let val=clear+(tint-clear)*teal*.83;
      val+=(dest[id+k]-val)*deep;
      val+=(clear-val)*reflect;
      val*=(1-shadow);
      val+=(255-val)*glint;
      dest[id+k]=src[id+k]+(val-src[id+k])*opacity;
    }
    dest[id+3]=255
   }
 }
 c.putImageData(layer,0,first);c.drawImage(g.canvas,0,0,N,first,0,0,W,first/D);
 // Narrow sun reflection follows the crest on the right.
 const cx=322,cy=curves[Math.round(cx*D)]+2;
 c.save();c.globalCompositeOperation='screen';c.translate(cx,cy);c.rotate(-.43);
 function flare(rx,ry,col){c.save();c.scale(rx,ry);const l=c.createRadialGradient(0,0,0,0,0,1);l.addColorStop(0,col);l.addColorStop(.36,'#ffe69450');l.addColorStop(1,'#ffe9b000');c.fillStyle=l;c.fillRect(-1,-1,2,2);c.restore()}
 flare(43,17,'#fff3bdee');flare(29,1.05,'white');flare(.98,12,'#fff6ceee');c.translate(-13,-3);c.rotate(-.54);flare(7,1,'white');flare(.88,7,'white');c.restore();
 for(const [x,y,r] of [[358,curves[358*D]+49,8.4],[377,curves[377*D]+76,3],[346,curves[346*D]-17,5.1]]){
  if(protect.some(b=>x+r>b[0]&&x-r<b[2]&&y-r<b[3]))continue;
  c.save();const pearl=c.createRadialGradient(x-r*.1,y-r*.23,r*.2,x,y,r);pearl.addColorStop(0,'#defcff06');pearl.addColorStop(.62,'#00879025');pearl.addColorStop(.9,'#ffffff4e');pearl.addColorStop(1,'#ffffffbd');
  c.fillStyle=pearl;c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fill();
  c.strokeStyle='#ffffffdc';c.lineWidth=r*.17;c.beginPath();c.arc(x,y,r*.78,3.74,4.48);c.stroke();c.restore()
 }
 c.save();c.globalCompositeOperation='screen';c.globalAlpha=.64;
 for(const [x,y,v] of [[56,795,1.1],[344,851,.81],[159,872,.52],[287,739,.55],[40,860,.75],[374,722,.94],[225,775,.56]]){
  c.save();c.translate(x,y);c.scale(v,v);c.shadowBlur=7;c.shadowColor='#fff';
  stroke(c,'M-80 18 Q-40 25 0 0 Q21 -12 66 -14 M0 0 Q-4 -24 -39 -44 M0 0 Q16 13 22 38','#effff7b0',1.8);flare(18,8,'#fffffffc');c.restore()
 }c.restore();
 g.drawImage(glass,0,0,W,H);if(opticalCache.size>=6)opticalCache.delete(opticalCache.keys().next().value);opticalCache.set(key,glass)
}
