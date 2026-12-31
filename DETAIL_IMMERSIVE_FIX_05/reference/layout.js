function drawPhone(canvasEl,item,o,{guides=false,detail=false,realm=false,scale=2}={}){
 canvasEl.width=W*scale;canvasEl.height=H*scale;
 let g=ctx(canvasEl);g.scale(scale,scale);let p=o.p,meta=item.meta;
 g.fillStyle='#a3eeeb';g.fillRect(0,0,W,H);
 g.drawImage(waterPic,0,p-32,W,H-p+32);
 g.fillStyle=gradient(g,H,[.4,'#d6fffc11'],[.68,'#d5fffebd'],[.83,'#bdffffbe'],[1,'#77e4e55d']);g.fillRect(0,0,W,H);
 if(realm){let z=Math.max(W,p);g.drawImage(streamPic,(W-z)/2,(p-z)/2,z,z);let im=item.cut,s=Math.min(298/im.width,(p-197)/im.height);g.drawImage(im,(W-im.width*s)/2,115+(p-204-im.height*s)*.5,im.width*s,im.height*s)}
 else picLayer(g,item.img,o);
 g.fillStyle=gradient(g,112,[0,'#072b38aa'],[1,'#0b343600']);g.fillRect(0,0,W,112);
 const layout=plan(o,item,realm);
 if(useDepth)waterSurface(g,item,o,realm,scale,layout);else{
 g.save();g.translate(0,p);
 let fog=g.createLinearGradient(0,-36,0,28);fog.addColorStop(0,'#75e6e500');fog.addColorStop(.56,'#6bdadaee');fog.addColorStop(1,'#b8ffff00');g.fillStyle=fog;g.fillRect(0,-36,393,64);
 g.globalCompositeOperation='screen';g.shadowColor='#d8ffff';g.shadowBlur=10;
 for(let i=0;i<12;i++){let d='M-10 '+(i-6)+' Q85 '+(45-i*3)+' 193 '+(12-i*.8)+' T403 '+(-31+i*2.6);stroke(g,d,i===2||i===8?'#ffffff9c':'#e3ffff36',i===2?2:1.1)}
 g.restore();
 }
 label(g,'9:41',25,19,14,700,'white');
 for(let k=0;k<4;k++)rect(g,301+k*4,23-k*2.5,3,3+k*2.5,1,'white');
 stroke(g,'M323 17 Q330 11 337 17 M326 20 Q330 16 334 20 M329 23 H331','#fff',2);
 rect(g,344,14,22,11,3,null,'white');rect(g,346,16,18,7,1,'white');rect(g,367,17,2,5,1,'white');
 icon(g,'arrow',26,57,29,'white');rect(g,254,39,78,35,18,'#16394950','#ffffffdb',1.2);
 label(g,realm?'原照':'鱼境',266,56,15,600,'white');icon(g,'swap',311,57,17,'white');
 rect(g,340,39,35,35,18,'#16394950','#ffffffe0');for(let i=0;i<3;i++)rect(g,348+i*7.5,55,3.6,3.6,2,'white');
 let {ty,sz,metrics,loc,noteY,noteBottom}=layout;
 const nx=20;
 const text=meta.fish.trim(),len=Array.from(text).length;
 let fontSize=Math.min(sz,Math.max(25,(len>2?163:142)/len)),tw=Math.min(167,fontSize*len);
 if(!useDepth){ty=o.nameBelow?p+14:p-43;fontSize=Math.min(fontSize,48);tw=Math.min(150,fontSize*len)}
 let tone=useDepth||!o.nameBelow?'#fff':ink;
 g.save();g.shadowBlur=6;g.shadowColor='#063b4560';
 label(g,text,nx,ty,fontSize,400,tone,'left','Brush,'+sans,tw);g.restore();
 let base=ty+fontSize*.5,ax=nx+tw*.36;
 g.save();g.fillStyle='#ffc832';g.fill(new Path2D('M'+ax+' '+base+' q'+tw*.32+' -14 '+tw*.63+' -12 q'+(-tw*.35)+' 3 '+(-tw*.63)+' 16Z'));g.restore();
 icon(g,'pencil',nx+tw+20,ty+fontSize*.19,22,tone);
 for(let i=0;i<2;i++){
  let ctr=i?292:105,t=i?meta.mass:meta.length,unit=i?'kg':'cm';
  if(t!==''){
   const ff='Georgia,"Times New Roman",serif';
   g.font='italic 700 45px '+ff;const width=Math.min(115,g.measureText(t).width);
   let start=ctr-(width+(i?27:33)+4)/2;
   label(g,t,start,metrics,45,'italic 700','#002f36','left',ff,115);
   label(g,unit,start+width+4,metrics+6,22,'italic 600','#002f36','left',ff,i?27:33)
  }else label(g,'待补充',ctr,metrics,23,550,ink,'center');
  label(g,i?'重量':'长度',ctr,metrics+32,18,500,ink,'center')
 }
 stroke(g,'M196 '+(metrics-9)+'v47','#23737859',1);
 icon(g,'map',36,loc,22);label(g,meta.place||'待补充',54,loc,17,600,ink,'left',sans,111);
 stroke(g,'M174 '+(loc-8)+'v17','#226c6b80',1);
 icon(g,'clock',205,loc,21);label(g,meta.time||'时间待补充',222,loc,16,600,ink,'left',sans,151);
 const h=noteBottom-noteY;
 rect(g,14,noteY,365,h,h/2,'#ffffff49','#ffffffed',1.2);
 const yy=noteY+h/2;
 let str=(meta.note||'写下今天的故事…').replace(/\s+/g,' ');
 g.font='500 17px '+sans;let a=Array.from(str);
 if(g.measureText(str).width>270){while(a.length&&g.measureText(a.join('')+'…').width>270)a.pop();str=a.join('')+'…'}
 label(g,str,30,yy,17,500,meta.note?ink:'#4e8588','left',sans,270);
 icon(g,detail?'pencil':'mic',326,yy,21);icon(g,'next',356,yy,17);
 if(detail){
  const my=Math.max(732,noteBottom+21);label(g,'鱼获记忆',20,my,20,700);stroke(g,'M20 '+(my+16)+' q38 -3 79 -1','#f0c551',2);
  for(const x of [134,259])stroke(g,'M'+x+' 793v37','#15646655',1);
  ['image','camera','video'].forEach((k,i)=>{icon(g,k,70+126*i,794,28);label(g,['添加影像','继续拍照','录制视频'][i],70+126*i,825,16,500,ink,'center')})
 }else{
  for(let i=0;i<2;i++){
   let bg=g.createLinearGradient(0,779,0,836);bg.addColorStop(0,i?'#fff0bd':'#f6ffffb9');bg.addColorStop(1,i?'#ffe3a0':'#c9f6f68f');
   rect(g,14+i*187,779,178,57,29,bg,'#fff',1.4);
   label(g,i?'保存鱼获':'保存并补充',103+i*187,807,20,700,ink,'center')
  }
 }
 rect(g,127,857,139,5,3,'#083339');
 if(guides&&!realm){
  g.save();g.setLineDash([5,4]);rect(g,16,32,361,p-68,3,null,'#fff',1.1);rect(g,0,30,63,58,8,'#ffb04350','#ffecb2');rect(g,234,30,159,58,8,'#ffb04350','#ffecb2');stroke(g,'M0 '+p+'H393','#07565f',1);g.restore();
  if(o.rect){let [a,b,c,d]=o.rect;rect(g,a,b,c-a,d-b,3,'#03ffb113',item.override?'#ffbf3b':'#18ffbf',2.2)}
 }
 return {noteY,noteBottom,metrics,loc,ty}
}