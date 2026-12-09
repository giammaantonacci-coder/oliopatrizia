import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from brand import *
from board1 import lab, panel
tratti=[('Diretta','Frasi corte, parole semplici. Dice le cose come stanno.','Fredda o sbrigativa.','“Quest’anno poche olive, ma buone.”'),
        ('Calorosa','Dà del tu, accoglie, racconta come a un’amica in cucina.','Melensa, piena di diminutivi.','“Assaggialo su una fetta di pane, prima di tutto.”'),
        ('Concreta','Date, luoghi, numeri, gesti: la raccolta, il frantoio, l’annata.','Vaga: “eccellenza”, “qualità superiore”.','“Raccolte il [12 novembre], frante la sera stessa.”'),
        ('Sensoriale','Profumi, colori, sapori: erba tagliata, carciofo, il piccante in gola.','Tecnica fino a diventare un manuale.','“Senti il pizzico in gola? È l’olio nuovo.”')]
tr=''.join(f'''<div style="background:{C};border-radius:18px;padding:24px;display:flex;flex-direction:column;gap:12px">
<div style="font-family:Unbounded;font-weight:600;font-size:24px;color:{T}">{a}</div><div class="t">{b}</div>
<div style="font-size:13px;color:#6B655B;border-top:1px solid {P};padding-top:10px"><b style="color:{K}">Non è</b> · {c}</div>
<div style="margin-top:auto;background:{P};border-radius:12px;padding:14px;font-family:Unbounded;font-weight:500;font-size:15px;line-height:1.35;color:{V}">{e}</div></div>''' for a,b,c,e in tratti)
claims=[('L’olio che ha un nome','Gioca sul nome del brand: dietro la bottiglia c’è una persona vera, non un’industria.'),
        ('Chiudi gli occhi. Senti l’olio.','Lega la frase all’illustrazione di Patrizia a occhi chiusi: invito all’assaggio.'),
        ('Un olio, una persona','Il più asciutto: dice il valore della piccola produzione in tre parole.'),
        ('Verde, piccante, di Patrizia','Descrive l’olio nuovo e firma. Da usare per l’annata, in autunno.')]
cl=''.join(f'<div style="padding:14px 0;border-top:1px solid {P}"><div style="font-family:Unbounded;font-weight:500;font-size:19px;color:{V}">{a}</div><div class="t" style="margin-top:4px">{b}</div></div>' for a,b in claims[1:])
si=['olive','raccolta','frantoio','annata','profumo','piccante','amaro','verde','oggi','qui','mano','terra','tavola','pane','assaggia','senti']
no=['eccellenza','nettare','oro verde','tradizione secolare','prodotto','top','premium','artigianale (senza dire perché)','genuino','sapori di una volta','made in Italy','food lover']
chip=lambda w,bg,fg:f'<span style="display:inline-block;background:{bg};color:{fg};border-radius:22px;padding:6px 14px;margin:0 6px 8px 0;font-size:14px">{w}</span>'
ex=[('Sito · prima schermata','Scopri l’eccellenza del nostro olio extravergine, frutto di una tradizione secolare.','L’olio che ha un nome. Olive di Puglia, raccolte a [mese] e frante entro [24 ore].'),
    ('Retro dell’etichetta','Prodotto di alta qualità ottenuto da olive selezionate.','Ciao, sono Patrizia. Queste olive le abbiamo raccolte a [mese 2026] in Puglia, a [paese]. Senti l’erba e il carciofo? È l’olio nuovo.'),
    ('Post Instagram','Il nostro oro verde è finalmente disponibile! 🫒✨ #evo #madeinitaly','Stamattina il frantoio, stasera pane e olio. L’annata 2026 è pronta: verde, piccante, viva.'),
    ('Email di spedizione','Il suo ordine è stato spedito. Grazie per averci scelto.','La tua bottiglia è partita. Arriva in [2–3] giorni: tienila al buio e lontano dai fornelli.'),
    ('Pagina non trovata','Errore 404. La pagina richiesta non esiste.','Questa pagina è finita come l’olio dell’anno scorso. Torna alla bottega.')]
