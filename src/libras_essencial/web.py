"""Página web do ARA 158 — escuro azul, vidro, neon azul-céu."""
from .core import ALFABETO, RESSALVA, SINAIS

_CSS = """
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#e0f2fe;
background:radial-gradient(900px 500px at 85% -10%,#0c4a6e 0,transparent 60%),
radial-gradient(700px 500px at -10% 30%,#082f49 0,transparent 55%),#04101f;min-height:100vh}
.wrap{max-width:1180px;margin:auto;padding:28px 22px 60px}
nav{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:22px}
nav span{padding:8px 16px;border-radius:999px;background:rgba(56,189,248,.12);
border:1px solid rgba(125,211,252,.35);font-size:14px}
nav b{color:#7dd3fc}
.hero{display:grid;grid-template-columns:1.2fr .8fr;gap:22px;align-items:stretch}
@media(max-width:820px){.hero{grid-template-columns:1fr}}
.card{background:rgba(8,47,73,.45);border:1px solid rgba(125,211,252,.28);border-radius:28px;
padding:28px;backdrop-filter:blur(14px);box-shadow:0 24px 60px rgba(0,0,0,.45)}
h1{font-size:52px;margin:6px 0;line-height:1.02}h1 em{color:#38bdf8;font-style:normal}
.sub{color:#bae6fd;font-size:17px;line-height:1.55}
.nums{display:flex;gap:26px;margin-top:22px}.nums b{font-size:44px;color:#7dd3fc;display:block}
.nums small{color:#93c5fd}
.maos{display:flex;align-items:center;justify-content:center;min-height:300px}
h2{font-size:28px;margin:38px 0 6px}.hint{color:#93c5fd;margin:0 0 16px}
.grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px}
.letra{cursor:pointer;text-align:left;color:inherit;font:inherit}
.letra .g{font-size:46px;font-weight:800;color:#38bdf8}
.letra p{color:#bae6fd;font-size:13.5px;line-height:1.45}
.letra.ativa{outline:2px solid #38bdf8}
.sinais{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}
.sinal h3{margin:0 0 4px;font-size:20px}.tag{color:#04101f;background:#38bdf8;border-radius:999px;
padding:2px 10px;font-size:12px;font-weight:700}
.sinal p{color:#bae6fd;line-height:1.5;font-size:14.5px}.sinal .ctx{color:#7dd3fc;font-size:13px}
input,button{font:inherit;border-radius:14px;padding:12px 16px}
input{background:rgba(4,16,31,.7);border:1px solid rgba(125,211,252,.4);color:#e0f2fe;min-width:260px}
button{background:#0284c7;border:0;color:white;font-weight:700;cursor:pointer}
#saida{margin-top:16px;color:#bae6fd;line-height:1.6;white-space:pre-wrap}
.ressalva{margin-top:34px;border-left:4px solid #f59e0b;background:rgba(245,158,11,.1);
padding:16px 20px;border-radius:0 18px 18px 0;color:#fde68a;line-height:1.55}
"""

_MAOS = """
<svg viewBox="0 0 360 300" width="100%" role="img" aria-label="Mãos estilizadas sinalizando">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#38bdf8"/><stop offset="1" stop-color="#2563eb"/></linearGradient></defs>
<circle cx="180" cy="150" r="128" fill="none" stroke="#38bdf8" stroke-opacity=".35" stroke-width="2" stroke-dasharray="6 10"/>
<circle cx="180" cy="150" r="96" fill="rgba(56,189,248,.08)"/>
<g fill="url(#g)">
<rect x="96" y="70" width="17" height="86" rx="8"/><rect x="121" y="52" width="17" height="104" rx="8"/>
<rect x="146" y="62" width="17" height="94" rx="8"/><rect x="171" y="82" width="16" height="74" rx="8"/>
<path d="M92 150 q-26 6 -24 30 q2 26 30 30 l74 0 q26 0 26-30 l0-34 q0-14 -14-14 l-92 0 z"/>
<path d="M196 168 q34-14 44 4 q8 16 -16 28 l-28 10 z"/>
</g>
<g fill="#7dd3fc" opacity=".85">
<rect x="238" y="118" width="13" height="62" rx="6" transform="rotate(24 244 149)"/>
<rect x="260" y="108" width="13" height="72" rx="6" transform="rotate(24 266 144)"/>
<path d="M226 196 q30-8 48 8 q14 14 -2 28 q-40 22 -66-6 q-12-16 20-30z"/>
</g>
<circle cx="70" cy="70" r="5" fill="#7dd3fc"/><circle cx="300" cy="66" r="4" fill="#38bdf8"/>
<circle cx="318" cy="220" r="5" fill="#2563eb"/><circle cx="52" cy="232" r="4" fill="#7dd3fc"/>
</svg>"""


