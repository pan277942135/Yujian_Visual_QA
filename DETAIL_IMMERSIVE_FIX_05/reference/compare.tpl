<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>渔见 AI · 05 详情对照</title>
<style>/*FONT*/
*{box-sizing:border-box}body{background:#edf6f5;color:#103d40;max-width:1180px;margin:auto;padding:18px;font:15px/1.65 system-ui}h1{font-size:24px;margin:0}button{font:inherit;padding:6px 13px;border-radius:30px;border:0;background:#d0e8e5;color:inherit}button[aria-pressed=true]{color:white;background:#00625f}nav,section{display:flex;gap:12px;align-items:center}nav{flex-wrap:wrap}section{overflow-x:auto;align-items:flex-start;scroll-snap-type:x proximity}figure{margin:0;flex:1 0 250px;scroll-snap-align:start}canvas,img{width:100%;display:block;border-radius:14px}figcaption{color:#27655f;font-weight:700;padding-bottom:7px}output{display:block;padding:12px 0;font-variant-numeric:tabular-nums}small{display:block;margin:10px 0;color:#436963}</style>
<h1>渔见 AI　·　05 鱼获详情</h1><p>左侧复算真实样本，中间核对水线与表单材质，右侧核对详情结构。小屏横滑查看。</p>
<nav><button id="g" onclick="pick05(0)">草鱼</button><button id="m" onclick="pick05(1)">鳜鱼</button><button id="face" onclick="flip05()">查看 B 面稿</button><label><input type=checkbox id="none" onchange="paint05()">无框降级</label><label><input type=checkbox id="guides" onchange="paint05()">构图线</label></nav>
<output id="readout">读取中</output><section>
<figure><figcaption>自动构图 · 详情模式</figcaption><canvas id="phone"></canvas></figure>
<figure><figcaption>指定结果页 · 水光参照</figcaption><img src="###Result04.site###"></figure>
<figure><figcaption id="which">详情 R28-B.1 · A 面</figcaption><img id="ref" src="###Detail281-A###"></figure></section>
<small>使用原型检测器先前对原图输出的归一化框，离线重放冻结 JS，不运行 Android 或推理。B 面按钮仅切换右侧原稿。结果页按钮不带入详情。此页不可充当验收证据。</small>
<script>
/*MODULES*/
const vectors05=###DATA###,q05=k=>document.getElementById(k);
let active05=0,back05=false,items05;
function flip05(){back05=!back05;q05('ref').src=back05?'###Detail281-B###':'###Detail281-A###';q05('which').textContent='详情 R28-B.1 · '+(back05?'B':'A')+' 面';q05('face').textContent='查看 '+(back05?'A':'B')+' 面稿'}
function pick05(i){active05=i;paint05()}
function paint05(){if(!items05)return;let i=active05,x=items05[i],n=q05('none').checked;for(let j=0;j<2;j++)q05(j?'m':'g').setAttribute('aria-pressed',i===j);
let item={...x,boxes:n?[]:x.boxes},o=solve(item),e=n?x.noBox:x.o;
if(e.level!==o.level||['x','y','p','s','cover'].some(k=>Math.abs(e[k]-o[k])>1e-6))throw Error('参考向量不一致');
drawPhone(q05('phone'),item,o,{detail:true,guides:q05('guides').checked});
q05('readout').textContent=x.meta.fish+' · '+o.level+'　图窗高 '+o.p.toFixed(2)+'　原照覆盖 '+(o.cover*100).toFixed(2)+'%　水线 '+plan(o,item,false).line.toFixed(1)+'　坐标按 393 宽'}
(async()=>{await document.fonts.load('54px Brush','草鱼');waterPic=await loadImage('###waterPic###');items05=await Promise.all(vectors05.map(async(v,i)=>({...v,img:await loadImage(i?'###mandarin###':'###grass###'),meta:{fish:i?'鳜鱼':'草鱼',length:i?'18.0':'16.0',mass:i?'1.6':'2.0',place:'待补充',time:'2026-12-31 08:51',note:''}})));paint05()})().catch(e=>{q05('readout').textContent=e.message;throw e})
</script></html>
