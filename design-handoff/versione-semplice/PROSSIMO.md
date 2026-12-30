# Prossimo lavoro

Questo file sostituisce il prompt copiato a mano. Lo scrive chi disegna e controlla, sul branch `design/restyling-handoff`. Lo legge chi scrive il codice, quando Mauro lo chiede.

**Stato:** fase 2 approvata (`33d62e2`). Fase 3 (a pesca e Fishy) **approvata su `646a9d4`** (`controllo/FASE-3.md`). Le fasi 4–9 partono a lotti solo con il via di Mauro. Dopo la fase 3 le fasi 4–9 vanno in parallelo, a lotti (vedi «Piano a lotti» in fondo). Nessun lotto parte senza il via di Mauro.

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

## Piano a lotti (fasi 4–9 in parallelo)

**Idea.** Ogni lotto è un thread di codice con un suo branch e **possiede** un insieme di file. Due lotti non toccano mai gli stessi file. Quello che è in comune (menu, barra, intestazioni, stili) non lo tocca nessun lotto: lo fa il lotto finale, da solo.

**Branch.** Ogni lotto parte da `claude/versione-semplice-fase1b` **dopo l'approvazione della fase 3** e lavora su `claude/versione-semplice-lotto-<nome>`. Nessun merge: Mauro decide. Lo stesso `RAPPORTO.md` vale per ogni lotto, ma si chiama `RAPPORTO-<nome>.md` così non si pestano.

### I lotti

| Lotto | Fasi e schermate | Pagine (src/views) e componenti che possiede | Parte quando |
|---|---|---|---|
| **giornate-pesci** | 4: D1–D19, E1–E9 | SessionsView, SessionView, EditSessionView, SessionPublicView, CatchFormView, CloseSessionView se resta, StatsView, SpeciesView, SpeciesSearchView, CatchesRankingPage, WhereFishedView, MyBoardView, LeaderboardView; SessionCard, SessionFilters, ShareSessionSheet, CatchGallery, CatchThumb, StatBar | **dopo** la fase 3: usa SessionForm, CatchesSection e OngoingCatchForm che la fase 3 riscrive |
| **amici** | 5: F1–F21, più il profilo (testata di I8) | FeedView, PostDetailView, PostComposeView, StoryComposerView, StoryViewerView, FriendsView, GroupsView, NewGroupView, GroupChatView, ChatView, UserProfileView, ProfileView (solo la testata); components/post/*, chat/*, StoriesRail, StorySticker, UserAvatar, profile/ProfileHeader e PostGrid | subito dopo la fase 3 |
| **mercatino** | 6: G1–G17 | MarketView, ListingView, NewListingView, EditListingView, MyListingsView, SellerView, ShopView; components/market/*, MarketSurveyModal | subito dopo la fase 3 |
| **gare** | 7: H1–H15 | views/fipsas/*, components/fipsas/*, shared/fipsas; il motore di calcolo non si tocca, si aggiungono solo test | subito dopo la fase 3 |
| **io-gestione** | 8: I1–I16 (tranne la testata del profilo), N1–N7 | ProfileSettingsView, LoginView, RegisterView, ForgotPasswordView, ResetPasswordView, ConfirmEmailView, AuthCallbackView, NotificationsView, AdminView, views/legal/*; PasswordInput, LocalStorageNotice, LegalFooter, profile/ProfileMenu | subito dopo la fase 3 |
| **finale** (da solo) | 9: P1–P4 computer, M1–M7 imprevisti, L1–L13 tema scuro e scritte grandi | src/layout/*, App.vue, router, PageHeader, AppIcon, HomeHero, main.css, motion.css, tokens-semplice.css, gli stati senza rete e «non si carica» in tutte le pagine | **solo dopo** che i cinque lotti sono approvati e uniti |

### File in comune: non li tocca nessun lotto dei primi cinque

`src/layout/*` (menu, barra in basso, intestazione), `src/App.vue`, `src/router/index.js`, `PageHeader`, `FishyButton`, `Fishy`, `FishySheet`, `AppIcon`, `icons.js`, `main.css`, `motion.css`, `tokens-semplice.css`, e i pezzi di Casa e meteo già approvati. Se a un lotto serve un cambiamento lì, lo scrive in `RAPPORTO-<nome>.md` sotto «Per il lotto finale» e **non lo fa**. Il solo pezzo nuovo ammesso è un file CSS suo (`<nome>-simple.css`, come `fishing-simple.css`), importato dalle sue pagine.

### Testi e traduzioni

C'è un solo file `src/i18n/locales/it.json` (128 KB): è il punto dove più facilmente due lotti si scontrano. Regola: ogni lotto aggiunge e cambia chiavi **solo dentro i gruppi delle sue pagine**, non riordina e non rimette in formato il file. Chi unisce per secondo risolve i conflitti del JSON a mano.

### Ordine di unione

1. Ogni lotto, finito e **controllato da me**, fa `git merge claude/versione-semplice-fase1b` (o rebase) prima della consegna, così il conflitto lo risolve chi ha scritto il codice.
2. Unione in `claude/versione-semplice-fase1b` nell'ordine in cui sono approvati, con 278+ test e build ok dopo ognuna. Ogni unione nel branch comune la decide Mauro.
3. Il lotto **finale** parte quando i cinque sono uniti, e fa il controllo di tutta l'app (4 modi, 360 e 320, computer, `parita.py` sull'insieme).
4. Il merge in produzione solo dopo il mio controllo finale e il via di Mauro.

### Per ogni lotto restano uguali le regole della fase 3

Parti da `schermate/` e `sorgenti/`; nessuna funzione si perde (tabella funzione / dove ora / provata); `controllo.py` nei 4 modi e a 360/320 con COPERTI, TAGLIATI, SPEZZATI e parola doppia vuoti; guardare ogni `coppia-*.png`; test almeno 278 più i nuovi; build ok; in fondo si scrive il rapporto e ci si ferma.

### Controllo

Io controllo un lotto alla volta, nell'ordine in cui arrivano. Se arrivano insieme, sono il collo di bottiglia: per questo i lotti più lunghi (gare, giornate-pesci) partono per primi.

### Stima dei tempi (a occhio, dalle fasi fatte)

Una fase di dimensioni medie è costata finora 2–4 ore di codice e uno o due giri di correzioni (la fase 2 ne ha avuti due, 9 ore in tutto con le attese).

- **In serie** (fasi 4–9 una dopo l'altra): circa 25–35 ore.
- **In parallelo** (cinque lotti insieme, poi il lotto finale): circa 8–12 ore per i lotti, più 3–5 per il finale e le unioni, **circa 12–16 ore in tutto**.
- Rischi: più conflitti in `it.json` e nei file di Casa, e il mio controllo che si accumula se i lotti arrivano in blocco.
