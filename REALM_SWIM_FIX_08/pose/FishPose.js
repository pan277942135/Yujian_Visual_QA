'use strict';
const rad=Math.PI/180, limit=(x,l=0,h=1)=>Math.max(l,Math.min(h,x)), median=arr=>arr.slice().sort((a,b)=>a-b)[arr.length>>1]??0
// Production candidate for offline evaluation. Input = a square RGBA instance crop.
// No species, EXIF angle, filename, known orientation or landmark labels as inputs.
function solvePose(rgba,n) {
  const initial=atScale(rgba,n,80)
  if(initial.head||!initial.pos||initial.reason.includes('冲突'))return initial
  // Rebin the same silhouette, never a new fish. Resist profile aliasing at oblique angles.
  // Coarse and fine partitions do not count as independent anatomical evidence.
  const retry=[60,96,112].map(size=>atScale(rgba,n,size))
  if(retry.some(t=>t.reason.includes('冲突')))return initial
  const ok=retry.filter(t=>t.head&&t.tailVote)
  if(ok.length<2||ok.some(t=>t.h!==ok[0].h))return initial
  const agree=ok.filter(t=>t.dir&&t.dorsalSkin)
  if(agree.length>=2&&agree.every(t=>t.dir===agree[0].dir)&&!ok.some(t=>t.dir&&t.dir!==agree[0].dir))
    return {...agree[0],reason:'多尺度轮廓复核',retry:true}
  return {...ok[0],reason:'多尺度仅确认头尾',retry:true,turn:null,dir:0,dorsal:null}
}
function atScale(rgba, n, len) {
  const lum=new Float32Array(n*n).fill(-1),pts=[]
  let X=0,Y=0,XX=0,YY=0,XY=0
  for(let i=0;i<n*n;i++){
    if(rgba[4*i+3]<130)continue
    const x=i%n,y=(i/n)|0
    pts.push(i);X+=x;Y+=y;XX+=x*x;XY+=x*y;YY+=y*y
    lum[i]=(rgba[4*i]*.3+rgba[4*i+1]*.58+rgba[4*i+2]*.12)
  }
  const M=pts.length
  const abstain=reason=>({reason,head:null,turn:null})
  if(M<600)return abstain('可见区域不足')
  X/=M;Y/=M;XX=XX/M-X*X;YY=YY/M-Y*Y;XY=XY/M-X*Y
  if(Math.hypot(XX-YY,2*XY)<.34*(XX+YY))return abstain('主轴不稳定')
  const a=Math.atan2(2*XY,XX-YY)/2,c=Math.cos(a),s=Math.sin(a)
  const U=i=>(i%n-X)*c+(((i/n)|0)-Y)*s,V=i=>-(i%n-X)*s+(((i/n)|0)-Y)*c
  const A=pts.map(U).sort((a,b)=>a-b)
  const l=A[Math.floor(M*.003)],r=A[Math.floor(M*.997)],L=r-l
  if(L<74)return abstain('有效体长不足')
  const joint=u=>limit(Math.floor((u-l)*len/L),0,len-1)
  const bins=Array.from({length:len},()=>[])
  for (const i of pts){bins[joint(U(i))].push(V(i))}
  if(bins.slice(3,-3).some(b=>!b.length))return abstain('躯干断裂')
  bins.forEach(b=>b.sort((x,y)=>x-y))
  const lo=bins.map(b=>b[Math.floor(.025*b.length)]??0),hi=bins.map(b=>b[Math.floor(.975*b.length)]??0)
  const widths=lo.map((v,i)=>hi[i]-v+1), center=lo.map((v,i)=>(hi[i]+v)/2)
  const trunk=median(widths.slice(Math.round(len*.325),Math.round(len*.675)))
  if(trunk<12 || L/trunk<1.55)return abstain('有效横截面不足')
  const xy=(u,v)=>[X+c*u-s*v,Y+s*u+c*v],project=(u,v)=>{
    let [i,j]=xy(u,v);i=Math.round(i);j=Math.round(j)
    return i<0||j<0||i>=n||j>=n?-1:lum[j*n+i]
  }
  // Per-flank comparison in local cross sections, avoiding light backgrounds and edge pixels.
  const bands=[],shoulder=[]
  for(let j=Math.round(len*.25);j<Math.round(len*.75);j++){
    const u=l+(j+.5)*L/len,d=widths[j],m=center[j]
    const side=t=>median([.24,.28,.32,.36,.4].map(f=>project(u,m+t*d*f)).filter(v=>v>=0))
    const x=side(-1),y=side(1)
    if(x&&y){bands.push((x-y)/(x+y+15));shoulder.push({j,diff:(x-y)/(x+y+15)})}
  }
  const shade=median(bands),consistency=bands.filter(v=>v*shade>0).length/Math.max(1,bands.length)
  // Sample concentric rings at both ends. Reject weak or incomplete sectors.
  const rings=[]
  for(let d=Math.max(1.6,trunk*.034);d<=trunk*.145;d*=1.25) {
    const make=t=>Array.from({length:16},(_,i)=>Math.round(t*d*Math.sin(i*Math.PI/8))*n+Math.round(t*d*Math.cos(i*Math.PI/8)))
    rings.push([make(.56),make(1.35),make(1.95),d])
  }
  function side(sign){
    const w=sign>0?widths.slice().reverse():widths
    const band=(i,count=5)=>median(w.slice(Math.round(i*len/80),Math.round((i+count)*len/80)))
    let neck=6
    for(let j=7;j<=21;j++) if(band(j)<band(neck))neck=j
    const waist=band(neck)/trunk
    const tip=Math.max(...Array.from({length:Math.max(2,neck-4)},(_,i)=>band(i+1,4)))/trunk
    const expansion=tip/Math.max(waist,.04)
    // A flaring distal section has to grow again after a constriction.
    // Treat the correlated neck/fan cross sections as one shape family.
    const rebound=limit((expansion-.96)/.285)
    const tail=limit((.93-waist)/.53)*.24+rebound*.57+limit((band(23,9)/trunk-waist)/.45)*.19
    let eye=0,point=null,eyev=0,er=0
    const end=sign>0?r:l
    for (const i of pts){
      const u=U(i),z=(end-u)*sign/L
      if(z<.026||z>.265 ||lum[i]>120)continue
      const x=i%n,y=(i/n)|0
      for (const [inside,mid,outer,d] of rings) {
        if(Math.min(x,y,n-1-x,n-1-y)<2*d)continue
        const base=Math.max(lum[i],8)
        let total=0,good=0,ok=0,dark=0,quiet=0
        for(let b=0;b<16;b++){
          const q=lum[i+inside[b]],m=lum[i+mid[b]],o=lum[i+outer[b]]
          if(q<0||Math.max(m,o)<0)continue
          const bg=Math.max(m,o),contrast=(bg-q)/(bg+q+15)
          ok++;if(q<base*1.45+12)dark++
          if(contrast>.19&&bg-base>13)good++
          total+=limit(contrast/.61)
          if(Math.min(m,o)>=0&&Math.min(m,o)>base+11)quiet++
        }
        if(ok<9||good<7||dark<7)continue
        const score=(.55*total/ok+.29*good/ok+.16*quiet/ok)*(.6+.4*ok/16)*(.65+.35*dark/ok)
        const rank=score*(.74+.26*limit((.27-z)/.116))
        if(rank>eye){eye=rank;point=[x,y];eyev=(V(i)-center[joint(u)])/Math.max(1,widths[joint(u)]);er=d}
      }
    }
    // Tapered tail: must be narrow across adjacent stations, not just a single mouth corner.
    const tapered=waist<.54 && band(1,6)<.48*trunk && band(7,6)<.62*trunk &&
      band(18,8)>band(7,6)*1.26 && band(25,9)>band(18,8)*1.03
    return {tail,tip,waist,eye,point,eyev,er,expansion,tapered}
  }
  const pos=side(1),neg=side(-1)
  const eDelta=pos.eye-neg.eye,tDelta=neg.tail-pos.tail
  const raw={widths,X,Y,c,s,L,trunk,pos,neg,eDelta,tDelta,shade,consistency}
  const unknown=reason=>({...raw,...abstain(reason)})
  const eyeVote=Math.max(pos.eye,neg.eye)>.67&&Math.abs(eDelta)>.13?Math.sign(eDelta):0
  
  const rear=tDelta>0?neg:pos,front=tDelta>0?pos:neg
  const strongFan=rear.waist<.76&&rear.expansion>1.10&&front.expansion<1.05&&Math.abs(tDelta)>.22
  const shortFan=rear.waist<.55&&rear.expansion>1&&front.expansion<.90&&Math.abs(tDelta)>.12&&rear.tip>.30
  const tailVote=strongFan||shortFan?Math.sign(tDelta):0
  // A single dark spot on a clearly flaring fan is insufficient to veto the fish.
  // Actual contradictory structural evidence still rejects either direction.
  const pupilSide=eDelta>0?pos:neg
  let usableEye=eyeVote
  if(eyeVote&&pupilSide.expansion>1.15&&pupilSide.waist<.67)usableEye=0
  if(usableEye*tailVote<0)return unknown('眼部与尾部证据冲突')
  const otherSide=usableEye>0?neg:pos
  if(!tailVote&&usableEye&&(!otherSide.tapered||pupilSide.tapered||Math.max(pos.eye,neg.eye)<.80))
    return unknown('眼点缺少独立轮廓支持')
  const h=usableEye||tailVote
  if(!h)return unknown('两端差异不足')
  const face=h>0?pos:neg,tail=h>0?neg:pos
  const dorsalEye=usableEye&&Math.abs(face.eyev)>.075?Math.sign(face.eyev):0
  // Weak flank lighting alone is insufficient. Seek a consistent pattern along the trunk.
  // Shoulder test reduces the influence of hands and caudal fins further back.
  const frontLight=shoulder.filter(b=>(h>0?len-1-b.j:b.j)/len<.45).map(b=>b.diff)
  const frontShade=median(frontLight)
  const sideSupported=Math.sign(frontShade)===Math.sign(shade)&&consistency>=.62&&
    Math.abs(frontShade)>.085&&frontLight.length>=10&&
    frontLight.filter(v=>v*shade>0).length>=.8*frontLight.length
  const dorsalSkin=(Math.abs(shade)>.068&&consistency>=.73||sideSupported)?Math.sign(shade):0
  const dorsalSign=dorsalEye*dorsalSkin<0?0:dorsalEye||dorsalSkin
  const head=[c*h,s*h]
  const dorsal=dorsalSign?[-s*dorsalSign,c*dorsalSign]:null
  const dir=dorsalSign?-h*dorsalSign:0

  const turn=dir?Math.atan2(-dir*head[1],dir*head[0])/rad:null
  return {...raw,frontShade,sideSupported,h,face,tail,eyeVote:usableEye,tailVote,head,dorsal,turn,dir,dorsalEye,dorsalSkin,
    reason:!dir?'只确定头尾':usableEye&&tailVote?'眼部与尾部一致':usableEye?'眼部主判':'尾部主判'}
}
if(typeof module!=="undefined")module.exports={solvePose}
