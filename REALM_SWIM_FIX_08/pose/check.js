const {solvePose}=require('./FishPose.js')
const assert=require('node:assert/strict')
const results=require('./results.json')
const n=256,blank=new Uint8ClampedArray(n*n*4)
assert.equal(solvePose(blank,n).head,null)
for(let rot of [0,Math.PI/4,Math.PI/2]){
  let shape=blank.slice()
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){
    let a=x-127.5,b=y-127.5
    if(((a*Math.cos(rot)+b*Math.sin(rot))/110)**2+((b*Math.cos(rot)-a*Math.sin(rot))/32)**2<1)shape.set([80,80,80,255],4*(x+n*y))
  }
  assert.equal(solvePose(shape,n).head,null)
}
for (let r of results){
 assert.equal(r.length,400)
 assert.equal(new Set(r.map(x=>[x.id,x.angle,x.mirror,x.stress].join())).size,400)
}
const counts=results.flat().reduce((c,x)=>(c[x.out]=(c[x.out]||0)+1,c),{})
assert.deepEqual(counts,{correct:1269,skip:320,headOnly:11})
console.log('Symmetric and empty fixtures abstained. Validated stored rows only. To rerun the image tests open the HTML.',counts)
