# Rapporto lotto 1 «giornate-pesci» (fase 4: D1–D19 + E1–E9)

Branch: `claude/versione-semplice-lotto-giornate-pesci` (da `claude/versione-semplice-fase1b` @ 646a9d4). Nessun merge.

## Cosa c'è
| Schermata | Dove | Come si apre |
|---|---|---|
| D1 Le mie giornate | `SessionsView` + `SessionCard` | `/sessions` |
| D10 Scegli le giornate | `SessionFilters` dentro `SessionsView` | `/sessions?scegli=1` |
| D2 Una giornata | `SessionView` | `/session/:id` |
| D3 Un pesce | `SessionView` | `/session/:id?pesce=<id>` |
| D11 Tutti i numeri | `SessionView` | `/session/:id?numeri=1` |
| D17 Foto e video | `SessionView` + `MediaUploader` | `/session/:id?foto=1` |
| D19 Foto a tutto schermo | `CatchGallery` | tocco sulla foto |
| D4 Cambia i dati e D5–D7, D12–D15 | `SessionForm` (parte «menu») + `EditSessionView` | `/session/:id/edit` |
| D9 Cancello la giornata / D18 Esci senza salvare | `giornate/AskSheet.vue` (nuovo) dentro `SessionForm` | |
| D8 Manda la giornata | `ShareSessionSheet` (schermo intero) | «Manda» |
| D16 Pagina pubblica | `SessionPublicView` | `/s/…` |
| E1 I miei pesci / E7 Dal più grande | `CatchesRankingPage` | `/utenti/:id/catture` e `?fila=1[&specie=…]` |
| E2 I miei numeri | `StatsView` | `/stats` |
| E3 Pesci del mare / E8 Che mese | `SpeciesSearchView` + `giornate/SpeciesTile.vue` | `/species`, `/species?mese=1` |
| E4 La spigola / E9 Pesce protetto | `SpeciesView` | `/species/:nome` |
| E5 Classifica | `LeaderboardView` | `/classifica` |
| E6 Dove ho pescato | `WhereFishedView` + `GlobeCard` | `/dove-ho-pescato` |

Stili nuovi: solo `src/assets/giornate-simple.css` (prefisso `gs-`), sopra `sx-*` e `fs-*` già esistenti. Utility: `src/utils/giornate.js`. Stringhe: gruppi nuovi `giornate` e `pesci` in `it.json` (nessun altro gruppo toccato; `catchesRanking`, `species`, `leaderboard` ecc. restano per compatibilità).
Le sottoschermate stanno nell'indirizzo come parametri (`?pesce`, `?numeri`, `?foto`, `?scegli`, `?mese`, `?fila`): nessuna modifica al router.

## Controlli
- Test: 315 passati (305 + 10 nuovi in `tests/giornate.test.js`), 1 todo. Build ok.
- `controllo.py` su 14 pagine (`giornate, giornata, giornate-scegli, giornata-pesce, giornata-numeri, giornata-foto, cambia, numeri, miei-pesci, fila, specie, specie-mese, classifica, dove`) in `light,dark,light+large,light+xlarge` a 390, 360, 320: COPERTI, TAGLIATI, SPEZZATI, parola doppia, di lato, sotto 15 px, sotto 48 px, contrasto, errori tutti vuoti. Unica voce: «icone mute» = il bottone «Apri la foto 1 di 1» (è la foto stessa, ha il nome per i lettori di schermo e il «1 di N foto» accanto).
- Coppie (design a sinistra, app a destra): `coppia-<modo>-<pagina>.png` generate con `python3 controllo.py --porta 4601 --larghezza <390|360|320> --uscita <cartella> --modi light,dark,light+large,light+xlarge --pagine <elenco>`. Le ho guardate in light a 390 per tutte e a 320 xlarge per `fila` e `cambia` (le righe vanno a capo in colonna: leggibile, nulla tagliato). Nuove `PAGINE` in `controllo.py`: `miei-pesci`, `fila`, `specie-mese`, `giornate-scegli`, `giornata-pesce`, `giornata-numeri`, `giornata-foto`, `cambia`. E4/E9 non sono nei dati finti (la scheda specie è «non trovata»): le ho provate con una risposta finta mia (`/species/Spigola` con calendario, taglia minima; e una specie protetta) e vanno come il disegno.
- `parita.py --prima 4602 --dopo 4601` (4602 = master): vedi tabella sotto, ogni «NON TROVATO» spiegato.
- Prove con tocchi veri (`prove_tocchi.py`, tutte `tap()`): le 12 delle fasi precedenti passano, `fishy` compreso (dopo la correzione: `dati_finti.py`, `controllo.py` e `verifiche.js` erano tornati alla versione vecchia del branch di design; li ho riportati a 646a9d4 aggiungendo solo le mie pagine in `PAGINE`). Nuove, tutte OK: `g_elenco`, `g_giornata` (apre pesce, «Cancella» → «No, tienilo» non chiama, «Sì, cancella» salva), `g_numeri` (numeri + foto), `g_cambia` (Appunti → Salva manda PATCH con il testo), `g_esci_senza_salvare`, `g_cancella_giornata` (No non cancella, Sì manda DELETE), `g_condividi`, `g_fila` (lunghezza, filtro pesce), `g_mese` (Che mese? → «A marzo»), `g_classifica`. Tutte le 22 prove passano. Non provate offline: sono pagine di lettura o salvano con la stessa coda delle fasi 1–3.

