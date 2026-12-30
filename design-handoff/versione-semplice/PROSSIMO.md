# Prossimo lavoro

Questo file sostituisce il prompt copiato a mano. Lo scrive chi disegna e controlla, sul branch `design/restyling-handoff`. Lo legge chi scrive il codice, quando Mauro lo chiede.

**Stato:** fase 2 approvata (`33d62e2`). Da fare: **fase 3**, a pesca e Fishy.

## Come ci si passa il lavoro

1. Chi scrive il codice fa `git fetch`, aggiorna `design-handoff/` da `origin/design/restyling-handoff` e legge questo file.
2. Lavora sul branch dell'app indicato qui, senza merge.
3. Alla fine scrive `design-handoff/versione-semplice/RAPPORTO.md` sullo stesso branch dell'app: commit, test, differenze dai disegni con il motivo, tabella delle funzioni, note sulle coppie, dubbi. Poi push, e si ferma.
4. Chi controlla legge `RAPPORTO.md`, prova l'app, scrive l'esito in `controllo/FASE-*.md` e aggiorna questo file.
5. La fase dopo parte solo quando Mauro dà il via. Merge e pubblicazione li decide solo Mauro.

## Fase 3

Branch: `claude/versione-semplice-fase1b`. Leggi `controllo/FASE-2b.md` e `LEGGIMI.md` (parte «Quando le scritte sono grandi»).

**Commit 1.** I 10 ritocchi di `FASE-2b.md`, con test per il 7, l'8 e il 9.

**Commit 2. A pesca**, `B1`–`B13` (più `L3`, `L4`, `L10`, `L11` per Sera e scritte grandi):

- Parti da `schermate/` e `sorgenti/`: stesso ordine, stesse parole, stessi riquadri. Niente componenti vecchi dentro la pagina nuova.
- `B1` «Dove peschi?». `B2` e `B3` giornata in corso: «Ho preso un pesce», subito sotto «Cambia i dati» e «Com'è andata», in fondo sempre visibili «Dillo a Fishy» e «Ho finito».
- Un pesce in tre passi: `B4` quale, `B6` quanto è grande, `B7` foto e salva. Il resto in `B8` e `B11`, sempre facoltativo.
- La foto del pesce si vede nell'elenco, nel dettaglio e nel riepilogo, se c'è.
- `B9` e `B10` per chiudere, `B12` se l'ora non torna, `B13` se manca un pesce.
- Un campo che non è nel disegno non si toglie: va in `B8` o `B11`.
- Indietro, chiusura dell'app o mancanza di rete non fanno perdere quello che è già scritto.

**Commit 3. Fishy**, `C1`–`C11` (più `L5`, `L12`):

- Schermo intero. Un tocco su Fishy, da qualsiasi pagina, apre `C1` e l'ascolto parte subito.
- Tutti gli stati: ascolto, ci penso, fatto, non ho capito, scrivo, senza internet, quale dici, dove peschi, annuncio pronto, sono stanco, annullato.
- Restano: più azioni insieme, annulla e rimetti, correggi, coda senza rete, microfono negato (si passa a scrivere).

**Nessuna funzione si perde.**

- `parita.py --prima 4602 --dopo 4601` (4602 = master): spiega ogni «NON TROVATO».
- `parita.py` vede solo i nomi. Prova con tocchi veri: inizia, pesce con foto, pesce senza misura, modifica, elimina, cambio esca, ora fuori dalla giornata, chiudi, giornata già passata, tutto anche senza rete.
- Tabella nel rapporto: funzione di prima, dove si trova ora, provata.

**Controlli.**

- `controllo.py --modi light,dark,light+large,light+xlarge`, poi con `--larghezza 360` e `320`: COPERTI, TAGLIATI, SPEZZATI e parola doppia vuoti sulle pagine di Casa, meteo, pesca e Fishy.
- Aggiungi a `PAGINE` le schermate nuove B e C con il loro disegno e scrivi i percorsi nel rapporto.
- Guarda ogni `coppia-*.png` e scrivi: uguale, oppure cosa cambia e perché.
- Almeno 278 test e build ok, con test nuovi per i tre passi e gli stati di Fishy.

Poi fermati: la fase 4 parte solo con il via di Mauro.
