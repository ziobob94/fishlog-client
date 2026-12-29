# FishLog, la versione semplice

Nuovo aspetto dell'app: colori caldi, testo grande, parole di tutti i giorni. Deve usarla senza aiuto un bambino e una persona anziana.
**Sostituisce** lo stile «carta nautica» di `../HANDOFF.md`. Le funzioni e i dati restano quelli di oggi: qui cambiano aspetto, parole e ordine delle cose.

| Cartella | Cosa c'è |
|---|---|
| `schermate/` | Un PNG per schermata, con lo stesso codice del canvas (`B3-Giornata-in-corso.png`). È il riferimento visivo. |
| `tokens-semplice.css` | Colori dei due temi: Sole (predefinito) e Sera. |
| `componenti/pezzi.css` | Misure di bottoni, elenchi, campi, barra in basso. |
| `componenti/pesce-*.svg` | 8 pesci disegnati. |
| `componenti/icone-24px.json` | Tracciati delle icone (viewBox 24, tratto 2.2). Vanno bene anche le equivalenti di lucide già in uso. |
| `sorgenti/` | HTML delle schermate: da lì si copiano valori esatti e disegni (mare e barchetta in `A1`, onda sotto l'intestazione in tutte). |

## Regole

1. Un solo bottone rosso principale per schermata (68 px). Gli altri almeno 48 px.
2. Ogni icona ha la sua parola accanto. Mai un'icona da sola.
3. «Indietro» scritto, sempre in alto a sinistra. Fishy sempre in alto a destra: sostituisce il bottone tondo (`FishyFab.vue`).
4. Testo base 17 px, mai sotto 15. Numeri in Fraunces, niente JetBrains Mono.
5. Niente gesti obbligatori (trascinare, tenere premuto, scorrere di lato).
6. I dettagli tecnici (montatura, pressione, direzione precisa del vento) restano, ma un passo più in là e facoltativi. Non eliminare campi.
7. Ogni parte dell'app ha il suo colore di intestazione (`--b-casa`, `--b-pesca`, `--b-gior`, `--b-pesci`, `--b-amici`, `--b-merc`, `--b-gare`, `--b-io`).
8. Contrasto almeno 4,5:1. Il colore non è mai l'unico segnale.
9. Movimento solo con `prefers-reduced-motion: no-preference` e con l'opzione «Disegni che si muovono».

## Barra in basso

Casa · Giornate · **Pesca** · Amici · Mercatino. «Pesca» apre `B1`, oppure `B3` se c'è una giornata in corso. Oggi il «+» apre `CreateSheet.vue`: le altre voci si spostano dove servono (racconto, storia, evento in Amici `F2`; annuncio in Mercatino `G5`).

## Schermate e file di oggi

| Codice | Schermata | File attuale |
|---|---|---|
| A1, A2 | Casa | `HomeView.vue`, `HomeNowCard.vue` |
| A3, A4 | Che tempo fa, un giorno | `WeatherPage.vue`, `WeatherDayPage.vue` |
| A5 | I miei posti | `components/favorites/` |
| B1 | Dove peschi? | `NewSessionView.vue` |
| B2, B3 | Giornata in corso | `form/OngoingCatchForm.vue` |
| B4–B8 | Ho preso un pesce, in 3 passi | `CatchFormView.vue`, ricerca specie |
| B9, B10 | Com'è andata, Bella giornata | `CloseSessionView.vue` |
| C1–C6 | Fishy a schermo intero | `FishySheet.vue`, `form/FishyPanel.vue` |
| D1 | Le mie giornate | `SessionsView.vue` |
| D2, D3 | Una giornata, un pesce | `SessionView.vue`, `CatchGallery.vue` |
| D4–D7, D9 | Cambia i dati | `EditSessionView.vue`, `form/SessionForm.vue` |
| D8 | Manda la giornata | `ShareSessionSheet.vue` |
| E1, E2, E6 | I miei pesci, numeri, mappa | `CatchesRankingPage.vue`, `StatsView.vue`, `GlobeCard.vue` |
| E3, E4 | Pesci del mare, scheda | `SpeciesSearchView.vue`, `SpeciesView.vue` |
| E5 | Classifica | `LeaderboardView.vue` |
| F1–F4 | Amici, racconto, risposte | `FeedView.vue`, `CreateSheet.vue`, `PostComposeView.vue`, `PostDetailView.vue` |
| F5, F6 | Storie | `StoryViewerView.vue`, `StoryComposerView.vue` |
| F7, F8 | Messaggi | `ChatView.vue`, `GroupChatView.vue` |
| F9–F12 | Amici, gruppi, uscita insieme, profilo | `FriendsView.vue`, `GroupsView.vue`, evento in `PostComposeView.vue`, `UserProfileView.vue` |
| G1–G9 | Mercatino | `MarketView.vue`, `ListingView.vue`, scheda «Vicino a te», `ShopView.vue`, `NewListingView.vue`, `MyListingsView.vue`, `SellerView.vue` |
| H1–H6 | Gare | `views/fipsas/` |
| I1–I5 | Io, scritte, avvisi, privacy, dati | `ProfileView.vue`, `NotificationsView.vue`, `ProfileSettingsView.vue` |
| I6, I7 | Entra, crea profilo | `LoginView.vue`, `RegisterView.vue` |
| L1–L13 | Sera e scritte grandi | verifica dei temi |

## Da sapere

- Nomi, numeri, foto e testi sono di esempio. Le misure minime dei pesci arrivano sempre dal server con la fonte: non copiare quelle del disegno.
- «Non lo so» in `B4` salva il pesce con un nome provvisorio, da completare dopo. Oggi la specie è obbligatoria: usare il nome libero che l'app già accetta.
- `B9` chiede 4 risposte (Male, Così così, Bene, Benissimo). Il voto di oggi va da 1 a 5: salvare 1, 3, 4, 5 e mostrare i vecchi voti senza cambiarli.
- «Scritte»: oggi c'è solo Normale / Più grande (`stores/theme.js`). Servono tre misure: 17, 20 e 24 px.
- «Da solo» nei colori segue `prefers-color-scheme`.
- Le schermate per il computer, l'amministrazione, le pagine legali, il recupero password e i pannelli tecnici delle Gare (regole di punteggio, stampa) non sono ancora disegnati: applicare solo colori e scritte nuovi.
- Le icone dell'app restano quelle con Fishy robot (`../assets/`).

## Parole

| Oggi | Poi |
|---|---|
| Uscita / Uscite | Giornata / Giornate |
| Nuova uscita | Inizia a pescare |
| Aggiungi cattura | Ho preso un pesce |
| Chiudi uscita | Ho finito |
| Modifica dati | Cambia i dati |
| Riepilogo | Com'è andata |
| Statistiche | I miei numeri |
| Specie | Pesci del mare |
| Notifiche | Avvisi |
| Bacheca, Post | Amici, Racconto |
| Market, Nuovo annuncio | Mercatino, Vendi |
| Rilasciato | Rimesso in acqua |
| Visibilità | Chi la vede? |
| Impostazioni, Aspetto | Io, Scritte e colori |
