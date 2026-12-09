from common import *
css='''
nav{display:flex;justify-content:space-between;align-items:center;padding:26px 56px}
nav .links{display:flex;gap:34px;font-weight:500}
.hero{display:grid;grid-template-columns:1fr 1.15fr;gap:56px;padding:30px 56px 80px;align-items:stretch}
.hero h1{font-size:92px;color:var(--t);margin-top:40px}
.hero p{font-size:20px;max-width:480px;margin:28px 0 34px}
/* dry-stone wall mosaic */
.wall{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:92px;gap:8px;background:var(--p);padding:8px;border-radius:6px}
.wall>*{border-radius:3px}
.wall .a{grid-column:1/4;grid-row:1/4}.wall .b{grid-column:4/7;grid-row:1/3}.wall .c{grid-column:4/6;grid-row:3/6}
.wall .d{grid-column:6/7;grid-row:3/5}.wall .e{grid-column:1/3;grid-row:4/7}.wall .f{grid-column:3/4;grid-row:4/6}.wall .g{grid-column:3/6;grid-row:6/7}.wall .h{grid-column:6/7;grid-row:5/7}
.wall img{width:100%;height:100%;object-fit:cover;display:block}
.strip{display:flex;gap:18px;justify-content:center;padding:28px;border-top:1px solid var(--p);border-bottom:1px solid var(--p)}
.steps{padding:110px 56px}
.steps h2{font-size:58px;color:var(--v);max-width:760px}
.row{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-top:56px}
.step .ph{height:380px;border-radius:4px}
.step .n{font-family:Unbounded;font-weight:600;font-size:56px;color:var(--t);line-height:1;margin:22px 0 8px}
.step h3{font-size:22px;margin-bottom:8px}
.prod{background:var(--v);color:var(--c);display:grid;grid-template-columns:1fr 1fr;gap:70px;padding:110px 56px;align-items:center}
.arch{height:720px;border-radius:360px 360px 6px 6px;overflow:hidden}
.arch img{width:100%;height:100%;object-fit:cover;object-position:50% 60%}
.prod h2{font-size:64px}
.tbl{margin:34px 0;border-top:1px solid rgba(243,238,227,.3)}
.tbl div{display:flex;justify-content:space-between;padding:14px 0;border-bottom:1px solid rgba(243,238,227,.3)}
.quote{padding:130px 56px;text-align:center;background:var(--c) url("STONE")}
.quote blockquote{font-family:Unbounded;font-weight:600;font-size:54px;line-height:1.12;color:var(--t);max-width:1100px;margin:0 auto;letter-spacing:-.02em}
.duo{display:grid;grid-template-columns:1.4fr 1fr;gap:8px;padding:0 8px 8px;background:var(--p)}
.duo .ph{height:560px}
.pat{display:flex;align-items:flex-end;justify-content:space-between;background:var(--p);padding:0 56px}
footer{background:var(--t);color:var(--c);padding:70px 56px;display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr;gap:40px}
footer .lab{opacity:.75;margin-bottom:12px}
'''.replace('STONE',STONE)
h=head('Prova 2 · Muretto a secco',css)+f'''
<nav>{logo(46,T)}<div class="links"><a>L’olio</a><a>Dalla pianta</a><a>Patrizia</a><a>Ricette</a></div><a class="btn">Ordina</a></nav>
<section class="hero"><div><div class="lab" style="color:var(--v)">Puglia · raccolta 2026</div><h1>L’olio che<br>ha un nome.</h1>
<p>Un muretto di pietre messe una sull’altra a mano, senza cemento. Così si fa anche l’olio: poche cose, fatte bene.</p>
<a class="btn">Assaggia l’annata 2026</a> &nbsp; <a class="btn o" style="color:var(--v)">Dalla pianta alla tavola</a></div>
<div class="wall">
<div class="a"><img src="assets/bottiglia.jpg" alt="Bottiglia di Olio Patrizia"></div>
{ph('6 s in loop: olive versate nella cassetta','VIDEO','#55502f','b')}
{ph('Mani che spezzano il pane con l’olio','FOTO','#a0763c','c')}
{ph('Foglie in controluce','FOTO','#4d5a3a','d')}
{ph('Patrizia tra gli ulivi, di spalle','FOTO','#6b5a45','e')}
{ph('Olive verdi da vicino','FOTO','#5f6a2e','f')}
{ph('Muretto a secco, pietra calcarea','FOTO','#b3a68c','g')}
{ph('Terra rossa','FOTO','#8f4d30','h')}
</div></section>
<div class="strip">{olives_row(24,T,20)}</div>
<section class="steps"><div class="lab" style="color:var(--t)">Dalla pianta alla tavola</div><h2 style="margin-top:14px">Quattro passaggi, nessuna scorciatoia.</h2>
<div class="row">
<div class="step">{ph('Reti stese sotto l’albero, olive che cadono','FOTO','#5b5f37')}<div class="n">01</div><h3>La raccolta</h3><p>A [mese], quando le olive cambiano colore. Brucatura e reti, ramo per ramo.</p></div>
<div class="step">{ph('Macine e olio che esce verde e torbido','VIDEO','#4a4428')}<div class="n">02</div><h3>Il frantoio</h3><p>Entro [24 ore] dalla raccolta, a freddo. L’olio esce verde e torbido.</p></div>
<div class="step">{ph('Bicchierino d’assaggio controluce','FOTO','#8a6a2a')}<div class="n">03</div><h3>L’assaggio</h3><p>Erba tagliata, carciofo, un pizzico in gola. Se non convince, non va in bottiglia.</p></div>
<div class="step">{ph('Tavola apparecchiata all’aperto, pane e olio','FOTO','#9b5a38')}<div class="n">04</div><h3>La tavola</h3><p>Su una fetta di pane, prima di tutto. Poi su tutto il resto.</p></div>
</div></section>
<section class="prod"><div class="arch"><img src="assets/bottiglia-dettaglio.jpg" alt="Dettaglio dell’etichetta di Olio Patrizia"></div>
<div><div class="lab" style="color:var(--p)">L’olio</div><h2 style="margin:16px 0">Extravergine,<br>annata 2026.</h2><p style="max-width:470px">Vetro trasparente per vedere il colore, tappo di legno. Da tenere al buio, lontano dai fornelli, e da finire entro l’anno: l’olio nuovo è al suo meglio.</p>
<div class="tbl"><div><span class="lab">Formato</span><span>500 ml</span></div><div><span class="lab">Cultivar</span><span>[da definire]</span></div><div><span class="lab">Acidità</span><span>[≤ 0,3 %]</span></div><div><span class="lab">Origine</span><span>100% italiano</span></div></div>
<a class="btn">Ordina · € [prezzo]</a></div></section>
<section class="quote"><div class="lab" style="color:var(--v);margin-bottom:26px">Ogni annata</div><blockquote>Poche olive, ma buone. Ogni annata comincia così.</blockquote></section>
<section class="pat"><div style="padding:80px 0;max-width:560px"><h2 style="font-size:52px;color:var(--t)">Dietro la bottiglia c’è una persona.</h2><p>Patrizia segue gli alberi tutto l’anno. Per questo l’olio porta il suo nome, e non quello di un’azienda.</p><a class="btn o" style="color:var(--t)">La storia di Patrizia</a></div>{patrizia(480,T)}</section>
<section class="duo">{ph('Paese bianco sulla collina al tramonto','FOTO','#a58c6c')}{ph('Ulivo secolare, tronco scavato','FOTO','#5a4d3c')}</section>
<footer><div>{logo(52,C)}<p>L’olio che ha un nome.</p></div><div><div class="lab">Bottega</div>Bottiglia 500 ml<br>Latta 3 litri<br>Confezione regalo</div><div><div class="lab">Racconti</div>Dalla pianta<br>Patrizia<br>Ricette</div><div><div class="lab">Contatti</div>ciao@oliopatrizia.it<br>Instagram<br>Puglia</div></footer>
</body></html>'''
open('/home/user/Spark/sito/prove/prova-2-muretto-a-secco.html','w').write(h)
