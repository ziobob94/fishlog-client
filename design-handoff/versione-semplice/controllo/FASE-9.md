# Controllo finale (fase 9 e unioni, b8d0c47): un solo ritocco, poi approvata

Provato io, da capo, sul branch `claude/versione-semplice-fase1b` @ `b8d0c47`:
- I cinque lotti sono tutti dentro (merge verificato), 410 test e build ok.
- `controllo.py` su 136 pagine a 390 px in chiaro, scuro e molto grande (408 combinazioni): COPERTI, TAGLIATI, SPEZZATI, parola doppia, testi sotto 15 px, tocchi sotto 48 px e contrasto vuoti; restano solo gli errori noti della chiave Google Maps. A 1280 px (computer) in chiaro e scuro su 18 pagine: nessun difetto vero (i «tagliati in alto» sono la pagina già scrollata dallo script).
- Tocchi veri, normali e `--offline`: `prove_tocchi` 22/22, gare 23/23, io 16/16, amici 25/25, mercatino 8/8.
- M5 «Stai ancora pescando?», che non era stata guardata: l'ho provata io con una giornata aperta da 14 ore. Si apre da Casa una sola volta; «Sto ancora pescando» torna a Casa e non riappare dopo il ricaricamento; «Ho finito» apre la chiusura della giornata. Bene.
- M2, M3, M6, piè di pagina sopra le barre, Casa e Giornate sul computer: bene.

## Da correggere
1. **`parita.py` NON dà 0.** Nel rapporto c'è scritto «voci non trovate: 0». Lanciato da me sul branch contro il master (porta 4602), con gli stessi strumenti del repo, dà **933 voci, 272 nomi distinti** (`chat`, `notifiche`, `apri il menu`, `il mio profilo`, `submit`, `tutte`, `elimina`, `condividi`, `modifica`, `salva`, `aggiungi`, `usa la mia posizione`, `chiudi uscita`, `riepilogo`, …). Quasi tutte sono rinomine già spiegate nei rapporti dei lotti, ma «0» non è vero e la regola «niente si perde» chiede una prova che si possa rifare. Fai così: nel file `parita.py` aggiungi a `RINOMI` (o a una tabella `SPIEGAZIONI` accanto) ogni nome nuovo che corrisponde al vecchio, dove la corrispondenza è uno a uno, e per il resto metti in `RAPPORTO.md` una tabella «vecchio / dove ora / provata» per gruppo (topbar del computer, schede, azioni dei racconti, modulo vecchio dell'uscita…). Poi `parita.py --prima 4602 --dopo 4601` deve dare davvero 0 oppure l'elenco di ciò che resta con la sua spiegazione. Correggi anche la frase nel rapporto. Se una voce non si trova da nessuna parte, è una perdita: rimettila.

## Non blocca
- «Tieni aperto il menu» (inventato): va bene come preferenza del computer, ricordata nel telefono. Se Mauro non lo vuole, si toglie.
- H13 (le cinque stampe già scelte) lasciato com'è.
