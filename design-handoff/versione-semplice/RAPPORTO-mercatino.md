# Rapporto lotto 3 — Mercatino (fase 6, G1–G17)

Branch `claude/versione-semplice-lotto-mercatino`, partita da `claude/versione-semplice-fase1b` (`646a9d4`). Non è stato fatto nessun merge.
(Nome file `RAPPORTO-mercatino.md` per non sovrascrivere il `RAPPORTO.md` della fase 3.)

## Commit
- `1938dab` aggiorna `design-handoff/` da `origin/design/restyling-handoff`
- `85343ea` G1–G17: pagine nuove, passi per vendere, vetrina e negozi, test
- `f6844e1` rifiniture CSS, sottotitolo vicini, strumenti di controllo
- (ultimo) prove con tocchi veri + questo rapporto

## Numeri
- Test: **327 passati** (+1 todo); prima 305. 22 nuovi in `src/utils/__tests__/marketFlow.test.js`.
- `npm run build`: ok.
- `controllo.py`, 17 pagine, modi `light`, `dark`, `light+large`, `light+xlarge` a 390; `light`, `large`, `xlarge` anche a 360 e 320: nessun COPERTO / SPEZZATO / parola doppia / scroll di lato / tocco sotto 48 px. Unica voce rimasta: TAGLIATI «Parla con Fishy a destra» su annuncio, annuncio-mio, vetrina-negozio nei modi large/xlarge (falso positivo noto del bottone Fishy dentro PageHeader con titoli lunghi, come nel rapporto della fase 3; non è codice mio).
- Pagine aggiunte a `controllo.py`: mercatino, annuncio, mercatino-scelte, mercatino-negozi, mercatino-vicini, mercatino-ebay, vetrina-negozio, vendi-1/2/3, vendo, negozio-dati, annuncio-mio, vendere-come, richiesta, richiesta-no, vetrina. Scene 2–7 in `dati_finti.py` (`me_for`).
- `parita.py` sulle pagine del mercatino: 112 voci «NON TROVATO» (telefono + computer), tutte spiegate sotto (rinominate o spostate).
- Prove con tocchi veri: `controllo/prove_mercatino.py`, 8 prove, **tutte ok anche con `--offline`**.

## Struttura (senza toccare il router)
`PageTransition` rimonta la pagina a ogni cambio di `fullPath`, quindi le schermate nuove vivono sulla stessa rotta con la query: `/market?v=scelte|negozi|vicini|ebay`, `/market/new?passo=cosa|prezzo|riepilogo`, `/market/sell?passo=negozio`. Lo stato che deve sopravvivere al rimontaggio sta in composable a livello di modulo (`useMarketFilters`, `useListingDraft`, `useSellerReg`, `useMarketSurvey`). Il tasto Indietro del browser torna al passo prima e ritrova quello che avevi scritto (provato).

## Funzione di prima / dove ora / provata
| Funzione di prima | Dove ora | Provata |
|---|---|---|
| Schede Annunci / Negozi / eBay | Annunci nell'hub G1; «Negozi su FishLog» (G12) e «Cerca anche su eBay» (G13) come righe | controllo + tocco `negozio` |
| Icona Chat | riga «I miei messaggi» con badge | controllo |
| Icona Notifiche in testata | non più in testata (testata fuori dal lotto) → vedi «Per il lotto finale» | — |
| Cerca per testo | campo in G1 | tocco `filtro` |
| Filtri (categoria, condizione, venditore, luogo, prezzo min/max) | «Altre scelte e prezzo (n)» → G10; chip rimovibili sotto la ricerca | tocco `filtro`, test `activeFilterKeys` |
| Categorie in chip | Tutto + 3 chip in G1; le altre in G10 | controllo |
| Menu vista (griglia/lista/grandi/3 colonne) | G10 «A due / In fila / Grandi / A tre» | controllo 4 modi |
| Annunci vicini / negozi vicini (Google) | G3 `?v=vicini`, logica di `NearbyShops` invariata, «Chiama» e «Portami lì» | controllo scena 7 |
| Scheda annuncio: foto, prezzo, stato, descrizione, venditore, altri annunci | G2 | controllo |
| Scrivi al venditore | barra fissa «Scrivi a X» | controllo |
| Condividi | «Mandalo a qualcuno» (copia il link, toast) | controllo |
| Elimina annuncio | «Togli l'annuncio» con conferma | tocco `togli` (anche offline: niente cancellato) |
| Modifica | «Cambia» → stessa procedura a 3 passi | controllo |
| Cambia stato (disponibile/prenotato/venduto) | 3 radio, cambia subito | tocco `stato` (offline: nessuna richiesta) |
| Pubblica annuncio (foto, titolo, descrizione, categoria, condizione, prezzo, luogo, «Usa la mia posizione», mappa, visibilità amici/gruppi/tutti) | 3 passi G5–G7 | tocchi `pubblica`, `indietro`, `senza_titolo` |
| Bozza di Fishy (`market.draft`) | tessera Fishy nel passo 1, applicata anche se arriva a pagina aperta | controllo |
| I miei annunci | G8 «Quello che vendo» | controllo |
| Registrazione venditore / negozio con documento | G14 → G9 (validazione P.IVA 11 cifre ecc.) | tocco `richiesta`, test `shopRequestErrors` |
| Richiesta in revisione / rifiutata e rimanda | G15 | controllo scene 3 e 4 |
| Vetrina del negozio | G16 | controllo scena 5 |
| Pagina negozio con annunci | G4, «Mostra le altre» | tocco `negozio` |
| Sondaggio interessi | G17 a tutto schermo, auto la prima volta; riapribile da eBay | controllo |