exr=''.join(f'''<div style="display:grid;grid-template-columns:200px 1fr 1fr;gap:22px;padding:18px 0;border-top:1px solid {P};align-items:start">
<div style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#6B655B;padding-top:4px">{a}</div>
<div class="t" style="color:#8A8274;text-decoration:line-through;text-decoration-color:#C9BFAE">{b}</div>
<div style="font-size:16px;line-height:1.5">{c}</div></div>''' for a,b,c in ex)
h=f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><style>@font-face{{font-family:Unbounded;font-weight:500;src:url(unb500.ttf)}}@font-face{{font-family:Unbounded;font-weight:600;src:url(unb600.ttf)}}@font-face{{font-family:Jost;font-weight:400;src:url(jost400.ttf)}}@font-face{{font-family:Jost;font-weight:500;src:url(jost500.ttf)}}
body{{margin:0;background:{P};font-family:Jost;color:{K};width:1600px;padding:56px;box-sizing:border-box}} .g{{display:grid;gap:20px;margin-bottom:20px}} .t{{font-size:14px;line-height:1.5}} b{{font-weight:500}}</style></head><body>
<div style="display:flex;justify-content:space-between;align-items:end;margin-bottom:36px"><div><div style="font-family:Unbounded;font-weight:600;font-size:44px;color:{T}">Tono di voce e claim</div><div style="font-size:18px;margin-top:8px">Passo 5 · come parla Olio Patrizia</div></div>
<div style="font-size:13px;letter-spacing:.22em;color:#6B655B">OLIO PATRIZIA · BRAND IDENTITY</div></div>
<div class="g" style="grid-template-columns:1fr 2fr">
{panel(lab("Chi parla",C)+f'<div style="font-family:Unbounded;font-weight:600;font-size:30px;line-height:1.2;color:{C}">Parla Patrizia, e ti dà del tu.</div><div class="t" style="color:{C}">Una persona, non un’azienda. Racconta in prima persona quello che fa e perché, senza alzare la voce. Come se ti versasse l’olio sul pane, in cucina.</div><div style="margin-top:auto;display:flex;justify-content:flex-end;margin-right:-36px;margin-bottom:-36px">'+__import__('board3').patrizia(190,C)+'</div>',T)}
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px">{tr}</div>
</div>
<div class="g" style="grid-template-columns:1.25fr 1fr">
{panel(lab("Il claim consigliato")+f'<div style="font-family:Unbounded;font-weight:600;font-size:64px;line-height:1.05;letter-spacing:-.02em;color:{T};margin:10px 0">L’olio che<br>ha un nome.</div><div class="t" style="max-width:560px">{claims[0][1]} Funziona sotto il logo, sulla scatola, nella prima schermata del sito. È breve, si ricorda e nessun concorrente può dirlo allo stesso modo.</div><div style="display:flex;gap:18px;align-items:center;margin-top:8px;background:{P};border-radius:14px;padding:22px">{logo_svg(64,T)}<div style="font-family:Jost;font-weight:500;font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:{V};border-left:2px solid {T};padding-left:18px">L’olio che ha un nome</div></div>',C)}
{panel(lab("Le alternative")+f'<div>{cl}</div>',C)}
</div>
<div class="g" style="grid-template-columns:1fr 1fr">
{panel(lab("Parole di Patrizia")+'<div>'+''.join(chip(w,V,C) for w in si)+'</div>',C)}
{panel(lab("Parole da non usare")+'<div>'+''.join(chip(w,P,'#6B655B') for w in no)+'</div><div class="t">Sono le parole che usano tutti: non dicono niente e fanno sembrare l’olio uguale agli altri.</div>',C)}
</div>
{panel(lab("Prima e dopo · la stessa cosa, detta da Patrizia")+f'<div style="display:grid;grid-template-columns:200px 1fr 1fr;gap:22px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#6B655B"><div></div><div>Come lo dicono tutti</div><div style="color:{T}">Come lo dice Patrizia</div></div><div>{exr}</div><div class="t" style="color:#6B655B">Tra parentesi quadre i dati da completare quando mi darai le informazioni sull’azienda.</div>',C)}
</body></html>'''
open(D+'board5.html','w').write(h)
