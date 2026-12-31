const canvas=(w,h)=>Object.assign(document.createElement('canvas'),{width:w,height:h}),ctx=c=>c.getContext('2d',{willReadFrequently:true}),loadImage=async url=>{let img=new Image();img.src=url;await img.decode();return img}, bounds=(x,l,h)=>Math.max(l,Math.min(h,x)), lim=x=>bounds(x,0,1);
const area=b=>(b[2]-b[0])*(b[3]-b[1]);
const W=393,H=872,lo=H*.43,hi=H*.60;
function baseHeight(r){
 let a=[[9/16,.60],[.75,.56],[1,.52],[4/3,.48],[16/9,.43]];for(let j=1;j<a.length;j++){let [x,y]=a[j-1],[x1,y1]=a[j];if(r<=x1)return H*(y+(y1-y)*lim((r-x)/(x1-x)))}return lo
}
const ink='#063d42',gold='#ffe095',sans='"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif';
const iconPaths={
 arrow:'M15 4L7 12L15 20',next:'M9 5L16 12L9 19',swap:'M3 8H20L16 4M21 16H4L8 20',pencil:'M3 21L4 16L17 3L21 7L8 20Z M14 6L18 10',map:'M12 22 C10 19 4 14 4 9 A8 8 0 0 1 20 9 C20 14 14 19 12 22Z M15 9A3 3 0 1 1 9 9A3 3 0 1 1 15 9',clock:'M22 12A10 10 0 1 1 2 12A10 10 0 1 1 22 12M12 6V12L16 14',mic:'M9 5A3 3 0 0 1 15 5V12A3 3 0 0 1 9 12ZM5 11V12A7 7 0 0 0 19 12V11M12 19V22M9 22H15',image:'M3 4H21V20H3ZM3 17L10 10L15 15L18 12L21 15 M15 8h1',camera:'M3 6H8L10 3H14L16 6H21V20H3ZM16 13A4 4 0 1 1 8 13A4 4 0 1 1 16 13',video:'M2 6H15V18H2ZM15 10L22 6V18L15 14'}
function rect(g,x,y,w,h,r,fill,stroke,line=1){g.beginPath();g.roundRect(x,y,w,h,r);if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.lineWidth=line;g.strokeStyle=stroke;g.stroke()}}
function stroke(g,d,color,w=1.6){g.strokeStyle=color;g.lineCap='round';g.lineJoin='round';g.lineWidth=w;g.stroke(new Path2D(d))}
function icon(g,k,x,y,size=20,color=ink){g.save();g.translate(x-size/2,y-size/2);g.scale(size/24,size/24);stroke(g,iconPaths[k],color,1.9);g.restore()}
function label(g,t,x,y,sz,weight=500,col=ink,align='left',fam=sans,max=390){g.fillStyle=col;g.font=weight+' '+sz+'px '+fam;g.textAlign=align;g.textBaseline='middle';g.fillText(t,x,y,max)}
function gradient(g,ph,...colors){let q=g.createLinearGradient(0,0,0,ph);colors.forEach(([a,c])=>q.addColorStop(a,c));return q}
let waterPic,streamPic;
function picLayer(g,img,o){
 const {x,y,p,s,rect:b}=o,w=img.width*s,h=img.height*s;
 g.save();g.beginPath();g.rect(0,0,W,p);g.clip();
 if(o.cover<.99999){

  // Project only the local edge colour. Blur increases away from the original photograph.
  const tiny=canvas(84,84),fg=ctx(tiny);fg.drawImage(img,0,0,84,84);
  const tw=142,th=Math.ceil(tw*p/W),m=canvas(tw,th),mg=ctx(m),src=fg.getImageData(0,0,84,84).data,field=mg.createImageData(tw,th);
  for(let j=0;j<th;j++)for(let i=0;i<tw;i++){
    let u=((i+.5)*W/tw-x)/w,v=((j+.5)*p/th-y)/h,q=(j*tw+i)*4;
    let dist=Math.hypot((u-lim(u))*w,(v-lim(v))*h);
    const l=bounds(Math.floor(u*84),0,83),t=bounds(Math.floor(v*84),0,83),r=Math.min(27,Math.floor(1+dist*.47)),fade=lim((dist-1)/100)*.66;
    let rgb=[0,0,0],sum=0;
    for(let a=-r;a<=r;a++){let idx=(bounds(t+a,0,83)*84+bounds(l+a,0,83))*4;
      let weight=r+1-Math.abs(a);sum+=weight;
      for(let c=0;c<3;c++)rgb[c]+=src[idx+c]*weight;
    }
    for(let c=0;c<3;c++)field.data[q+c]=rgb[c]/sum*(1-fade)+[131,215,214][c]*fade;
    field.data[q+3]=255
  }
  mg.putImageData(field,0,0);g.drawImage(m,0,0,W,p);g.save();g.filter='blur(4px)';g.drawImage(m,-3,-3,W+6,p+6);g.restore();
  if(h+y<p-12){let gr=g.createLinearGradient(0,h+y-1,0,p);gr.addColorStop(0,'#6be9ed00');gr.addColorStop(.76,'#56c5cae0');gr.addColorStop(1,'#84dedf');g.fillStyle=gr;g.fillRect(0,h+y-1,W,p-h-y+2)}
 }
 if(o.level==='L4'||o.level==='完整原图'){
  g.save();g.shadowBlur=26;g.shadowColor='#033c5544';rect(g,x-2,y-2,w+4,h+4,3,'#ffffffbf');g.restore()
 }
 if(!(o.cover<.99999&&b&&o.level==="L3"))g.drawImage(img,x,y,w,h);
 g.globalCompositeOperation='destination-in';
 function fadeEdges(d,a,z,marginA,marginZ,vertical){
   let gr=g.createLinearGradient(0,0,vertical?0:d,vertical?d:0);
   if(a>.15){gr.addColorStop(bounds(a/d,0,.485),'#0000');gr.addColorStop(bounds((a+marginA)/d,0,.49),'#000')}
   else gr.addColorStop(0,'#000');
   if(z<d-.15){gr.addColorStop(bounds((z-marginZ)/d,.5,1),'#000');gr.addColorStop(bounds(z/d,.505,1),'#0000')}
   else gr.addColorStop(1,'#000');
   return gr
 }
 g.globalCompositeOperation='source-over';
 if(o.cover<.99999&&b&&o.level==='L3'){
  // Feather only unprotected edge pixels into the sampled ambient field.
  let c=canvas(W*2,Math.ceil(p*2)),cg=ctx(c);cg.scale(2,2);
  cg.drawImage(img,x,y,w,h);cg.globalCompositeOperation='destination-in';
  cg.fillStyle=fadeEdges(W,x,x+w,bounds(b[0]-x-1,0,17),bounds(x+w-b[2]-1,0,17),false);cg.fillRect(0,0,W,p);
  cg.fillStyle=fadeEdges(p,y,y+h,bounds(b[1]-y-1,0,22),bounds(y+h-b[3]-1,0,38),true);cg.fillRect(0,0,W,p);
  g.drawImage(c,0,0,W,p)
 }
 g.restore()
}
