# Reels nos modelos B (Foto e manchete) e C (Editorial tipográfico).
# Uso: python3 kit/reel/gen-reel-bc.py config.json saida.html
# config: {"modelo":"B"|"C", "scenes":[...], "end":{"t":"...","cta":"..."}}
#  Modelo B, cada cena: {"img":"caminho.jpg","fx":.5,"fy":.4,"kicker":"...","h":"manchete","foot":"fonte"}
#  Modelo C, cada cena: {"kicker":"...","h":"manchete em serifa (pode ter <i>)","t":"texto curto","foot":"fonte"}
# Renderize com kit/reel/render-reel.js (mesmo motor do modelo A).
import json,sys,base64,io
from PIL import Image
cfg=json.load(open(sys.argv[1])); out=sys.argv[2]; M=cfg['modelo']
FONTS='<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@500;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">'
BASE=''':root{--ink:#0E1A1F;--paper:#F3F0E8;--verde:#2EC4A6;--verde2:#1F7A6A;--cinza:#8A9397}
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:var(--ink)}
.scene{position:absolute;inset:0;opacity:0;overflow:hidden}.scene.on{opacity:1}
.mono{font-family:'JetBrains Mono',monospace;text-transform:uppercase}'''
def uri(path,fx,fy,W=1300,H=2310):
    im=Image.open(path).convert('RGB'); w,h=im.size; s=max(W/w,H/h)
    cw,ch=W/s,H/s; x0=(w-cw)*fx; y0=(h-ch)*fy
    im=im.crop((round(x0),round(y0),round(x0+cw),round(y0+ch)))
    if s<1: im=im.resize((W,H),Image.LANCZOS)
    print(path.split('/')[-1],'scale',round(s,3),'(<=1 is no upscale)')
    b=io.BytesIO(); im.save(b,'JPEG',quality=90); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
D=cfg.get('dur',4.2); S=[]; body=''; js=[]; t=0
sc=cfg['scenes']; n=len(sc)
if M=='B':
    css=BASE+'''
.ph{position:absolute;left:-110px;top:-195px;width:1300px;height:2310px;object-fit:cover;transform-origin:50% 40%}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,26,31,.55) 0%,rgba(14,26,31,0) 22%,rgba(14,26,31,0) 38%,rgba(14,26,31,.92) 66%,#0E1A1F 100%)}
.brand{position:absolute;top:120px;left:0;right:0;text-align:center;font:400 56px 'Instrument Serif',serif;color:#fff}
.cnt{position:absolute;top:210px;left:0;right:0;text-align:center;font:500 24px 'JetBrains Mono',monospace;letter-spacing:6px;color:rgba(255,255,255,.8)}
.box{position:absolute;left:80px;right:80px;bottom:300px;display:flex;flex-direction:column;gap:34px;align-items:flex-start}
.chip{background:var(--verde);color:var(--ink);font:700 28px 'JetBrains Mono',monospace;letter-spacing:5px;text-transform:uppercase;padding:12px 22px}
.hl{font:800 84px/1.04 'Inter Tight',sans-serif;letter-spacing:-2.5px;color:#fff}
.hl span{display:block;clip-path:inset(0 0 100% 0)}
.foot{position:absolute;left:80px;right:80px;bottom:170px;font:500 24px 'JetBrains Mono',monospace;letter-spacing:3px;color:rgba(255,255,255,.6);text-transform:uppercase}
.endv{background:var(--verde);color:var(--ink)}
.endv .mid{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:56px;padding:0 90px}
.endv .logo{font:400 140px 'Instrument Serif',serif;line-height:1}
.endv .t{font:800 96px/1.08 'Inter Tight',sans-serif;letter-spacing:-2px}
.endv .cta{font:700 30px 'JetBrains Mono',monospace;letter-spacing:5px;text-transform:uppercase;background:var(--ink);color:var(--paper);padding:26px 40px}
.endv .h2{position:absolute;bottom:150px;left:0;right:0;text-align:center;font:500 26px 'JetBrains Mono',monospace;letter-spacing:4px}'''
    for i,s in enumerate(sc):
        sid=f's{i+1}'; S.append((t,t+D))
        lines=''.join(f'<span>{l}</span>' for l in s['h'].split('|'))
        body+=f'''<div class="scene" id="{sid}"><img class="ph" src="{uri(s['img'],s.get('fx',.5),s.get('fy',.4))}"><div class="shade"></div>
<div class="brand">O Prontuário</div><div class="cnt">{i+1:02d} / {n:02d}</div>
<div class="box"><div class="chip">{s['kicker']}</div><div class="hl">{lines}</div></div><div class="foot">{s['foot']}</div></div>\n'''
        nl=len(s['h'].split('|'))
        parts=f"const a={t};q('#{sid} .ph').style.transform='scale('+(1.0+0.12*seg(t,a,a+{D}))+') translateY('+(-30*seg(t,a,a+{D}))+'px)';slideIn(q('#{sid} .chip'),E(seg(t,a+.15,a+.55)),30);"
        for j in range(nl):
            parts+=f"wipeUp(qa('#{sid} .hl span')[{j}],E(seg(t,a+.35+{j}*.22,a+.85+{j}*.22)));"
        parts+=f"slideIn(q('#{sid} .foot'),E(seg(t,a+1.1,a+1.6)),20);"
        js.append(f"if(t>={t}&&t<{t+D}){{{parts}}}"); t+=D
    e=cfg['end']; sid=f's{n+1}'; S.append((t,t+3.6))
    body+=f'''<div class="scene endv" id="{sid}"><div class="mid"><div class="logo">O Prontuário</div><div class="t">{e['t']}</div><div class="cta">{e.get('cta','Conte nos comentários')}</div></div><div class="h2">@oprontuario.med</div></div>\n'''
    js.append(f"if(t>={t}){{const a={t};q('#{sid}').style.clipPath='circle('+(150*E(seg(t,a,a+.6)))+'% at 50% 100%)';slideIn(q('#{sid} .logo'),E(seg(t,a+.3,a+.8)),30);slideIn(q('#{sid} .t'),E(seg(t,a+.5,a+1.1)));slideIn(q('#{sid} .cta'),E(seg(t,a+.9,a+1.4)),30);}}")
    t+=3.6
