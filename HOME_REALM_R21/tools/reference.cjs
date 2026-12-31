// Regenerate design evidence from the two unmodified HTML files. Not an Android result.
const { chromium }=require('playwright'), fs=require('fs'), path=require('path'), {pathToFileURL}=require('url')
process.chdir(path.join(__dirname,'..'))
;(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME||undefined,args:['--no-sandbox']})
 const errors=[],traces={},frames=[]
 try{
 for(const seq of [false,true]){
 const p=await browser.newPage({viewport:{width:393,height:850},deviceScaleFactor:1,isMobile:true,hasTouch:true})
 p.on('pageerror',e=>errors.push(e.message))
 const src=seq?'Yujian_Home_R2_1_Continuous.html':'Yujian_Home_R2_Frozen.html'
 await p.goto(pathToFileURL(path.resolve('reference',src)).href)
 await p.waitForFunction(()=>typeof ready!=='undefined'&&ready)
 await p.evaluate(async()=>{await document.fonts.ready;requestAnimationFrame=()=>0;setPlay(false);now=age=0})
 const snap=async(id,description)=>{
 const file='frames/'+id+'.jpg'
 await p.screenshot({path:file,type:'jpeg',quality:91,animations:'disabled'})
 frames.push([id,src,description,file])
 }
 if(!seq){
 for(let i of [0,1,2,3,4,5]){
 await p.evaluate(i=>{index=i;now=age=0;mode(false);render()},i)
 if(i<5)await snap('A'+i,'巡游起点 · 样片 '+i)
 if(i===0){
 for(let v of [.24,.5,.76]){
 await p.evaluate(v=>{slide=newSlide(1,1,v);slide.age=.35*v;render()},v)
 await snap('S'+Math.round(v*100),'向左拖动 '+Math.round(v*100)+'%')
 }
 await p.evaluate(()=>{slide=null;render();flip()})
 for(let t of [.27,.54,.81]){await p.evaluate(t=>{now=t;motion.elapsed=t;render()},t);await snap('F'+t*1000,'翻面 '+t*1000+' ms')}
 await p.evaluate(()=>{finish(motion);render()})
 }
 await p.evaluate(()=>{mode(true);now=1.08;render();withBridge(()=>reflection(now))})
 await snap('B'+i,'原照与玻璃 · 样片 '+i)
 }
 traces.patrol=await p.evaluate(()=>Array.from({length:1081},(_,i)=>swimming(i/60)))
 }else{
 traces.leap=await p.evaluate(()=>Array.from({length:289},(_,i)=>leapPose(i/60)))
 traces.contacts=[]
 for(let i of [1,0,3,4,5,6]){
 await p.evaluate(i=>{now=0;begin(dims[i]);commit();setPlay(false)},i)
 const stops=[0,150,340,550,700,900,1060,1289,1290,1430,1600,1770,1920,2090,2240,2450,2650,2780,2910,3090,3260,3570,3900,4340,4700,4799,4800,4817,5400]
 for(let ms of stops){
 if(i!==1&&![0,700,1430,1920,2450,2910,3090,4800].includes(ms))continue
 await p.evaluate(ms=>{now=ms/1000;if(ms<4800)motion.elapsed=now;else{if(motion){motion.elapsed=4.8;finish(motion)}age=now-4.8}render()},ms)
 if(ms===3090)traces.contacts.push(await p.evaluate(()=>({sample:sample,origin:story.screen.origin,realm:current().realm,...Object.fromEntries(['lift','fling','fall','slap'].map(k=>[k,motion[k]]))})))
 if(i===1||i===0||[700,3090].includes(ms))await snap('L'+i+'_'+String(ms).padStart(4,'0'),'保存 · 样片 '+i+' · '+ms+' ms')
 }
 }
 }
 await p.close()
 }
 if(errors.length)throw Error(errors.join(','))
 fs.writeFileSync('data/trace.json',JSON.stringify(traces,(k,v)=>typeof v==='number'?+v.toFixed(6):v))
 fs.writeFileSync('data/frames.tsv',[['key','source','label','file'],...frames].map(r=>r.join('\t')).join('\n')+'\n')
 console.log('references',frames.length)
 }finally{await browser.close()}
})()
