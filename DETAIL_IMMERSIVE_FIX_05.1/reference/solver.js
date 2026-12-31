function solve(item,mode='auto',manualP=0){
 let now=performance.now(),{img,extra}=item,I=img.width,J=img.height,b=item.override||item.boxes[item.which||0]?.b,base=baseHeight(I/J),p0=manualP||base;
 const expected=b&&b.map((v,i)=>v*(i%2?J:I));
 const done=o=>{
   let {p,s,x,y}=o;
   o.crop=[lim(-x/(s*I)),lim(-y/(s*J)),lim((W-x)/(s*I)),lim((p-y)/(s*J))];
   o.rect=expected?.map((v,i)=>v*s+(i%2?y:x));
   o.keep=b?lim(Math.max(0,Math.min(b[2],o.crop[2])-Math.max(b[0],o.crop[0]))*Math.max(0,Math.min(b[3],o.crop[3])-Math.max(b[1],o.crop[1]))/area(b)):null;
   o.cover=(o.crop[2]-o.crop[0])*I*s*(o.crop[3]-o.crop[1])*J*s/(W*p);
   o.nameRight=!!(o.rect&&o.rect[0]<179&&o.rect[3]>p-82&&o.rect[2]<217);
   o.nameBelow=!!(o.rect&&o.rect[0]<179&&o.rect[3]>p-82&&!o.nameRight);
   o.base=base;o.elapsed=performance.now()-now;return o
 }
 if(mode==='center'){let s=Math.max(W/I,p0/J);return done({p:p0,s,x:(W-I*s)/2,y:(p0-J*s)/2,level:'居中裁剪'})}
 function whole(p,level){let s=Math.min((W-32)/I,(p-121)/J);return done({p,s,x:(W-I*s)/2,y:82+(p-121-J*s)/2,level})}
 if(mode==='fit'||!b)return whole(p0,mode==='fit'?'完整原图':'L4');
 let [x1,y1,x2,y2]=expected,[a,c,d,e]=expected;
 if(extra){a=Math.min(a,extra[0]*I);d=Math.max(d,extra[2]*I);c=Math.min(c,extra[1]*J);e=Math.max(e,extra[3]*J)}
 let bw=d-a,bh=e-c,fx=(x1+x2)/2,fy=(y1+y2)/2,wide=(x2-x1)/(y2-y1)>1.6,span=Math.max(b[2]-b[0],b[3]-b[1]),short=span<.5;
 let heights=new Set([p0]);
 if(!manualP){
   for(let k=4;k<hi-lo+4;k+=4){heights.add(Math.min(hi,p0+k));heights.add(Math.max(lo,p0-k))}
   for(let t of [32,88])for(let p of [J*361/bw,(t+36)+W*bh/I,(t+36)*J/Math.max(1,J-bh),W*J/I,361*J/Math.max(1,e)])heights.add(bounds(p,lo,hi))
 }
 let best,soft;
 for(let p of heights){
   let fill=Math.max(W/I,p/J);
   for(let top of [32,88]){
     let safe=Math.min(361/bw,(p-top-36)/bh);
     let desired=Math.min((short?.61:.84)*W/(x2-x1),.77*(p-36-top)/(y2-y1));
     let scales=new Set([fill,Math.min(safe,Math.max(fill,Math.min(desired,fill*(short?1.48:1.08)))),Math.min(fill,safe),Math.min(W/I,safe),Math.min(p/J,safe)]);
     for(let s of scales){
      if(s>safe+.000001)continue;
      let xx=16-a*s,xx2=377-d*s,yy=top-c*s,yy2=p-36-e*s;
      let X=Math.max(xx,W-I*s),X2=Math.min(xx2,0),Y=Math.max(yy,p-J*s),Y2=Math.min(yy2,0);
      let full=X<=X2+1e-5&&Y<=Y2+1e-5;
      if(!full){X=xx;X2=xx2;Y=yy;Y2=yy2}
      let tx=W*(short?.5+(fx/I-.5)*.3:.50)-fx*s,ty=p*(wide&&fy/J>.52?.60:.51)-fy*s;
      let x=bounds(tx,X,X2),y=bounds(ty,Y,Y2);
      if(!full){if(I*s<W)x=(W-I*s)/2;if(J*s<p)y=(p-J*s)*.38;x=bounds(bounds(x,Math.min(W-s*I,0),Math.max(W-s*I,0)),X,X2);y=bounds(bounds(y,Math.min(p-s*J,0),Math.max(p-s*J,0)),Y,Y2)}
      if(c*s+y<88-.0001&&(a*s+x<63||d*s+x>234))continue;
      let cover=lim((Math.min(W,x+I*s)-Math.max(0,x))*(Math.min(p,y+J*s)-Math.max(0,y))/W/p);
      let keep=lim(cover*W*p/(I*J*s*s)),subject=Math.max((x2-x1)*s/W,(y2-y1)*s/p);
      let score=25*(1-Math.abs(subject-(short?.61:.84)))+20*cover+15*(1-Math.abs(tx-x)/W-Math.abs(ty-y)/p)+10*keep+5*(1-Math.abs(p-base)/(hi-lo))+5*Math.min(1,1/s);
      if(extra)score+=20;
      if(!full)score-=40*(1-cover);
      if(y+y2*s>p-82&&x+x1*s<179&&x+x2*s>217)score-=2;
      let opt={s,x,y,p,score,cover,level:full?(Math.abs(p-base)<.01?'L1':'L2'):'L3'};
      if(full&&(!best||score>best.score))best=opt;
      if(!full&&(!soft||score>soft.score))soft=opt;
     }
   }
 }
 return best?done(best):soft&&soft.cover>=.64?done(soft):whole(p0,'L4')
}

