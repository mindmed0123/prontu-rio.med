// Capa 2400x1260 das matérias da Passagem de Plantão (beehiiv).
// Uso: node kit/capa-newsletter.js <saida.png> "<EDITORIA · TEMA>" "<título parte branca>" "<título parte verde>" "<data por extenso>" <nº edição>
const {chromium}=require('playwright');
(async()=>{const [out,kick,t1,t2,data,ed]=process.argv.slice(2);
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet"><style>
body{margin:0;width:2400px;height:1260px;background:#0E1A1F;color:#F3F0E8;position:relative;font-family:'Instrument Serif'}
.k{position:absolute;top:130px;left:144px;font:500 34px 'JetBrains Mono';letter-spacing:10px;color:#8A9499;text-transform:uppercase}
.b{position:absolute;top:110px;right:144px;display:flex;align-items:center;gap:28px;font-size:56px;color:#C9CED0}
.b i{font-style:normal;background:#E4E9EC;color:#0E1A1F;width:72px;height:72px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:50px}
.h{position:absolute;left:144px;right:260px;top:50%;transform:translateY(-52%);font-size:152px;line-height:1.02;letter-spacing:-3px}
.h span{color:#2EC4A6}
.r{position:absolute;left:144px;right:144px;bottom:220px;height:2px;background:#3E4D54}
.f{position:absolute;left:144px;bottom:120px;font-size:44px;color:#A9B1B4}
.e{position:absolute;right:144px;bottom:126px;font:500 32px 'JetBrains Mono';letter-spacing:8px;color:#2EC4A6}
</style></head><body><div class="k">${kick}</div><div class="b"><i>P</i>O Prontuário</div>
<div class="h">${t1} <span>${t2}</span></div><div class="r"></div><div class="f">Passagem de Plantão · ${data}</div><div class="e">EDIÇÃO ${ed}</div></body></html>`;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:1260}});
await p.setContent(html);await p.waitForTimeout(1500);await p.evaluate(()=>document.fonts.ready);
const ov=await p.evaluate(()=>{const h=document.querySelector('.h').getBoundingClientRect();return h.top<220||h.bottom>1020;});
await p.screenshot({path:out});await b.close();console.log(ov?'ATENCAO: titulo grande demais, encurte':'ok',out);})();
