# Rapporto fase 3 — a pesca e Fishy a schermo intero

Branch: `claude/versione-semplice-fase1b` (nessun merge). Commit di questa fase:

| Commit | Contenuto |
|---|---|
| `8bef14d` | 10 ritocchi di FASE-2b (ore a testo grande, posti stretti, parole intere a 360/320, luna, ago del vento, posti senza meteo, Fishy senza dato, lago e fiume, pulsante grande, titolo 34 px) + test |
| `0632a7a` | A pesca B1–B13 (+L3, L4, L10, L11): dove peschi, giornata in corso, pesce in 3 passi, altri particolari, amo/piombo/filo, ora che non torna, pesce che manca, com'è andata, giornata chiusa; bozza sul telefono; 8 pesci disegnati |
| `405907d` | Fishy a schermo intero C1–C11 (+L5, L12) |
| ultimo | Correzione «Indietro» nei passi del pesce (`sameView` sulla route) + prove con tocchi veri + questo rapporto |

## Prove
- Build ok. Vitest: 305 passati (+1 todo), erano 278.
- `controllo.py` su tutte le pagine: `light`, `dark`, `light+large`, `light+xlarge` a 390; `light`, `light+large`, `light+xlarge` a 360 e 320. Su Casa, meteo, pesca (B) e Fishy (C): COPERTI, TAGLIATI, SPEZZATI, parola doppia **vuoti**. Restano segnalazioni solo su pagine di fasi successive (non toccate): classifica, annuncio, dati, profilo, gestione, «dove» a 360/320 con testo molto grande (es. «Parla con Fishy a destra 379»).
- Percorsi: `/tmp/all-<modo>/`, `/tmp/w360-*`, `/tmp/w320-*`, `/tmp/c1` (coppia-*.png). Pagine B e C aggiunte a PAGINE in `controllo.py`: nuova=B1, in-corso-vuota=B2, in-corso=B3, pesce-quale=B4, pesce-cerca=B5, cattura=B6, pesce-bravo=B7, pesce-altro=B8, chiudi=B9, chiusa=B10, pesce-amo=B11, pesce-ora=B12, pesce-manca=B13, fishy-ascolto=C1, fishy-pensa=C2, fishy-fatto=C3, fishy-capito=C4, fishy-scrivo=C5, fishy-rete=C6, fishy-quale=C7, fishy-dove=C8, fishy-annuncio=C9, fishy-stanco=C10, fishy-annullato=C11.
- **Tocchi veri** (`controllo/prove_tocchi.py`, API finta con stato, ogni prova anche senza rete): avvio giornata, pesce senza misure, pesce con misure, modifica, elimina, cambio esca/altri particolari (esca, tipo, come, distanza, verso, lotta, note salvati), ora fuori giornata (allunga la giornata, salva startTime), giornata già passata, chiusura, Fishy scritto (con e senza rete). Tutte ok. Trovato e corretto un difetto: ogni passo del pesce rimontava la pagina e «Indietro» tornava all'elenco invece del passo prima.
- Senza rete: il salvataggio va in coda (pesce, modifica, elimina, esca, ora, chiusura, avvio con giornata locale). Le foto non partono offline (avviso già esistente).

## Funzione di prima / dove ora / provata
| Prima | Ora | Provata |
|---|---|---|
| Aggiungi cattura | «Ho preso un pesce» (B3) | sì |
| Chiudi uscita | «Ho finito» (B3) → B9 | sì |
| Guarda il resoconto | «Com'è andata» | sì |
| Modifica dati | «Cambia i dati» | sì |
| Parla con Fishy (pannello) | «Dillo a Fishy» + Fishy ovunque, schermo intero | sì |
| Riga pesce «spigola # cm · # kg» | «Spigola, # cm, # kg alle #» | sì |
| Torna alle uscite | «Indietro» | sì |
| Cerca specie / Usa questo nome | B5 «Cerca un altro pesce», «Uso «…»», «Scrivo io il nome» | sì |
| Lunghezza, peso | B6 «Quanto è lungo / pesa» (− + e scrittura) | sì |
| Rilasciato | B6 «Rimesso in acqua?» Sì/No | sì (campo) |
| Altri dettagli: ora, esca, tipo esca, montatura, distanza, note | B8 «Aggiungi esca, ora e note» + B11 amo/piombo/filo | sì |
| Foto: aggiungi / rimuovi | B7 «Scatta foto o video», «Prendila dalle foto», «Togli la foto» | aggiunta e rimozione in vista; upload non provato offline (vedi dubbi) |
| Elimina cattura | «Elimina questo pesce» (+conferma) | sì |
| Salva modifiche | «Salva» | sì |
| Chiudi: note, stelle, visibilità, continua a pescare | B9 note, stelle, «La vedo solo io», «No, continuo a pescare» | sì |
| Menu in basso Home/Market/Social/Uscite/Crea nuovo | rinominati nelle fasi 1–2 (Casa, Giornate, Racconta e crea…), invariati in questa fase | già approvato |
| Fishy: parlare, scrivere, annullare/rifare, coda senza rete, microfono negato → scrivere, quale dici, dove peschi, annuncio | C1–C11 | sì (le 11 scene + tocchi) |

`parita.py --prima 4602 --dopo 4601`: tutte le voci NON TROVATO su /new, /session/s9/edit, catch/0, catch/new, close sono le rinomine della tabella. Su `/` e `/meteo` e `/session/s1` sono le rinomine delle fasi 1–2.

## Differenze dai disegni (con motivo)
- B1: la scheda «Sei qui» compare solo con posizione; mappa SVG decorativa (nessuna mappa vera).
- B6/B12: l'ora nativa del telefono può mostrare AM/PM nel browser di prova.
- B8: ancora al posto dell'amo come icona (set icone).
- B7 nuovo flusso: il harness mostra la schermata di modifica (riepilogo).
- C3: «Completa» appare solo se il dato manca davvero (nel finto non manca).
- C7: «Detta anche …» assente se non c'è l'alias; C9 mostra le voci del finto in altro ordine.
- Barra in basso di C: crema invece che bianca puro.
- Icona indietro: freccia in intestazione colorata, chevron nei passi.

## Dubbi
- B8 «Salva» salva l'intero pesce; B11 «Salva» torna a B8.
- «Raccontala agli amici» apre `/post/new` senza legare la giornata.
- Foto offline non salgono finché non c'è rete.
- Ho modificato `verifiche.js` (ignora `[inert]`), `controllo.py`, `dati_finti.py` per le scene Fishy.
