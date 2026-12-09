from common import *
css='''
body{background:var(--p)}
.wrap{max-width:1440px;margin:0 auto}
nav{display:flex;justify-content:space-between;align-items:center;padding:22px 40px;position:absolute;top:0;left:0;right:0;z-index:5;color:var(--c)}
nav .links{display:flex;gap:34px;font-weight:500}
.hero{position:relative;height:880px;overflow:hidden}
.hero .ph{position:absolute;inset:0}
.hero .shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(28,28,23,.55),rgba(28,28,23,0) 60%)}
.hero .vl{position:absolute;left:40px;top:110px;z-index:3}
.hero .copy{position:absolute;left:220px;bottom:90px;z-index:3;color:var(--c);max-width:1000px}
.hero .ph .play{left:auto;top:auto;right:70px;bottom:70px;transform:none}
.hero h1{font-size:104px}
.hero p{font-size:20px;max-width:520px;margin:22px 0 30px}
.stamp{position:absolute;right:60px;top:130px;z-index:3;border:3px solid var(--c);color:var(--c);padding:14px 22px;transform:rotate(-6deg);font-family:Unbounded;font-weight:600;text-align:center;line-height:1}
.stamp small{display:block;font:500 11px Jost;letter-spacing:.24em;margin-bottom:6px}
.stamp span{font-size:44px}
.tick{background:var(--t);color:var(--c);white-space:nowrap;overflow:hidden;padding:20px 0;font-family:Unbounded;font-weight:600;font-size:40px;border-top:3px solid var(--k);border-bottom:3px solid var(--k)}
.tick span{display:inline-flex;align-items:center;gap:28px;margin-right:28px}
.grid{display:grid;grid-template-columns:repeat(12,1fr);border-left:1px solid var(--k);}
.cell{border-right:1px solid var(--k);border-bottom:1px solid var(--k);padding:40px;position:relative}
.stone{background:var(--p) url("STONE");}
.num{font-family:Unbounded;font-weight:600;font-size:15px;color:var(--t)}
.big{font-size:72px;color:var(--k)}
.prod img{position:absolute;inset:0;height:100%}
.spec{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--k);margin-top:30px}
.spec div{padding:14px 0;border-bottom:1px solid var(--k);font-size:15px}
.spec div:nth-child(odd){font:500 12px/2 Jost;letter-spacing:.2em;text-transform:uppercase}
.terra{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:0}
.terra .ph{height:620px;border-right:1px solid var(--k)}
.pat{background:var(--c);display:grid;grid-template-columns:1fr 1fr;align-items:end;border-bottom:1px solid var(--k)}
.pat .txt{padding:90px 60px}
.pat h2{font-size:64px;color:var(--t)}
.buy{background:var(--v);color:var(--c);display:grid;grid-template-columns:1.1fr 1fr 1fr;border-bottom:3px solid var(--k)}
.buy>div{padding:60px 40px;border-right:1px solid rgba(243,238,227,.25)}
.buy h3{font-size:30px;margin:10px 0}
.price{font-family:Unbounded;font-weight:600;font-size:46px;color:var(--c)}
footer{background:var(--k);color:var(--p);padding:50px 40px;display:flex;justify-content:space-between;align-items:end}
'''.replace('STONE',STONE)
h=head('Prova 1 · Pietra viva',css)+f'''
<nav><span style="width:46px"></span><div class="links"><a>L’olio</a><a>La terra</a><a>Patrizia</a><a>Ricette</a></div><a class="btn">Ordina</a></nav>
<section class="hero">{ph('8 secondi in loop: mani che scuotono un ramo carico, olive che cadono sulle reti. Luce dura di mezzogiorno','VIDEO','#4f4a35')}
<div class="shade"></div><div class="vl">{vlogo(560,C)}</div>
<div class="stamp"><small>RACCOLTA</small><span>2026</span></div>
<div class="copy"><h1>L’olio che<br>ha un nome.</h1><p>Olive di Puglia, terra rossa e pietra. Raccolte a [mese], frante entro [24 ore].</p><a class="btn">Assaggia l’annata 2026 →</a></div></section>
<div class="tick">{''.join(f'<span>{w} {olive(34,C)}</span>' for w in ['Puglia','terra rossa','pietra a secco','frantoio','annata 2026','olio nuovo']*2)}</div>
<section class="grid">
<div class="cell stone" style="grid-column:span 5;padding:70px 50px"><div class="num">01 · L’olio</div><h2 class="big" style="margin:24px 0">Verde, piccante, senza giri di parole.</h2>
<p>Extravergine di olive pugliesi, spremuto a freddo. Profuma di erba tagliata e carciofo, lascia un pizzico in gola: è l’olio nuovo.</p>
<div class="spec"><div>Formato</div><div>500 ml · vetro</div><div>Raccolta</div><div>[mese] 2026</div><div>Cultivar</div><div>[da definire]</div><div>Origine</div><div>100% italiano</div></div>
<p style="margin-top:34px"><a class="btn">Ordina · € [prezzo]</a></p></div>
<div class="cell prod" style="grid-column:span 7;padding:0;min-height:860px"><img class="photo" src="assets/bottiglia.jpg" alt="Bottiglia di Olio Patrizia su un muretto, uliveti e paese bianco sullo sfondo"></div>
</section>
<section class="terra">{ph('Tronco d’ulivo secolare, contorto, in controluce','FOTO','#5b5140')}{ph('Terra rossa smossa sotto gli alberi, dall’alto','FOTO','#8a4a2e')}{ph('Muretto a secco, pietra calcarea al sole','FOTO','#a59a84')}</section>
<section class="pat"><div class="txt"><div class="num">02 · Patrizia</div><h2 style="margin:24px 0">Dietro la bottiglia c’è una persona.</h2><p style="max-width:460px">Patrizia segue gli alberi tutto l’anno e porta le olive al frantoio il giorno stesso della raccolta. Per questo l’olio ha il suo nome.</p><a class="btn o" style="color:var(--t)">La storia →</a></div>
<div style="display:flex;justify-content:flex-end">{patrizia(560,T)}</div></section>
<section class="buy"><div><div class="lab" style="color:var(--p)">03 · Bottega</div><h3 style="font-size:46px">Prendi l’annata, finché c’è.</h3><p>Poche bottiglie, una raccolta all’anno. Spedizione in [2–3] giorni.</p></div>
<div><div class="lab" style="color:var(--p)">Bottiglia</div><h3>500 ml</h3><div class="price">€ [—]</div><p><a class="btn">Aggiungi</a></p></div>
<div><div class="lab" style="color:var(--p)">Latta</div><h3>3 litri</h3><div class="price">€ [—]</div><p><a class="btn">Aggiungi</a></p></div></section>
<footer><div>{logo(54,P)}<p style="margin:16px 0 0">L’olio che ha un nome · Puglia</p></div><div style="display:flex;gap:10px">{olives_row(8,T,26)}</div><div class="lab">Instagram · Contatti · Spedizioni</div></footer>
</body></html>'''
open('/home/user/Spark/sito/prove/prova-1-pietra-viva.html','w').write(h)