## Spiegazione dei NON TROVATO di `parita.py`
- **/market**: Annunci/Negozi/eBay → righe «Negozi su FishLog», «Cerca anche su eBay»; «Chat» → «I miei messaggi»; «Notifiche» → campanella nella testata comune (non nel lotto); «Filtri» → «Altre scelte e prezzo»; menu vista → G10; «Tutte» → «Tutto»; categorie oltre le prime 3 → G10; testi delle schede riscritti (es. «Usato, Fano»).
- **/market/l1, l5**: Condividi → «Mandalo a qualcuno / Manda»; Elimina → «Togli l'annuncio»; Modifica → «Cambia»; Stato dell'annuncio → 3 radio; «Foto» → «Foto N»; «Vedi tutti gli annunci» → «Vedi tutte e N».
- **/market/new**: tutti i campi del modulo unico sono nei 3 passi; «Usa la mia posizione» → «Usa dove sono»; «Aggiungi» → «Aggiungi una foto»; «Pubblica annuncio» → «Metti in vendita»; amici/gruppi/tutti → radio di G7.
- **/market/mine, /market/sell, /market/shop/u10**: titoli e pulsanti riscritti con le stesse azioni (Vendi qualcosa, Inizia a vendere, Manda la richiesta, Scrivi/Chiama).
Nessuna funzione è sparita.

## Differenze dai disegni, con il motivo
- «Da chi?» in G10 omesso: `GET /listings` restituisce solo privati, i negozi hanno la loro lista.
- eBay sempre a righe, qualunque vista scelta.
- «Tuo amico» non è nei dati: sotto il venditore c'è tipo + luogo. Iniziali del venditore su 2 lettere. Distanza «a 800 m» invece di «metri».
- G3: sottotitolo «Vicino a …» con la città se il geocoder risponde, altrimenti «Vicino alla tua posizione» (nella prova il geocoder è finto). Raggio di partenza 25 km come prima (il disegno mostra 10).
- Le barre fisse (G10, G2, G5–G7, G9) stanno sopra la barra dell'app (`.fs-bar.mk-bar-up`), perché non posso nascondere la barra per query.
- Correzioni di difetti trovati: l'hub ora carica gli annunci all'apertura (prima il primo tab restava vuoto); la posizione per il CAP si chiede solo nella pagina eBay; se le foto non salgono l'annuncio non viene più duplicato (avviso e si va avanti); bozza salvata in localStorage e in memoria; Modifica richiede che l'annuncio caricato sia quello della pagina.
- Testi: modificati solo i gruppi `market`, `seller`, `nearby`, `marketSurvey` di `it.json`.

## Per il lotto finale (non toccato)
1. `hideBottomNav` per `/market/:id` (non proprietario), `/market?v=scelte`, `/market/new`, `/market/sell`: ora le barre fisse stanno sopra la barra dell'app.
2. PageHeader mostra «Menu» su G1 e ha la campanella (Avvisi) che il design dà per assente dalla testata.
3. Falso positivo TAGLIATI del bottone Fishy con titoli lunghi in PageHeader.
4. `/market` e `/market/new` non hanno `meta.sameView`: ogni passo rimonta la pagina (gestito con i composable, ma con `sameView` sarebbe più liscio).

## Dubbi
- Nel harness Google Maps è finto (`VITE_GOOGLE_MAPS_KEY=finta`): la mappa di G3 e «Scegli sulla mappa» non sono provate con Google vero.
- Le foto vere in G5/G2 non sono nei dati finti: provate con segnaposto.

## File del harness cambiati
`controllo.py`, `dati_finti.py`, `parita.py` (variabile `CHROMIUM`, scene 2–7, `me_for`), nuovo `prove_mercatino.py`.
