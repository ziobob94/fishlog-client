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
| `PROSSIMO.md` | Il lavoro da fare adesso e come ci si passa il lavoro. Si parte da qui. |
| `generatore/` | Gli script che creano i disegni. Non fanno parte dell'app. |
| `controllo/` | `controllo.py` fotografa l'app con dati finti e la mette accanto ai disegni. `parita.py` confronta bottoni, collegamenti e campi con master: ogni «NON TROVATO» va spiegato. `FASE-*.md` sono gli esiti, l'ultimo è `FASE-2b.md`. |
| `sorgenti/` | HTML delle schermate: da lì si copiano valori esatti e disegni (mare e barchetta in `A1`, onda sotto l'intestazione in tutte). |

## Regole

1. Un solo bottone rosso principale per schermata (68 px). Gli altri almeno 48 px.
2. Ogni icona ha la sua parola accanto. Mai un'icona da sola.
3. «Indietro» scritto, sempre in alto a sinistra. Fishy sempre in alto a destra (vedi «Scelte confermate»).
4. Testo base 17 px, mai sotto 15, sempre in rem così cresce con «Scritte». Fraunces solo per titoli e numeri grandi, da 22 px in su; ore, date e numeri piccoli in Nunito con `font-variant-numeric: tabular-nums`. Niente JetBrains Mono.
5. Niente gesti obbligatori (trascinare, tenere premuto, scorrere di lato).
6. I dettagli tecnici (montatura, pressione, direzione precisa del vento) restano, ma un passo più in là e facoltativi. Non eliminare campi.
7. Ogni parte dell'app ha il suo colore di intestazione (`--b-casa`, `--b-pesca`, `--b-gior`, `--b-pesci`, `--b-amici`, `--b-merc`, `--b-gare`, `--b-io`).
8. Contrasto almeno 4,5:1. Il colore non è mai l'unico segnale. Sul giallo `#f2a900` la scritta è bruna, mai bianca.
9. Movimento solo con `prefers-reduced-motion: no-preference` e secondo l'opzione «I disegni si muovono?» (come il telefono, sì, no).

## Scelte confermate

Confermate dal proprietario dell'app il 29 dicembre 2026: non riproporre alternative.

1. **Fishy al posto del bottone tondo.** `FishyFab.vue` non galleggia più sulle pagine. Fishy sta qui:
   - in alto a destra, in tutte le pagine con la barra in basso e nelle altre dove il disegno lo mostra;
   - in Casa (`A1`, `A2`) con il bottone «Dillo a Fishy», perché in alto ci sono Avvisi e Io;
   - nella giornata in corso (`B2`, `B3`) con la barra «Dillo a Fishy» in fondo, sempre visibile;
   - sul computer (`P1`) nel menu laterale.
   - Non compare nei moduli da riempire e nelle conferme, come oggi.
   - Gli stati del bottone di oggi restano su questi bottoni: ascolto, invio, riuscito, errore, numero di richieste in attesa. Un tocco apre `C1` e l'ascolto parte subito.
2. **«Pesca» serve solo per pescare.** `CreateSheet.vue` non si apre più dal bottone centrale. Tutte le sue voci restano: racconto, storia e uscita insieme da «Racconta qualcosa» (`F2`); annuncio da «Vendi» (`G1`, `G5`); messaggio e chat di gruppo da Messaggi (`F7`); gruppo di pesca da Gruppi (`F10`).

## Intestazione

Prima riga: «Indietro» (o «Menu») con la parola a sinistra, Fishy ultimo a destra, senza fumetto. Seconda riga: titolo intero, mai tagliato, e sotto il sottotitolo. Fondo del colore della sezione e onda in basso. Le altre azioni della pagina stanno sotto l'intestazione, con la parola.

## Barra in basso

Nascosta nelle pagine con un'azione fissa in basso (`B1`, `B2`, moduli). Casa · Giornate · **Pesca** · Amici · Mercatino. «Pesca» apre `B1`, oppure `B3` se c'è una giornata in corso. Oggi il «+» apre `CreateSheet.vue`: le altre voci si spostano dove servono (racconto, storia, evento in Amici `F2`; annuncio in Mercatino `G5`).

## Niente si perde

Regola che vale più delle altre: **ogni funzione di oggi resta**. La tabella dice dove va. Se una funzione dell'app non è in questa tabella, non toglierla: lasciala dov'è con colori e scritte nuovi, e segnalala.

**Casa e meteo**

| Funzione di oggi | Schermata |
|---|---|
| Riprendere la giornata aperta | A2 |
| Avviso giornata dimenticata | M5 |
| Meteo di oggi e aggiorna | A3 |
| Cerca luogo, posizione, mari | A6 |
| Vento, raffiche, rosa a 16 venti | A8 |
| Storia dei venti | A14 |
| Onde, onda lunga, corrente, maree | A7 |
| Pressione, luna, alba, umidità, UV, nuvole | A9 |
| Confronto con 3bmeteo | A9 |
| Ora per ora, 24 e 48 ore | A11 |
| Prossimi 7 e 15 giorni, riepilogo | A10 |
| Un giorno nel dettaglio, pesci probabili | A4 |
| Attività dei pesci, fattori, spiegazione | A12 |
| Posti preferiti: aggiungi e togli | A5, A6 |
| Posti preferiti: ordine | A13 |
| Mappamondo, satellite, elenco | E6 |

**A pesca**

| Funzione di oggi | Schermata |
|---|---|
| Nuova uscita: luogo, mappa, acqua, tecnica | B1 |
| Uscita già conclusa, giorno di fine | D5 |
| Specie: frequenti, ricerca, nome libero | B4, B5 |
| Segnala specie mancante | B13 |
| Peso, misura, rilasciato | B6 |
| Foto e video della cattura | B7 |
| Salva e aggiungine un'altra | B7 |
| Ora, distanza, direzione, durata lotta, note | B8 |
| Esca, tipo, presentazione | B8 |
| Montatura, amo, piombo, filo, girella | B11 |
| Allungare l'uscita se l'ora non torna | B12 |
| Chiudi uscita: voto da 1 a 5, note, visibilità | B9 |

**Fishy**

| Funzione di oggi | Schermata |
|---|---|
| Parlare e scrivere | C1, C5 |
| Più azioni insieme, annulla, correggi | C3 |
| Ripristina | C11 |
| Scelta tra specie simili | C7 |
| Chiede il luogo | C8 |
| Prepara e pubblica un annuncio | C9 |
| Coda senza rete | C6 |
| Servizio non disponibile | C10 |

**Giornate**

| Funzione di oggi | Schermata |
|---|---|
| Ricerca, date, tecnica | D10 |
| Dettaglio con condizioni complete | D2, D11 |
| Aggiungere una cattura dopo la fine | D2 |
| Scheda completa della cattura | D3 |
| Foto a tutto schermo, togli una foto | D19 |
| Foto e video dell'uscita, didascalie | D17 |
| Titolo, date, orari, tecnica, acqua | D5 |
| Soprannome, regione, coordinate, note sul luogo | D12 |
| Compila da solo luogo e meteo | D4, D6 |
| Mare, fiume, meteo in dettaglio | D13 |
| Note | D14 |
| Visibilità e gruppi | D7, D15 |
| Link pubblico: crea, copia, spegni | D8 |
| Pagina pubblica | D16 |
| Elimina | D9 |
| Esci senza salvare | D18 |

**Pesci e numeri**

| Funzione di oggi | Schermata |
|---|---|
| Record e classifica personale | E1, E7 |
| Ordina per peso, lunghezza, specie; periodo | E7 |
| Statistiche, voto medio, specie | E2 |
| Specie di stagione, mese, zona, tutte | E3, E8 |
| Scheda: legge, fonte, calendario, esche, lenza | E4 |
| Specie protetta | E9 |
| Classifica generale | E5 |

**Amici**

| Funzione di oggi | Schermata |
|---|---|
| Per te, amici, gruppi, eventi, salvati | F1 |
| Filtri: autore, date, vicinanza, hashtag | F13 |
| Salva, condividi, elimina, chiudi evento | F1, F14 |
| Post con uscita e cattura in evidenza | F3 |
| Commenti, risposte, reazioni | F4 |
| Storie: crea, adesivi, cambia fotocamera | F6 |
| Storie: guarda, rispondi, mi piace | F5 |
| Visualizzazioni ed eliminazione storia | F16 |
| Evento: crea | F11 |
| Evento: partecipo, forse, ospiti, risposte | F15 |
| Chat: ricerca, da leggere, preferiti, gruppi | F7 |
| Messaggi: foto, voce con velocità, posizione, file | F8 |
| Modifica ed elimina messaggio | F17 |
| Chat di gruppo: crea e gestisci | F20, F21 |
| Gruppi pesca: crea, membri, elimina | F10, F18, F19 |
| Amici: cerca, accetta, annulla, rimuovi | F9, F12 |

**Mercatino**

| Funzione di oggi | Schermata |
|---|---|
| Annunci, categorie, ricerca | G1 |
| Filtri, prezzo, zona, 4 modi di vedere | G10 |
| Annuncio, altri del venditore, condividi | G2 |
| I miei annunci e stato | G8, G11 |
| Pubblica: foto, copertina, descrizione, gruppi | G5, G6, G7 |
| Negozi vicini con filtri, chiama, indicazioni | G3 |
| Negozi FishLog e vetrina | G12, G4 |
| eBay e preferenze | G13, G17 |
| Vendere come privato o negozio | G14, G9 |
| Stato della verifica | G15 |
| Scheda del negozio, consegna, sito | G16 |

**Gare**

| Funzione di oggi | Schermata |
|---|---|
| Elenco e nuova prova | H1, H7 |
| Dati, duplica | H7, H2 |
| Regole di punteggio | H8 |
| Giudici | H9 |
| Iscritti, CSV, squadre | H3, H10 |
| Assente, retrocesso, escluso | H11 |
| Sorteggio e conflitti | H4 |
| Pesatura per settore, chiudi e riapri, coda | H12 |
| Catture valide, bonus, cappotto | H5 |
| Cinque classifiche | H6, P4 |
| PDF con anteprima | H13 |
| Link pubblico e QR | H14 |
| Pagina pubblica | H15 |

**Io e gestione**

| Funzione di oggi | Schermata |
|---|---|
| Profilo pubblico: racconti, eventi, uscite, salvati | I8 |
| Foto, nome utente, bio, luogo | I5 |
| Password, email, accessi collegati | I10 |
| Aspetto, testo, animazioni | I2 |
| Notifiche: leggi, cancella; email | I3, I9 |
| Visibilità predefinita, messaggi dal market | I4 |
| Esporta i dati, pagine legali | I11 |
| Elimina account | I12 |
| Accesso, registrazione, recupero | I6, I7, I13, I14 |
| Installa l'app | I15 |
| Menu con tutte le voci | I16 |
| Senza rete, da correggere, posizione spenta | M1, M6, M2 |
| Avviso sui dati salvati | M7 |
| Gestione: utenti e ruoli, uscite | N2, N3 |
| Gestione: negozi, server, normativa | N4, N5, N6, N7 |
| Uso da computer | P1 |

## Schermate e file di oggi

| Codice | Schermata | File attuale |
|---|---|---|
| A1, A2, A15 | Casa, anche con mare agitato | `HomeView.vue`, `HomeNowCard.vue`, `weather/HomeWeatherCard.vue` |
| A3, A7, A8, A9 | Che tempo fa, mare, vento, altri numeri | `WeatherPage.vue`, `weather/WeatherSea.vue`, `WindRoseSheet.vue`, `WeatherPressure.vue`, `CompareForecast.vue` |
| A4, A10, A11 | Un giorno, prossimi giorni, ora per ora | `WeatherDayPage.vue`, `weather/WeatherDaily.vue`, `WeatherHourly.vue` |
| A6 | Quale posto? | `weather/WeatherPlaceBar.vue`, `form/PlaceInput.vue` |
| A12 | I pesci oggi | `components/fishing/` |
| A5, A13 | I miei posti, ordine | `components/favorites/` |
| A14 | La storia dei venti | `weather/WindRoseSheet.vue` |
| B1 | Dove peschi? | `NewSessionView.vue` |
| B2, B3 | Giornata in corso | `form/OngoingCatchForm.vue` |
| B4–B8, B11, B12 | Ho preso un pesce, particolari, montatura, ora fuori dalla giornata | `CatchFormView.vue`, `form/SpeciesQuickAdd.vue`, `form/CatchesSection.vue` |
| B13 | Manca un pesce? | `form/SpeciesQuickAdd.vue`, `SpeciesView.vue` |
| B9, B10 | Com'è andata, Bella giornata | `CloseSessionView.vue`, `form/StarRating.vue` |
| C1–C11 | Fishy a schermo intero | `FishySheet.vue`, `form/FishyPanel.vue` |
| D1, D10 | Le mie giornate, scelte | `SessionsView.vue`, `SessionFilters.vue` |
| D2, D3, D11, D19 | Una giornata, un pesce, tutti i numeri, foto grande | `SessionView.vue`, `CatchGallery.vue`, `InfoItem.vue` |
| D4–D7, D9, D12–D15, D17, D18 | Cambia i dati e le sue parti | `EditSessionView.vue`, `form/SessionForm.vue`, `MediaUploader.vue` |
| D8, D16 | Manda la giornata, pagina pubblica | `ShareSessionSheet.vue`, `SessionPublicView.vue` |
| E1, E7 | I miei pesci, dal più grande | `CatchesRankingPage.vue` |
| E2, E6 | I miei numeri, dove ho pescato | `StatsView.vue`, `GlobeCard.vue` |
| E3, E4, E8, E9 | Pesci del mare, scheda, mese, protetto | `SpeciesSearchView.vue`, `SpeciesView.vue` |
| E5 | Classifica | `LeaderboardView.vue` |
| F1, F13, F14 | Amici, cerca, altro | `FeedView.vue`, `MyBoardView.vue`, `post/PostCard.vue` |
| F2–F4 | Racconto e risposte | `CreateSheet.vue`, `PostComposeView.vue`, `PostDetailView.vue`, `post/CommentItem.vue` |
| F5, F6, F16 | Storie | `StoryViewerView.vue`, `StoryComposerView.vue` |
| F7, F8, F17 | Messaggi | `ChatView.vue`, `chat/ChatThread.vue`, `chat/AudioMessage.vue` |
| F20, F21 | Chat di gruppo | `NewGroupView.vue`, `GroupChatView.vue` |
| F9, F12 | Amici, profilo di un altro | `FriendsView.vue`, `UserProfileView.vue` |
| F10, F18, F19 | Gruppi di pesca | `GroupsView.vue` |
| F11, F15 | Uscita insieme, chi viene | evento in `PostComposeView.vue`, `post/PostCard.vue` |
| G1, G10, G12, G13, G17 | Mercatino, filtri, negozi, eBay, gusti | `MarketView.vue`, `market/ListingFilters.vue`, `ExternalListingCard.vue`, `MarketSurveyModal.vue` |
| G2, G4 | Annuncio, vetrina | `ListingView.vue`, `ShopView.vue` |
| G3 | Negozi vicini | `market/NearbyShops.vue` |
| G5–G7, G8, G11 | Vendi, quello che vendo | `NewListingView.vue`, `EditListingView.vue`, `market/ListingForm.vue`, `MyListingsView.vue` |
| G9, G14–G16 | Vendere come negozio | `SellerView.vue` |
| H1–H14 | Gare | `fipsas/FipsasListView.vue`, `FipsasProvaView.vue`, `components/fipsas/` |
| H15 | Pagina pubblica della gara | `fipsas/FipsasPublicView.vue` |
| I1, I8, I16 | Io, il mio profilo, vedi tutto | `ProfileView.vue`, `profile/ProfileMenu.vue`, menu in `App.vue` |
| I2, I4, I5, I9–I12 | Impostazioni | `ProfileSettingsView.vue`, `views/legal/` |
| I3 | Avvisi | `NotificationsView.vue` |
| I6, I7, I13, I14 | Entra, crea, recupera | `LoginView.vue`, `RegisterView.vue`, `ForgotPasswordView.vue`, `ResetPasswordView.vue`, `ConfirmEmailView.vue` |
| I15 | Sul telefono | «Installa app» nel menu |
| M1–M7 | Imprevisti | `weather/LocationHelp.vue`, `LocalStorageNotice.vue`, stati di errore e vuoti di ogni pagina |
| N1–N7 | Per chi gestisce | `AdminView.vue` |
| P1–P4 | Sul computer | stesse pagine da 1024 px in su, menu laterale |
| L1–L13 | Sera e scritte grandi | verifica dei temi |

## Da sapere

- Nomi, numeri, foto e testi sono di esempio. Le misure minime dei pesci arrivano sempre dal server con la fonte: non copiare quelle del disegno.
- «Non lo so» in `B4` salva il pesce con un nome provvisorio, da completare dopo. Oggi la specie è obbligatoria: usare il nome libero che l'app già accetta.
- `B9` usa le 5 stelle e le parole di oggi, con «giornata» al posto di «uscita» (Da dimenticare, Così così, Buona, Bella giornata, Indimenticabile). Toccare di nuovo la stessa stella toglie il voto.
- «Scritte»: oggi c'è solo Normale / Più grande (`stores/theme.js`). Servono tre misure: 17, 20 e 24 px.
- «Da solo» nei colori segue `prefers-color-scheme`.
- Le schermate mostrano uno stato alla volta. Gli altri stati di oggi (caricamento, errore, vuoto, senza rete, invio in corso) restano tutti: seguire `M1`–`M6`.
- Le scorciatoie di oggi restano come aggiunta, mai come unico modo: tenere premuto o scorrere per annullare con Fishy, tirare giù per aggiornare, trascinare per ordinare i posti, scorrere le storie.
- Le spiegazioni dei campi (`FieldInfo.vue`) restano: in `B11` sono raccolte in «Che cosa vogliono dire?».
- Nei particolari del pesce restano anche «Quanto ha lottato?» (`fightMinutes`) e la direzione del lancio.
- Il testo legale, i nomi delle leggi e le regole FIPSAS non si riscrivono: si mostra il testo di oggi. Tra parentesi quadre nei disegni c'è solo il posto dove va.
- «Tenuti» sono i racconti salvati. Il «Mi piace» diventa un cuore, le reazioni alle risposte sono le 5 di oggi con la parola accanto.
- Il codice QR in `H14` è un disegno di esempio.
- **Fishy è il pesce robot ovunque**: `../vue-starter/Fishy.vue`, animazioni, logo, favicon e icone PWA (`../assets/`). Il pesce vecchio con il galleggiante sparisce nella fase 1.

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

### Quando le scritte sono grandi

Nessuna parola si spezza mai a metà. Se in una riga non c'è spazio, la parola a destra (stato, numero, bottone) scende sotto il testo. Le tabelle diventano righe con il nome accanto al numero: «Vento 11, da NO», «Pioggia 5%». `controllo.py` lo misura alla voce SPEZZATI: deve essere vuota a 390, 360 e 320 px nelle tre misure di testo.

### Parole del mare e del vento

Una sola scala in tutta l'app. Il numero resta sempre accanto alla parola.

| Onde | Parola |
|---|---|
| fino a 10 cm | Piatto |
| fino a 50 cm | Poco mosso |
| fino a 1,25 m | Mosso |
| fino a 2,5 m | Molto mosso |
| oltre | Agitato |

Sono le soglie già usate da `waveHeightToSeaState` in `SessionForm.vue`: spostarla in un file comune e usarla anche in Casa e meteo.

| Velocità media | Parola | Gradi Beaufort |
|---|---|---|
| sotto 12 km/h | Vento leggero | 0–2 |
| 12–28 km/h | Vento medio | 3–4 |
| 29–49 km/h | Molto vento | 5–6 |
| da 50 km/h | Vento forte | 7 e oltre |

In Casa «poco vento» vale come «vento leggero». Fishy e l'avviso di sicurezza usano le stesse parole. L'avviso «meglio restare a terra» compare da 29 km/h di vento, da 50 km/h di raffiche, oppure con mare molto mosso o agitato. Quando l'avviso vale, Fishy in Casa non invita a pescare: dice «Mauro, oggi il mare è agitato. Meglio restare a terra.» (`A15`; con il vento: «oggi c'è molto vento»). «Inizia a pescare» resta. Mai «calmo» se il mare non è piatto. Onde sotto il metro in centimetri, da un metro in su in metri. Se il dato manca si dice che manca, non si scrive «Piatto».
