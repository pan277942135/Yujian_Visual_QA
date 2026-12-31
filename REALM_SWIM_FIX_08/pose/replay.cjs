// Run from a Node environment with Playwright and Chromium already available. Never bundles a model or a runtime dependency into the app.
const {chromium}=require('playwright'), fs=require('node:fs'), path=require('node:path'), z=require('node:zlib'), crypto=require('node:crypto')
const {pathToFileURL}=require('node:url'),assert=require('node:assert/strict')
const gold=require('./results.json'),root=process.argv[2],all=process.argv.includes('--all')
if(!root || root.startsWith('-'))throw Error('Usage: node replay.cjs EMPTY_OUTPUT_DIR [--all]')
fs.mkdirSync(root,{recursive:true});assert(!fs.readdirSync(root).length,'new output directory required')
;(async()=>{
const b=await chromium.launch(process.env.CHROME?{executablePath:process.env.CHROME}:{})
try{
const p=await b.newPage()
await p.goto(pathToFileURL(path.join(__dirname,'R1.html')).href)
await p.waitForFunction(()=>typeof sources!=='undefined'&&sources?.length===5)
const digest=x=>crypto.createHash('sha256').update(x).digest('hex')
const out=['key\tn\trgba_sha256\tid\tstress\tangle\tmirror\tout\thx\thy\tdx\tdy\tturn_deg\tdir\teye_x\teye_y\ttail_x\ttail_y\tdorsal_x\tdorsal_y']
let mismatch=0
for (let [i,rows] of gold.entries()) for (let [j,r] of rows.entries()){
 if(!all&&(i!==0||r.mirror||r.angle||r.stress!=='normal'))continue
 const q=await p.evaluate(({i,r})=>{
   let a=raster(samples[r.id],sources[r.id],r.angle,!!r.mirror,r.stress,configs[i][1])
   let v=solvePose(a.pixels,a.N),s=''
   for(let k=0;k<a.pixels.length;k+=16384)s+=String.fromCharCode(...a.pixels.subarray(k,k+16384))
   return {n:a.N,data:btoa(s),state:rate(a,v),h:v.head,d:v.dorsal,t:v.turn,dir:v.dir||0,g:[...a.E,...a.F,...a.D]}
 },{i,r})
 const key=i+'_'+String(j).padStart(3,'0'),raw=Buffer.from(q.data,'base64')
 assert.equal(raw.length,4*q.n*q.n)
 if(q.state!==r.out||q.dir!==r.dir||(q.t==null?null:+q.t.toFixed(2))!==r.turn){console.warn('renderer delta',key);mismatch++}
 fs.writeFileSync(path.join(root,key+'.rgba.gz'),z.gzipSync(raw,{level:2}))
 out.push([key,q.n,digest(raw),r.id,r.stress,r.angle,r.mirror,q.state,...q.h||['',''],...q.d||['',''],q.t,q.dir,...q.g].join('\t'))
}
fs.writeFileSync(path.join(root,'oracle.tsv'),out.join('\n')+'\n')
console.log(b.version(),out.length-1,'rows',mismatch,'different from frozen run')
if(mismatch)process.exitCode=1
}finally{await b.close()}
})()
