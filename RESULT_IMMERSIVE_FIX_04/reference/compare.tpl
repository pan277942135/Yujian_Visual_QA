<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>渔见 · 04 视觉校对</title>
<style>/*FONT*/
body{margin:auto;max-width:970px;padding:22px;background:#f3f8f7;color:#103f41;font:15px/1.6 system-ui}h1{font-size:25px;margin:0 0 8px}section{display:grid;grid-template-columns:1fr 1fr;gap:3%}figure{margin:0}img,canvas{width:100%;border-radius:16px}figcaption{margin:10px 0;font-weight:bold}button{background:white;border:1px solid #adc8c5;padding:9px 16px;border-radius:24px;font:inherit;color:inherit;cursor:pointer}button[aria-pressed=true]{background:#06585b;color:white}p{font-size:14px}output{display:block;padding-top:7px;color:#236266}label{white-space:nowrap}nav{display:flex;flex-wrap:wrap;align-items:center;gap:10px}a{color:#075b5e}</style>
<h1>渔见 AI　·　识别结果校对</h1>
<nav><button aria-pressed="true" onclick="pick(0)">草鱼</button><button aria-pressed="false" onclick="pick(1)">鳜鱼</button><label><input id="empty" type="checkbox" onchange="paint04()">空值</label><label><input id="guides" type="checkbox" onchange="paint04()">构图辅助线</label></nav>
<output id="measure">载入中…</output><section><figure><figcaption>原型中心 · 独立稿</figcaption><img src="###HERO###"></figure><figure><figcaption>冻结算法 · 同图试算</figcaption><canvas id="phone"></canvas></figure></section>
<p>左图负责视觉风格，右图运行 R28-B.1 的构图、水光和控件绘制。两种原片使用人工估计保护区以演示取景，保留历史空态与矩形保护逻辑。生产按合同升级为真实蒙版柔性保护和独立单位。示意值、状态栏、图框仅供视觉校对，不能用作端侧检测结果或设备验收证据。</p>
<script>
/*MODULES*/
const $04=id=>document.getElementById(id);
let active04=0,items04;
function pick(n){active04=n;document.querySelectorAll('button').forEach((x,i)=>x.setAttribute('aria-pressed',i===n));paint04()}
function paint04(){if(!items04)return;let x=items04[active04],e=$04('empty').checked;x.meta={fish:x.name,place:e?'':'太湖·东山',time:'2026-12-30 10:28',length:e?'':'68.5',mass:e?'':'4.20',note:e?'':'今天的鱼获值得纪念！'};let o=solve(x),info=drawPhone($04('phone'),x,o,{guides:$04('guides').checked});$04('measure').textContent=x.name+'　'+o.level+'　393 × 872　照片高 '+o.p.toFixed(1)+'　水线基准 '+plan(o,x,false).line.toFixed(1)+'　指标 '+info.metrics.toFixed(1)}
(async()=>{await document.fonts.load('48px Brush');waterPic=await loadImage('###WATER###');items04=[{i:1,name:'草鱼',boxes:[],override:[.013,.474,.99,.671],img:await loadImage('###GRASS###')},{i:2,name:'鳜鱼',boxes:[],override:[.155,.175,.65,.904],img:await loadImage('###FISH###')}];paint04()})().catch(e=>{$04('measure').textContent=e.message;throw e});
</script></html>