elif M=='C':
    css=BASE+'''
.paper{background:var(--paper);color:var(--ink)}
.prog{position:absolute;top:90px;left:80px;right:80px;display:flex;gap:12px}
.prog div{flex:1;height:8px;background:rgba(14,26,31,.12);overflow:hidden}.prog b{display:block;height:100%;background:var(--ink);transform-origin:left;transform:scaleX(0)}
.top{position:absolute;top:150px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:baseline}
.top .lg{font:400 50px 'Instrument Serif',serif}.top .k{font:700 24px 'JetBrains Mono',monospace;letter-spacing:5px;color:var(--verde2);text-transform:uppercase}
.idx{position:absolute;top:300px;left:66px;font:italic 400 420px/0.8 'Instrument Serif',serif;color:var(--verde);letter-spacing:-12px}
.rule{position:absolute;left:80px;right:80px;top:800px;height:4px;background:var(--ink);transform-origin:left;transform:scaleX(0)}
.hd{position:absolute;left:80px;right:80px;top:850px;font:400 132px/1.0 'Instrument Serif',serif;letter-spacing:-3px}
.hd i{color:var(--verde2)}
.hd .w{display:inline-block;opacity:0}
.tx{position:absolute;left:80px;right:120px;font:500 48px/1.3 'Inter Tight',sans-serif;color:#2B363B}
.foot{position:absolute;left:80px;right:80px;bottom:150px;font:500 24px 'JetBrains Mono',monospace;letter-spacing:3px;color:#5B666B;text-transform:uppercase;border-top:2px solid rgba(14,26,31,.2);padding-top:26px}
.wipe{position:absolute;inset:0;background:var(--ink);transform:translateX(-100%)}
.endc{background:var(--ink);color:var(--paper)}
.endc .q{position:absolute;left:80px;right:80px;top:560px;font:italic 400 150px/0.98 'Instrument Serif',serif;letter-spacing:-4px}
.endc .q b{font-style:normal;color:var(--verde);font-weight:400}
.endc .cta{position:absolute;left:80px;bottom:330px;font:700 30px 'JetBrains Mono',monospace;letter-spacing:5px;text-transform:uppercase;color:var(--ink);background:var(--verde);padding:26px 40px}
.endc .lg{position:absolute;left:80px;right:80px;bottom:150px;display:flex;justify-content:space-between;font:400 54px 'Instrument Serif',serif}
.endc .lg span{font:500 26px 'JetBrains Mono',monospace;letter-spacing:4px;align-self:center;color:var(--cinza)}'''
    prog=''.join('<div><b></b></div>' for _ in range(n))
    for i,s in enumerate(sc):
        sid=f's{i+1}'; S.append((t,t+D))
        words=' '.join(f'<span class="w">{w}</span>' for w in s['h'].replace('<i>','<i>\x00').split(' '))
        words=words.replace('\x00','')
        tl=s.get('ttop',1330)
        body+=f'''<div class="scene paper" id="{sid}"><div class="prog">{prog}</div><div class="top"><span class="lg">O Prontuário</span><span class="k">{s['kicker']}</span></div>
<div class="idx">{i+1:02d}</div><div class="rule"></div><div class="hd">{words}</div><div class="tx" style="top:{tl}px">{s['t']}</div><div class="foot">{s['foot']}</div><div class="wipe"></div></div>\n'''
        parts=f"const a={t};qa('#{sid} .prog b').forEach((b,j)=>b.style.transform='scaleX('+(j<{i}?1:j=={i}?seg(t,a,a+{D}):0)+')');"
        parts+=f"slideIn(q('#{sid} .idx'),E(seg(t,a,a+.5)),80);q('#{sid} .rule').style.transform='scaleX('+IO(seg(t,a+.15,a+.75))+')';"
        parts+=f"qa('#{sid} .hd .w').forEach((w,j)=>slideIn(w,E(seg(t,a+.35+j*.06,a+.75+j*.06)),40));"
        parts+=f"slideIn(q('#{sid} .tx'),E(seg(t,a+1.2,a+1.7)),30);slideIn(q('#{sid} .foot'),E(seg(t,a+1.5,a+2)),20);"
        parts+=f"q('#{sid} .wipe').style.transform='translateX('+(-100+100*IO(seg(t,a+{D}-.35,a+{D})))+'%)';"
        js.append(f"if(t>={t}&&t<{t+D}){{{parts}}}"); t+=D
    e=cfg['end']; sid=f's{n+1}'; S.append((t,t+3.6))
    body+=f'''<div class="scene endc" id="{sid}"><div class="q">{e['t']}</div><div class="cta">{e.get('cta','Conte nos comentários')}</div><div class="lg">O Prontuário<span>@OPRONTUARIO.MED</span></div></div>\n'''
    js.append(f"if(t>={t}){{const a={t};slideIn(q('#{sid} .q'),E(seg(t,a+.1,a+.8)),70);slideIn(q('#{sid} .cta'),E(seg(t,a+.7,a+1.2)),30);slideIn(q('#{sid} .lg'),E(seg(t,a+.9,a+1.4)),20);}}")
    t+=3.6
html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body>
{body}<script>
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));const E=x=>1-Math.pow(1-x,3);const IO=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const seg=(t,a,b)=>clamp((t-a)/(b-a));const q=s=>document.querySelector(s);const qa=s=>document.querySelectorAll(s);
function slideIn(el,p,dy=60){{if(!el)return;el.style.opacity=p;el.style.transform=`translateY(${{(1-p)*dy}}px)`;}}
function wipeUp(el,p){{if(!el)return;el.style.clipPath=`inset(0 0 ${{(1-p)*100}}% 0)`;el.style.transform=`translateY(${{(1-p)*40}}px)`;}}
const S={json.dumps(S)};
window.setT=function(t){{S.forEach((s,i)=>{{const e=document.getElementById('s'+(i+1));e.classList.toggle('on',t>=s[0]&&t<s[1]+(i==S.length-1?99:0));}});
{chr(10).join(js)}
}};
window.DUR={t};setT(0);
</script></body></html>'''
open(out,'w').write(html); print('dur',round(t,2))
