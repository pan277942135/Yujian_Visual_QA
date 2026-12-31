<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>渔见 AI · 识鱼背景对比</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f0f6f5;color:#0a363d;font:14px system-ui,"PingFang SC","Noto Sans CJK SC",sans-serif;-webkit-tap-highlight-color:transparent}
main{width:min(1140px,97%);margin:auto;padding:18px 0}header,nav,section,footer,figure,figcaption,.row{display:flex;align-items:center;justify-content:center}
header{justify-content:space-between;gap:10px;flex-wrap:wrap;margin:auto auto 16px;max-width:1000px}h1{font-size:20px;margin:0;font-weight:650}small{color:#4a7479;font-size:12px;letter-spacing:1px}nav,.row{background:#e2eceb;border-radius:24px;padding:3px;gap:2px}
button{font:inherit;font-size:13px;border:0;border-radius:22px;padding:8px 15px;background:none;color:#366267;cursor:pointer;white-space:nowrap}
button[aria-pressed=true]{color:white;background:#0b575b}section{gap:clamp(8px,2vw,30px);align-items:start}figure{margin:0;flex-direction:column;width:min(30%,calc((100svh - 194px)*.45182));min-width:170px}
.phone{width:100%;aspect-ratio:694/1536;position:relative;isolation:isolate;overflow:hidden;container-type:inline-size;border-radius:5%/2.26%;background:#c4ebe8;box-shadow:0 6px 20px #06384614;touch-action:pan-y;user-select:none;cursor:zoom-in}
img{position:absolute;display:block;pointer-events:none}
.base,.wave{width:100%;height:100%;inset:0}
.wave{--fade:linear-gradient(180deg,transparent 63.8%,rgba(0,0,0,.067) 68.37%,rgba(0,0,0,.933) 77.17%,#000 80.73%);mask-image:var(--fade);-webkit-mask-image:var(--fade)}
.shutter{width:23.343%;height:auto;left:50%;top:87.24%;transform:translate(-50%,-50%);filter:drop-shadow(0 1.15cqw 1.3cqw #07383850)}
.picture{position:absolute;left:50%;top:39.71354%;transform:translate(-50%,-50%);width:84.15%;aspect-ratio:3/4;border-radius:6.196cqw;overflow:hidden;box-shadow:0 1.58cqw 4.61cqw #000e1595}
.picture img{inset:0;width:100%;height:100%;object-fit:contain}
.picture:after{content:"";position:absolute;inset:0;border-radius:inherit;border:.27cqw solid #e5fffbd1;border-right-color:#fff2cb5a;border-bottom-color:#d2f1ed91}
.status{background:#effffbe3;border:.18cqw solid #ffffffc0;border-radius:20cqw;position:absolute;top:77.67%;left:37.176%;width:25.648%;height:3.906%;display:grid;place-items:center;font-size:3.6cqw;font-weight:600;color:#094946}
[data-photo=grass] .picture{aspect-ratio:941/1672}
[data-photo=bare] :is(.wave,.shutter),:is([data-photo=bare],[data-photo=water]) :is(.picture,.status){display:none}
figcaption{gap:9px;margin-top:12px;font-weight:600;font-size:16px}b{font-size:11px;background:#0d505a;color:white;border-radius:50%;width:22px;height:22px;display:grid;place-items:center}figure:nth-child(2) b{background:#147555}figure:nth-child(3) b{background:#135896}
footer{gap:12px;margin-top:13px;color:#52787b;font-size:12px;flex-wrap:wrap}
a{color:#086766;text-decoration:none;font-size:12px;font-weight:500;border-bottom:1px solid #97bfbb}
[data-focus] figure{display:none}
[data-focus=A] figure:nth-child(1),[data-focus=B] figure:nth-child(2),[data-focus=C] figure:nth-child(3){display:flex;width:min(91vw,calc((100svh - 203px)*.45182));min-width:210px}
[data-focus] .phone{cursor:zoom-out}
@media(max-width:740px){main{padding:10px 0}header{flex-direction:column;gap:8px;margin-bottom:10px}h1{font-size:17px}small{display:none}nav button, .row button{padding:7px 12px;font-size:12px}figure{width:31%;min-width:0}section{gap:6px}figcaption{font-size:12px;gap:4px;margin-top:8px;flex-wrap:wrap}figcaption a{flex-basis:68%;text-align:center;border:none}b{width:17px;height:17px;font-size:10px}footer{flex-direction:column;gap:6px;margin-top:8px}.phone{border-radius:5%/2.26%} [data-focus] figcaption a{flex-basis:auto;margin-left:8px}}
</style><main data-photo="mandarin"><header><div><h1>渔见 AI · 识鱼背景对比</h1><small>拍照识鱼 R27　/　静态合成预览</small></div><nav><button data-mode="bare">纯背景</button><button data-mode="water">水波与快门</button><button data-mode="mandarin" aria-pressed="true">鳜鱼</button><button data-mode="grass">草鱼</button></nav></header>
<section></section><footer><div class="row"><button data-view="" aria-pressed="true">并排</button><button data-view="A">A 深青</button><button data-view="B">B 翡翠</button><button data-view="C">C 蓝湾</button></div><span>点画面放大或收起，左右滑动切换方案</span></footer></main>
<script>
const src=###,main=document.querySelector('main'),panel=document.querySelector('section'),names=['深青水晶','翡翠天光','蓝湾流光'],keys='ABC';
function view(k){if(k) main.dataset.focus=k;else delete main.dataset.focus;document.querySelectorAll('[data-view]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.view===k))}
function step(d){view(keys[main.dataset.focus?(keys.indexOf(main.dataset.focus)+d+3)%3:d===1?0:2])}
for(let i=0;i<3;i++){
 const k=keys[i],fig=document.createElement('figure');
 fig.innerHTML='<div class="phone" role="button" tabindex="0" aria-label="切换'+names[i]+'大图"><img class="base" alt=""><img class="wave" alt=""><div class="picture"><img alt=""></div><img class="shutter" alt=""><span class="status">鱼种识别中</span></div><figcaption><b>'+k+'</b>'+names[i]+'<a>下载原图</a></figcaption>';
 const p=fig.firstChild,link=fig.querySelector('a');p.querySelectorAll('img').forEach((n,j)=>n.src=src[[k,'lake','mandarin','camera'][j]]);
 link.href=src[k];link.download='R27_'+k+'_'+names[i]+'.png';
 let x,y,moved=false;p.ontouchstart=e=>{x=e.touches[0].clientX;y=e.touches[0].clientY;moved=false};p.ontouchend=e=>{const dx=e.changedTouches[0].clientX-x;if(Math.abs(dx)>40&&Math.abs(e.changedTouches[0].clientY-y)<Math.abs(dx)){moved=true;step(dx<0?1:-1)}};p.onclick=()=>{if(!moved)view(main.dataset.focus?'':k);moved=false};p.onkeydown=e=>{if(e.key==='Enter')p.click()};panel.append(fig)
}
document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{let k=b.dataset.mode;main.dataset.photo=k;if(['mandarin','grass'].includes(k))document.querySelectorAll('.picture img').forEach(im=>im.src=src[k]);document.querySelectorAll('[data-mode]').forEach(n=>n.setAttribute('aria-pressed',n===b))});
document.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>view(b.dataset.view));document.onkeydown=e=>{if(e.key==='ArrowLeft')step(-1);if(e.key==='ArrowRight')step(1);if(e.key==='Escape')view('')};
if(innerWidth<741)view('A')
</script></html>
