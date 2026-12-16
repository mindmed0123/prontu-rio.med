// Story 1080x1920 a partir da capa do carrossel (ou da 1ª imagem do quiz).
// Uso: node kit/story.js <capa.jpg> <saida.png> ["RÓTULO"]   (depois converta para JPEG)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const img='data:image/jpeg;base64,'+require('fs').readFileSync(process.argv[2]).toString('base64');const rot=(process.argv[4]||'Novo no feed');
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=JetBrains+Mono:wght@700&display=swap" rel="stylesheet"><style>
body{margin:0;width:1080px;height:1920px;background:#0E1A1F;position:relative;overflow:hidden}
.bg{position:absolute;inset:-80px;background:url('${img}') center/cover;filter:blur(50px);opacity:.25}
.lg{position:absolute;top:140px;width:100%;text-align:center;font:400 64px 'Instrument Serif';color:#F3F0E8}
.rt{position:absolute;top:300px;left:50%;transform:translateX(-50%);background:#2EC4A6;color:#0E1A1F;font:700 30px 'JetBrains Mono';letter-spacing:5px;text-transform:uppercase;padding:14px 26px;white-space:nowrap}
.cp{position:absolute;top:400px;left:90px;width:900px;height:1125px;object-fit:cover;box-shadow:0 40px 100px rgba(0,0,0,.6)}
.ft{position:absolute;bottom:170px;width:100%;text-align:center;font:700 28px 'JetBrains Mono';letter-spacing:4px;color:#8A9397}
</style></head><body><div class="bg"></div><div class="lg">O Prontuário</div><div class="rt">${rot}</div><img class="cp" src="${img}"><div class="ft">@OPRONTUARIO.MED</div></body></html>`;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(html);await p.waitForTimeout(2000);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:process.argv[3]});await b.close();console.log('ok',process.argv[3]);})();
