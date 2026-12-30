# Controllo lotto mercatino (6d0a360): un ritocco, poi approvato

Provato io: 327 test e build ok; `controllo.py` su 17 pagine in chiaro, scuro e molto grande a 390, e chiaro e molto grande a 360 e 320: COPERTI, SPEZZATI, parola doppia e tocchi sotto 48 px vuoti; `prove_mercatino.py` 8 su 8, anche `--offline`. Guardate tutte le coppie G1–G17 (chiaro e Sera): vicine ai disegni; le differenze del rapporto sono motivate. Nessun file fuori dal lotto toccato (solo market, viste del mercatino, `it.json`, composable e CSS suoi).

## Da correggere
1. **Tema Sera, G2 (annuncio):** le iniziali del venditore («SE») sono chiare su fondo chiaro, contrasto 1,67. Scritta scura (almeno 4,5). Controlla lo stesso avatar in G4, G11 e negli elenchi.

## Per il lotto finale (messi qui per non perderli)
- In `/market/:id`, `/market/new`, `/market/sell` sopra la pagina compare la barra comune (Menu, Messaggi, Avvisi, Io, Fishy) **e** la testata della pagina con un secondo Fishy. Con scritte molto grandi a 360 il Fishy della barra esce dallo schermo (379 px). Nel disegno la barra comune non c'è: va tolta da queste pagine.
- Barre in basso (`hideBottomNav`) da nascondere nei passi G5–G7, G9, G10, G2; `sameView` per `/market` e `/market/new`; campanella e «Menu» in G1.
