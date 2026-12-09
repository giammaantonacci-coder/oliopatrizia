from common import *
css='''
body{background:var(--c);color:var(--k)}
nav{display:flex;justify-content:space-between;align-items:center;padding:24px 48px;position:absolute;left:0;right:0;top:0;z-index:5;color:var(--c)}
nav .links{display:flex;gap:34px;font-weight:500}
.hero{position:relative;height:900px;overflow:hidden}
.hero .ph{position:absolute;inset:0}
.hero .ph .play{left:auto;right:48px;top:auto;bottom:48px;transform:none}
.hero .veil{position:absolute;inset:0;background:linear-gradient(0deg,rgba(28,28,23,.9),rgba(28,28,23,.1) 55%)}
.hero .copy{position:absolute;left:48px;right:48px;bottom:96px;z-index:3;color:var(--c)}
.hero h1{font-size:170px;line-height:.9;letter-spacing:-.04em;color:var(--c)}
.hero h1 em{font-style:normal;color:var(--o)}
.hero .sub{display:flex;justify-content:space-between;align-items:flex-end;margin-top:30px;max-width:1000px}
.marq{border-bottom:1px solid var(--p);padding:20px 0;white-space:nowrap;overflow:hidden;font:500 13px Jost;letter-spacing:.3em;text-transform:uppercase;color:var(--k)}
.marq span{margin:0 26px}
.split{display:grid;grid-template-columns:1fr 1fr;min-height:820px}
.split .txt{background:var(--t);color:var(--c);padding:100px 70px;display:flex;flex-direction:column;justify-content:space-between}
.split h2{font-size:74px;color:var(--c)}
.split .ph{min-height:820px}
.year{position:relative;padding:120px 48px;overflow:hidden;background:var(--c)}
.year .big{font-family:Unbounded;font-weight:600;font-size:440px;line-height:.8;letter-spacing:-.05em;color:var(--p);opacity:.6;position:absolute;right:-20px;top:40px}
.year .inner{position:relative;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;margin-top:60px}
.year .ph{height:460px}
.year h2{position:relative;font-size:60px;max-width:820px;color:var(--v)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--p);border-top:1px solid var(--p);border-bottom:1px solid var(--p)}
.card{background:var(--c);padding:44px 40px 50px}
.card .img{height:420px;margin-bottom:28px;overflow:hidden}
.card img{width:100%;height:100%;object-fit:cover}
.card h3{font-size:26px;margin-bottom:6px}
.card .row{display:flex;justify-content:space-between;align-items:center;margin-top:22px}
.card .pr{font-family:Unbounded;font-weight:600;font-size:30px}
.pat{background:var(--t);color:var(--c);display:grid;grid-template-columns:1fr 1fr;align-items:end;overflow:hidden}
.pat .t{padding:110px 70px}
.pat h2{font-size:64px}
footer{padding:80px 48px 40px;display:flex;flex-direction:column;gap:60px}
footer .huge{max-width:1340px;font-family:Unbounded;font-weight:600;font-size:118px;letter-spacing:-.04em;line-height:.95;color:var(--t)}
footer .bot{display:flex;justify-content:space-between;align-items:center;color:var(--k);border-top:1px solid var(--p);padding-top:26px}
'''
words=['Terra rossa','Ulivi storti','Sole a picco','Pietra a secco','Olio nuovo','Annata 2026','Puglia']
h=head('Prova 3 · Terra rossa',css)+f'''
<nav>{logo(46,C)}<div class="links"><a>L’olio</a><a>La terra</a><a>Patrizia</a><a>Bottega</a></div><a class="btn">Ordina</a></nav>
<section class="hero">{ph('A tutto schermo, 12 s in loop, al rallentatore: vento tra gli ulivi, terra rossa, polvere nella luce del tramonto','VIDEO','#5a3a28')}<div class="veil"></div>
<div class="copy"><div class="lab" style="color:var(--p);margin-bottom:24px">Olio extravergine · Puglia · raccolta 2026</div><h1>L’olio che<br>ha un <em>nome.</em></h1>
<div class="sub"><p style="font-size:20px;max-width:520px;margin:0">Ulivi storti, terra rossa, sole che non perdona. Ne esce un olio verde e piccante, con un nome sopra.</p><a class="btn">Ordina l’annata 2026 →</a></div></div></section>
<div class="marq">{''.join(f'<span>{w}</span><span style="color:var(--t)">●</span>' for w in words*3)}</div>
<section class="split"><div class="txt"><div><div class="lab" style="color:var(--p)">01 · La terra</div><h2 style="margin-top:24px">Qui la terra è rossa e dura.</h2></div>
<div style="max-width:470px"><p style="font-size:19px">Pietra sotto, sole sopra, vento di traverso. Gli ulivi crescono come possono: storti, piantati, testardi. L’olio prende da loro. Amaro quanto basta, piccante in gola.</p><a class="btn o">Guarda dove nasce →</a></div></div>
{ph('Ulivo secolare a tutta altezza, ombra netta sulla terra rossa, ore 13','FOTO','#6a4532')}</section>
<section class="year"><div class="big">2026</div><div class="lab" style="color:var(--t)">02 · L’annata</div><h2 style="margin-top:20px">Si raccoglie una volta l’anno. Il resto lo decide l’albero.</h2>
<div class="inner">{ph('Reti stese sotto gli alberi all’alba','FOTO','#4f5a3a')}{ph('L’olio nuovo che esce dal separatore, verde e torbido','VIDEO','#55551f')}{ph('Bottiglie appena etichettate in fila sul tavolo di pietra','FOTO','#8b7140')}</div></section>
<section class="cards">
<div class="card"><div class="img"><img src="assets/bottiglia.jpg" alt="Bottiglia di Olio Patrizia"></div><div class="lab" style="color:var(--t)">Bottiglia</div><h3>Extravergine 500 ml</h3><p style="color:#6B655B;margin:0">Per la tavola. Vetro chiaro: vedi cosa compri.</p><div class="row"><span class="pr">€ [—]</span><a class="btn">Aggiungi</a></div></div>
<div class="card"><div class="img">{ph('La latta terracotta su un gradino di pietra','FOTO','#8f4d30',style='height:100%')}</div><div class="lab" style="color:var(--t)">Latta</div><h3>Extravergine 3 litri</h3><p style="color:#6B655B;margin:0">Per chi lo finisce in fretta.</p><div class="row"><span class="pr">€ [—]</span><a class="btn">Aggiungi</a></div></div>
<div class="card"><div class="img">{ph('Scatola regalo aperta, bottiglia e carta velina con il pattern','FOTO','#3d4a30',style='height:100%')}</div><div class="lab" style="color:var(--t)">Regalo</div><h3>Scatola con bottiglia</h3><p style="color:#6B655B;margin:0">Per chi se lo merita.</p><div class="row"><span class="pr">€ [—]</span><a class="btn">Aggiungi</a></div></div>
</section>
<section class="pat"><div class="t"><div class="lab" style="color:var(--p)">03 · Patrizia</div><h2 style="margin:22px 0">Un olio, una persona.</h2><p style="max-width:460px;font-size:18px">Patrizia pota, raccoglie, porta le olive al frantoio e assaggia prima di imbottigliare. Se un’annata non la convince, non esce.</p></div>
<div style="display:flex;justify-content:flex-end">{patrizia(620,C)}</div></section>
<footer><div class="huge">Pane e olio.<br>Il resto viene dopo.</div><div class="bot"><div>{logo(44,T)}</div><div class="lab">Instagram · Spedizioni · Contatti</div><div class="lab">ciao@oliopatrizia.it</div></div></footer>
</body></html>'''
open('/home/user/Spark/sito/prove/prova-3-terra-rossa.html','w').write(h)