## Funzione di prima / dove ora / provata
| Prima | Ora | Provata |
|---|---|---|
| Elenco uscite con scorrimento infinito | D1 a gruppi per mese + «Mostra le altre» | controllo, g_elenco |
| Cerca luogo/note | campo «Cerca un posto o un appunto» in D1 e D10 | g_elenco |
| Filtri tecnica e date | D10 «Scegli le giornate» (chip Tutti/tecniche, Dal/Al, «Togli tutte le scelte») | g_elenco |
| Uscita in corso in cima | riquadro «Stai pescando adesso» in D1 | controllo |
| Scheda uscita: galleria foto, voto, note, tipo di pesca, visibilità, mare/tempo, mappa, numeri | D2 (+ D11 numeri) | controllo, g_numeri |
| Elenco catture → modifica cattura | righe «I pesci» → D3 «Correggi questo pesce» → `/session/:id/catch/:idx` | g_giornata |
| Elimina cattura | D3 «Cancella» (foglio con Fishy, No/Sì) + «Rimetti com'era» | g_giornata |
| Aggiungi cattura | «Aggiungi un pesce dimenticato» (D2, giornata chiusa del proprietario) | controllo |
| Foto & video della giornata (carica, didascalia, elimina) | D17 (Scatta / Dalle foto / «Cosa si vede?» / «Togli») e «+ Foto» in D3 per il singolo pesce | controllo (senza foto nei dati finti, solo lo stato vuoto) |
| Condividi uscita (link, copia, spegni) | D8 «Manda la giornata» (stesse chiamate); anche in `CloseSessionView` | g_condividi |
| Modifica / Elimina uscita | «Cambia» in D2 → D4; «Cancella questa giornata» in D4 con D9 (prima c'era una doppia conferma, ora una sola) | g_cancella_giornata |
| Sezioni del modulo (generale, luogo, acqua e meteo, note, visibilità, gruppi, voto) | D5, D12, D6+D13, D14, D7+D15, voto in D4 | g_cambia |
| Ricalcola dal GPS | «Riempi da solo posto e tempo» (D4) e «Ricontrolla da solo» (D6) | controllo |
| Conferma di uscita con modifiche | D18 «Esci senza salvare?» | g_esci_senza_salvare |
| Pagina pubblica uscita | D16 | controllo (a vista) |
| Statistiche (totali, mesi, voto, specie più prese) | E2; l'elenco delle specie è in E1 («Tutti i miei pesci» in fondo a E2) | controllo |
| Classifica personale (record, totali, per peso/lunghezza/specie, periodo, filtro pesce, «mostra altre») | E1 (record, specie) + E7 (In fila per / Quando / Quale pesce / «Mostra altri pesci») | g_fila |
| Specie: ricerca, In stagione/Tutte, mese, posizione, offline, segnalazione | E3, E8, «Manca un pesce? Dillo a noi» (campo + invio) | g_mese |
| Specie: stato legale, protetta, calendario, esche, montatura, filo, tecniche, filtri tecnica/acqua | E4/E9 | prova con risposta finta |
| Classifica utenti (podio, elenco, periodi, formula) | E5 | g_classifica |
| Dove ho pescato (mappa, zoom, posizione, mappa/satellite, elenco) | E6 (+ «Vedi tutti i posti» = «mostra le pescate») | controllo (la mappa Google non si carica nei dati finti) |
| Pulsante «Tab trap», tastiera, ESC nei fogli | invariati (BottomSheet) | prove_tocchi |

## NON TROVATO in parita.py: spiegazioni
- `/sessions`: «cerca luogo, note…» → «Cerca un posto o un appunto»; tecniche e «date» → D10; «tutte» → «Tutti»; le righe-uscita ora sono una sola riga con altro testo; «notifiche» non c'è più in alto: il topbar mobile è nascosto dalle pagine con `ownHeader` (vedi «Per il lotto finale»).
- `/session/s1`: «aggiungi cattura» → «Aggiungi un pesce dimenticato»; «condividi uscita» → «Manda»; «elimina» → D4; «foto & video» → «Foto e video della giornata»; «modifica» → «Cambia»; «modifica cattura: X» → D3 «Correggi questo pesce».
- `/session/s1/edit`: «riepilogo» eliminato (le righe di D4 hanno già il riassunto); sezioni «generale/luogo/note/visibilità/voto/acqua e meteo» → righe di D4; «elimina uscita» → «Cancella questa giornata»; «salva» è la barra fissa dentro ogni voce (D5…); «ricalcola dal GPS» → «Riempi da solo posto e tempo».
- `/stats`: i nomi delle specie in elenco → «Prendi soprattutto…» (la prima) e il pulsante «Tutti i miei pesci» (E1).
- `/species`: «cerca una specie…» → «Cerca un pesce»; «in stagione/tutte» → «Di stagione/Tutti»; «mese: dicembre. cambia mese» → «Cambia mese».
- `/species/Spigola`: i due menù a tendina → chip «Con quale pesca?» e «In che acqua?».
- `/utenti/u1/catture`: «per peso/lunghezza/specie», periodo e filtro specie → chip in E7 (si arriva con «Mettili in fila»); i singoli pesci → righe di E1 e E7.
- `/session/s9/edit`, `/session/s9/close`: pagine delle fasi 1–3 (non mie), differenze già approvate.

## Differenze dai disegni / dubbi
- D1: sotto il titolo «N volte a pesca» senza «quest'anno» (il totale arriva da tutte le giornate).
- D1/D10: il server non cerca fra le specie: il campo dice «Cerca un posto o un appunto».
- D5: manca la mappina decorativa; D3 senza pesci d'esempio non mostra «foto 2 e 3».
- E2: «Vai spesso: Bagno Corallo» al posto di «al…» (la preposizione cambia col nome); si mostra solo con almeno 2 giornate nello stesso posto, contate sulle ultime 200.
- E4: il sottotitolo è «In latino …» (l'API non ha il nome comune alternativo, es. «branzino»); «Ne hai presi N» viene dalla tua classifica per specie.
- E3: le righe «Almeno 25 cm» appaiono solo se l'API manda `minSizeCm` (il disegno lo suppone); altrimenti si vede il livello di stagione.
- D9: il testo ora ha singolare e plurale («il pesce», «i 3 pesci», «la foto», «le 2 foto») e salta la parte che non c'è.
- `MyBoardView` non toccata: è il profilo (I8), lo fa il lotto amici/io. `StatBar`, `InfoItem`, `CatchThumb` non sono più usate da queste pagine (nessuna rimossa).
- Aggiunta sul parametro `variant="tile"` di `MediaUploader` per il «+ Foto» di D3.

## Per il lotto finale (non toccato)
1. Router: solo `/species/:name` non ha `meta.ownHeader`; con la mia intestazione sul telefono compaiono due barre (topbar + PageHeader). Aggiungere `ownHeader: true` (le altre mie rotte lo hanno già).
2. `ConfirmHost`/`useUnsavedGuard` e `confirmDialog` hanno ancora il vecchio stile: D9 e D18 usano il mio `AskSheet` (si può promuovere a componente condiviso).
3. Sul telefono il topbar nascosto toglie «Notifiche» dalle pagine con intestazione propria: va previsto nell'intestazione o nella barra.
4. `PageHeader`: `back="/percorso"` e `back` booleano vanno bene; manca la variante senza Fishy (E8 non lo mostra).
5. `fishing.cast.less/more` e `catchesRanking.*`, `species.*`, `leaderboard.*` restano in `it.json` ma in parte non più usate: pulizia a fine lavori.
6. `prove_tocchi.py`: `tap()` ora usa `.tap()` e aspetta se c'è un foglio aperto; registra le chiamate non-GET in `ST['calls']`.