def pagina() -> str:
    letras = "".join(
        f'<button class="card letra" onclick="this.classList.toggle(\'ativa\')">'
        f'<span class="g">{letra}</span><p>{desc}</p><p><i>{pista}</i></p></button>'
        for letra, (desc, pista) in ALFABETO.items()
    )
    sinais = "".join(
        f'<article class="card sinal"><span class="tag">{cat}</span><h3>{nome}</h3>'
        f"<p>{desc}</p><p class=\"ctx\">{ctx}</p></article>"
        for nome, cat, desc, ctx in SINAIS
    )
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 158 · Libras Essencial</title><style>{_CSS}</style></head><body>
<div class="wrap">
<nav><span><b>ARA 158</b> · Libras Essencial</span><span>Alfabeto manual</span>
<span>Sinais do dia a dia</span><span>127.0.0.1:1580 · local e privado</span></nav>
<section class="hero">
<div class="card"><h1>Conversar com as <em>mãos</em>,<br>começar pelo essencial.</h1>
<p class="sub">Alfabeto manual completo e {len(SINAIS)} sinais do dia a dia descritos com
cuidado, para dar os primeiros passos em Libras — sempre aprendendo com a comunidade surda.</p>
<div class="nums"><div><b>26</b><small>letras do alfabeto manual</small></div>
<div><b>{len(SINAIS)}</b><small>sinais do dia a dia</small></div>
<div><b>0</b><small>dados saindo da sua máquina</small></div></div></div>
<div class="card maos">{_MAOS}</div></section>

<h2>Buscar e soletrar</h2><p class="hint">Busque um sinal ou soletre um nome no alfabeto manual.</p>
<div class="card">
<input id="termo" placeholder="Ex.: obrigado, ajuda, casa">
<button onclick="buscar()">Buscar sinal</button>
<input id="palavra" placeholder="Seu nome">
<button onclick="soletrar()">Soletrar</button>
<div id="saida"></div></div>

<h2>Alfabeto manual</h2><p class="hint">Toque num cartão para marcá-lo como estudado.</p>
<div class="grade">{letras}</div>

<h2>Sinais do dia a dia</h2><p class="hint">Descrições simplificadas de estudo — veja a ressalva abaixo.</p>
<div class="sinais">{sinais}</div>

<p class="ressalva"><b>Ressalva importante:</b> {RESSALVA}</p>
</div><script>
async function post(rota,corpo){{const r=await fetch(rota,{{method:'POST',
headers:{{'Content-Type':'application/json'}},body:JSON.stringify(corpo)}});return r.json()}}
async function buscar(){{const d=await post('/api/buscar',{{termo:document.getElementById('termo').value}});
document.getElementById('saida').textContent=d.resultados.length?
d.resultados.map(a=>'• '+a.nome+' ('+a.categoria+'): '+a.descricao).join('\\n'):
'Nada encontrado — tente outra palavra.'}}
async function soletrar(){{const d=await post('/api/soletrar',{{palavra:document.getElementById('palavra').value}});
document.getElementById('saida').textContent=d.letras.map(l=>l.letra+' — '+l.descricao).join('\\n')}}
</script></body></html>"""
