# Uso: python3 kit/reel/gen-reel.py config.json saida.html  (cenas: count, bars, end; ver kit/reel/exemplos)
import json,sys,html
cfg=json.load(open(sys.argv[1])); out=sys.argv[2]
CSS=open('/home/claude/prontu-rio.med/kit/reel/reel-tabela-sus.html').read()
head=CSS[:CSS.index('</style>')]+'''
  .big.sm{font-size:230px;letter-spacing:-6px}
  .bar .lab span{font:500 40px 'Inter Tight',sans-serif}
  .bar .lab b{font:400 96px 'Instrument Serif',serif}
  .ink .bar .fil{background:var(--paper)}
  .ink .bar .fil.g{background:var(--verde)}
</style></head><body>
'''
D=3.8; scenes=cfg['scenes']; body=''; js=[]
t=0; S=[]
for i,s in enumerate(scenes):
    sid=f's{i+1}'; th=s.get('theme','ink' if i%2==0 else 'paper')
    dur=s.get('dur',D); S.append((t,t+dur))
    kc='var(--verde)' if th=='ink' else 'var(--verde2)'
    if s['type']=='end':
        body+=f'''<div class="scene ink" id="{sid}"><div class="mid" style="gap:50px;align-items:center;text-align:center">
<div class="logo">O Prontuário</div><div class="t" style="font:400 92px/1.05 'Instrument Serif',serif;letter-spacing:-2px">{s['t']}</div>
<div class="cta" style="font:700 30px 'JetBrains Mono',monospace;letter-spacing:5px;text-transform:uppercase;color:var(--verde);border:3px solid var(--verde);padding:26px 40px">{s.get('cta','Matéria completa no link da bio')}</div></div>
<div class="foot" style="text-align:center">@oprontuario.med</div></div>\n'''
        js.append(f"if(t>={t}){{const a={t};slideIn(q('#{sid} .logo'),E(seg(t,a,a+.5)),30);slideIn(q('#{sid} .t'),E(seg(t,a+.3,a+.9)));slideIn(q('#{sid} .cta'),E(seg(t,a+.8,a+1.3)),30);slideIn(q('#{sid} .foot'),E(seg(t,a+1.1,a+1.6)),20);}}")
    elif s['type']=='count':
        cls='big g' if s.get('green') else 'big'
        if s.get('small'): cls+=' sm'
        body+=f'''<div class="scene {th}" id="{sid}"><div class="brand">O Prontuário</div><div class="mid">
<div class="kicker" style="color:{kc}">{s['kicker']}</div><div class="{cls}" id="{sid}n">{s.get('prefix','')}0{s.get('suffix','')}</div>
<div class="sub">{s['sub']}</div></div><div class="foot">{s['foot']}</div></div>\n'''
        fr,to,dec=s.get('from',0),s['to'],s.get('dec',0)
        js.append(f"if(t>={t}&&t<{t+dur}){{const a={t};slideIn(q('#{sid} .kicker'),E(seg(t,a,a+.4)));slideIn(q('#{sid}n'),E(seg(t,a+.1,a+.5)),40);const p=E(seg(t,a+.2,a+1.8));q('#{sid}n').textContent={json.dumps(s.get('prefix',''))}+num({fr}+({to}-{fr})*p,{dec})+{json.dumps(s.get('suffix',''))};slideIn(q('#{sid} .sub'),E(seg(t,a+1.2,a+1.8)));slideIn(q('#{sid} .foot'),E(seg(t,a+1.6,a+2.1)),20);}}")
    elif s['type']=='bars':
        mx=s.get('max',max(b[1] for b in s['bars']))
        bh=''
        for j,(lab,val,disp) in enumerate(s['bars']):
            g=' g' if j==s.get('hi',0) else ''
            col='style="color:var(--verde)"' if (g and th=='ink') else ('style="color:var(--verde2)"' if g else '')
            bh+=f'<div class="bar"><div class="lab"><span>{lab}</span><b id="{sid}b{j}v" {col}>{disp}</b></div><div class="trk"><div class="fil{g}" id="{sid}b{j}"></div></div></div>'
        body+=f'''<div class="scene {th}" id="{sid}"><div class="brand">O Prontuário</div><div class="mid">
<div class="kicker" style="color:{kc}">{s['kicker']}</div><div class="bars">{bh}</div>
<div class="sub" style="margin-top:30px">{s['sub']}</div></div><div class="foot">{s['foot']}</div></div>\n'''
        parts=[f"slideIn(q('#{sid} .kicker'),E(seg(t,a,a+.4)));"]
        for j,(lab,val,disp) in enumerate(s['bars']):
            st=.2+.5*j
            parts.append(f"slideIn(qa('#{sid} .bar')[{j}],E(seg(t,a+{st},a+{st+.4})),30);q('#{sid}b{j}').style.transform='scaleX('+({val}/{mx})*IO(seg(t,a+{st+.2},a+{st+1.3}))+')';")
        parts.append(f"slideIn(q('#{sid} .sub'),E(seg(t,a+1.6,a+2.2)));slideIn(q('#{sid} .foot'),E(seg(t,a+2.0,a+2.5)),20);")
        js.append(f"if(t>={t}&&t<{t+dur}){{const a={t};"+''.join(parts)+"}")
    t+=dur
tail='''<script>
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));const E=x=>1-Math.pow(1-x,3);const IO=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const seg=(t,a,b)=>clamp((t-a)/(b-a));const q=s=>document.querySelector(s);const qa=s=>document.querySelectorAll(s);
const num=(n,d)=>n.toLocaleString('pt-BR',{minimumFractionDigits:d,maximumFractionDigits:d});
function slideIn(el,p,dy=60){if(!el)return;el.style.opacity=p;el.style.transform=`translateY(${(1-p)*dy}px)`;}
const S=%s;
window.setT=function(t){S.forEach((s,i)=>{const e=document.getElementById('s'+(i+1));e.classList.toggle('on',t>=s[0]&&t<s[1]+(i==S.length-1?99:0));});
%s
};
window.DUR=%s;setT(0);
</script></body></html>''' % (json.dumps(S),'\n'.join(js),t)
open(out,'w').write(head+body+tail)
print('dur',t)
