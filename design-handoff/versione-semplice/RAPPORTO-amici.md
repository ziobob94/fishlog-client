# Rapporto — lotto 2 «Amici» (fase 5, F1–F21, più la testata del profilo I8)

Branch `claude/versione-semplice-lotto-amici`, partito da `claude/versione-semplice-fase1b` al commit 646a9d4. Nessun merge.
Il rapporto si chiama `RAPPORTO-amici.md` (come chiede PROSSIMO.md: `RAPPORTO-<nome>.md`) perché `RAPPORTO.md` della fase 3 è già sul branch.

## Cosa c'è

| Schermata | Pagina | Come si arriva |
|---|---|---|
| F1 Amici | `FeedView` | `/feed` |
| F13 Cerca tra i racconti | `FeedView` | `/feed?cerca=1` (così «Indietro» la chiude) |
| F14 Che cosa vuoi fare? | `PostCard` (foglio) | «Altro» su un racconto |
| F2 Cosa vuoi raccontare? | `PostComposeView` | `/post/new` senza `type` |
| F3 Il tuo racconto | `PostComposeView` + `PostForm` | `/post/new?type=post` |
| F11 A pesca insieme | `PostComposeView` + `PostForm` | `/post/new?type=event` |
| F4 Le risposte | `PostDetailView`, `CommentItem` | `/post/:id` (racconto) |
| F15 Chi viene | `PostDetailView` | `/post/:id` (uscita insieme) |
| F5 Storia di un altro | `StoryViewerView` | `/stories/:id` |
| F16 La tua storia | `StoryViewerView` | `/stories/<mio id>` |
| F6 La tua storia (nuova) | `StoryComposerView`, `StorySticker` | `/story/new` |
| F7 Messaggi | `ChatView` | `/chat` |
| F8 Una chat | `ChatView`, `ChatThread`, `AudioMessage` | `/chat/:id` |
| F17 Il tuo messaggio | `ChatThread` (foglio) | tocco su un mio messaggio |
| F9 I miei amici | `FriendsView` | `/friends` |
| F10 Gruppi / F18 Un gruppo / F19 Nuovo gruppo | `GroupsView` | `/groups`, `?gruppo=ID`, `?nuovo=1`, `?modifica=ID` |
| F20 Nuova chat di gruppo | `NewGroupView` | `/chat/group/new` |
| F21 Gestisci la chat | `GroupChatView` | `/chat/group/:id` |
| F12 Profilo di un amico | `UserProfileView` | `/users/:id` |
| I8 Il mio profilo | `MyBoardView`, `ProfileHeader`, `PostGrid` | `/board` |

Nuovi file: `src/utils/amici.js`, `src/composables/useNoBottomNav.js`, `src/components/amici/AmPerson.vue`, `src/assets/amici-simple.css` (classi `am-*`), gruppo `amici` in `it.json` (aggiunto dopo `stories`, il resto del file non è stato toccato né riordinato), `tests/amici.test.js`, `tests/noBottomNav.test.js`.
Strumenti: `controllo/dati_amici.py` (dati finti), `controllo/prove_tocchi_amici.py` (25 prove con tocchi veri), PAGINE nuove in `controllo.py`, `verifiche.js` (COPERTI ignora ciò che sta fuori da un foglio aperto), le coppie in `controllo/lotto-amici/`.

## Controlli

- **Test**: 314 passati, 1 todo (erano 305; +9 nuovi). **Build**: ok.
- **controllo.py**, 22 pagine × 4 modi (chiaro, scuro, chiaro+grande, chiaro+molto grande) × 390/360/320 px. COPERTI, TAGLIATI, SPEZZATI e parola doppia vuoti, nessuna scrolla di lato, nessun testo sotto 15 px, nessun tocco sotto 48 px, nessun errore in console. Voci rimaste:
  - «icone mute 1» su `racconto` e `profilo`: non sono icone, sono la miniatura/foto del racconto (immagine con `aria-label`, la foto è la parola). Il disegno ha la stessa miniatura senza testo.
  - `chat-luca` a «molto grande»: «Portami lì» risultava tagliato in alto. Era l'elenco dei messaggi scorso verso il fondo, ma ho comunque tolto la colonna unica dei 4 pulsanti (Foto/Voce/Posto/File) a «molto grande», ora sono 2 per riga, così l'elenco ha più spazio.
  - `profilo` a 320 px e «grande»: «giornate» si spezzava nel riquadro; sotto i 360 px a «grande» i tre numeri vanno in colonna.
- **Coppie** (`controllo/lotto-amici/coppia-light-*.png`, a sinistra il disegno, a destra l'app): le ho guardate tutte. Uguali a meno di:
  colore delle iniziali (vedi «Differenze»), foto/disegni dei pesci (i dati finti hanno immagini diverse), persone e testi dei dati finti, e `Fishy` che nelle pagine senza barra in basso (`/post/new`, `/story/new`) non compare perché lo decide il layout.
- **parita.py** `--prima 4602 --dopo 4601` su 13 pagine del lotto: tabella sotto. Nessuna funzione persa.
- **Prove con tocchi veri** (`prove_tocchi_amici.py`, tocchi di dito con `touchscreen.tap`, API finta che registra le chiamate): 25 su 25 ok.

## Un difetto vero trovato dalle prove

La barra di navigazione in basso copriva i pulsanti fissi «Crea il gruppo», «Crea la chat», «Scrivi una risposta/Manda» e «Mostra» (F13): con il dito non si poteva premerli. `controllo.py` non lo vedeva. Corretto senza toccare layout né router: le quattro pagine usano `useNoBottomNav`, che mette la classe `no-bottom-nav` su `<html>` (esiste già in `main.css`, la usa `SessionView`). Vedi anche «Per il lotto finale».

## Tabella «funzione di prima / dove ora / provata»

| Prima | Dove ora | Provata |
|---|---|---|
| Mi piace su un racconto | Pulsante cuori (`PostCard`, F1) | tocco: `POST /posts/:id/like` |
| Salva / togli dai salvati | «Tieni» / «Tenuto» | tocco: `POST /posts/:id/save` |
| Condividi | «Manda» (copia il testo / condivisione del telefono) | a vista |
| Altre azioni | «Altro» → foglio F14 | tocco |
| Cancella racconto (autore) | F14 «Cancella il racconto» con conferma; anche nella pagina del racconto | tocco: `DELETE /posts/:id` |
| Chiudi iscrizioni (autore) | F14 e pagina F15 «Chiudi le iscrizioni» | tocco: `PATCH /posts/:id/status` |
| Commenta / rispondi / mostra le risposte | Pagina F4 (da «N risposte») | tocco: `POST /posts/:id/comments` |
| Reazioni ai commenti, mi piace ai commenti, cancella commento | F4: Mi piace, Reagisci (5 reazioni con nome), Rispondi, Cancella | tocco reazione: `POST …/reactions` |
| Parteciperò / forse / non parteciperò, ospiti | F15 Vengo / Forse / No + «Quanti porti con te» | tocco: `POST /posts/:id/attendance` |
| Elenco partecipanti («mostra elenco») | F15 «Chi viene» | a vista |
| Risposte all'uscita | F15 «Risposte» + barra «Scrivi qui» | a vista |
| Uscita collegata (link, luogo, catture) | Riga «Apri la giornata» | a vista |
| Notifiche, Chat (icone in testata Amici) | Chat: riquadro «Messaggi» di F1. Avvisi: restano in «Avvisi» (Io) | a vista |
| Nuova storia (testata) | «Tu» col «+» nella fila storie | a vista |
| Cerca racconti: autore, hashtag, visibilità, date, vicino a me, mappa, raggio, ordine | F13 | tocco «Mostra» (ritorna a `/feed`) |
| Filtri Per te / Amici / Gruppi / Uscite / Salvati | Schede F1 | a vista |
| Tira per aggiornare, scorrimento infinito | invariati | a vista |
| Nuovo post/evento con interruttore | F2 sceglie; F3 / F11 | tocco: `POST /posts` (racconto, uscita) |
| Foto/video con anteprima, progresso, «Riprova» | F3/F11 («Togli», barra, «Riprova») | a vista |
| Uscita collegata + cattura in evidenza | F3 «Da quale giornata?» (foglio) + pesci | a vista |
| Chi lo vede: pubblico/gruppo/solo io + gruppo | F3/F11 Tutti / Un gruppo / Solo io + elenco | a vista |
| Luogo e mappa dell'evento | `LocationPicker` invariato (F11) | a vista |
| Storia: scatta, gira camera, dalla galleria, adesivi cattura/luogo/acqua, chi la vede, pubblica, riprova, elimina bozza | F6 | tocco: `POST /stories` |
| Storia: avanti/indietro, gesti, rispondi, mi piace, link all'uscita | F5 (gesti invariati, in più «Prima/Dopo») | tocco: Mi piace `POST /stories/:id/like` |
| Storia propria: visualizzazioni, elimina | F16 | tocco: `DELETE /stories/:id` |
| Messaggi: elenco, cerca, preferiti, gruppi, da leggere | F7 | a vista |
| Chat: invia, modifica, cancella per tutti, letto | F8 + F17 | tocco: `POST`, `PATCH`, `DELETE` messaggi |
| Chat: foto/video/file, posizione, vocale (registra, ascolta, velocità, scarica) | F8 «Foto o video / Voce / Posto / File», scheda vocale | a vista (microfono non provabile) |
| Preferito | «Metti tra i preferiti» | tocco: `PATCH /chat/:id/favorite` |
| Chat di gruppo: crea, rinomina, aggiungi, togli, esci | F20, F21 | tocco: `POST /chat/groups` (le altre a vista) |
| Amici: cerca, accetta, rifiuta, annulla, scrivi | F9 | tocco: accept/DELETE richiesta |
| Gruppi di pesca: crea, rinomina, descrizione, aggiungi per email, togli, cancella | F10/F18/F19 | tocco: crea, aggiungi, cancella |
| Profilo amico: aggiungi, annulla, accetta, rifiuta, rimuovi, uscite, catture, gruppi comuni, racconti | F12 | tocco: aggiungi, rimuovi |
| Il mio profilo: statistiche, modifica, condividi, storia, schede post/uscite/salvati, menù | I8 | a vista |

## Parita.py: «NON TROVATO», spiegati

Ogni voce è rinominata (il disegno cambia le parole) o spostata. Nessuna è una perdita.
- `mi piace / non mi piace più / salva / rimuovi dai salvati / condividi / altre azioni / commenta / rispondi / mostra risposte / vedi tutti i # commenti` (feed, /post, /users) → cuori, Tieni/Tenuto, Manda, Altro, «N risposte».
- `parteciperò / forse / non parteciperò / mostra elenco / scrivi una risposta…` → in F15 (`/post/p2`): Vengo, Forse, No, Chi viene, «Scrivi qui».
- `uscita collegata …` → «Apri la giornata».
- `notifiche`, `chat` (testata di /feed) → riquadro Messaggi in F1; gli avvisi sono in «Avvisi».
- `nuova storia` → «Tu» con «+».
- `/post/new`: `post / evento` → scelta in F2; `clicca per selezionare` → «Aggiungi»; select uscita → foglio «Quale giornata?»; `pubblico/gruppo/solo io` → Tutti / Un gruppo / Solo io; `pubblica` → «Pubblica» / «Invita».
- `/story/new`: `cattura / luogo / acqua e meteo / chiudi` → Il pesce / Il posto / Il mare / «Indietro»; `rifai` compare dopo aver scelto una foto.
- `/stories/…`: `invia risposta` → «Manda»; `‹ ›` → «Prima / Dopo»; `elimina storia`, `chiudi`, titolo → F16 «Cancella la storia», «Indietro».
- `/chat`: `tutte / da leggere / gruppi / cerca…` → chips e campo di F7 (cambiati i nomi con i numeri); `vai ai tuoi amici` → «Scrivi a qualcuno».
- `/chat/u2`: `aggiungi ai preferiti`, `registra vocale`, `riproduci`, `scarica vocale`, `velocità`, `scrivi un messaggio…`, `submit` → «Metti tra i preferiti», «Voce», «Ascolta», «Scaricalo», «Più veloce», «Scrivi a Luca», «Manda». «Google Maps non è configurato» era un avviso della mappa nel messaggio: ora la posizione è una scheda con nome e «Portami lì».
- `/friends`: `rifiuta`, `annulla richiesta`, `scrivi un messaggio` → «No, grazie», «Annulla», «Scrivi».
- `/groups`: aggiungi per email, modifica, elimina, membri → pagina del gruppo `/groups?gruppo=ID` (F18); la prova a tocchi lo apre.
- `/users/u2`: `# catture: apri la classifica`, `# uscite: apri l'elenco` → righe «I suoi pesci più grandi» / «Le sue giornate».
- `/board`: `menu`, `modifica profilo`, `condividi profilo`, `post`, `salvati`, `alba al molo` → «Altre cose del mio profilo», Cambia, Manda, Racconti, Tenuti; l'uscita insieme sta ora nella scheda «Uscite insieme».

## Differenze dai disegni (e perché)

- Colore delle iniziali: scelto da un valore fisso per persona, non dal disegno (non c'è dato per mapparlo).
- F13: la parte «uscite» (vicino a me, mappa, raggio, ordine) si vede solo sulla scheda «Uscite insieme». Il raggio è a passi preimpostati. L'hashtag si applica a invio o quando si esce dal campo.
- Commenti: «Cancella una mia risposta» del disegno è un «Cancella» su ogni mia risposta; le reazioni si aprono sotto la risposta. «Mi piace» sui commenti si tiene.
- F15: la mappa c'è solo con la chiave Google (`VITE_GOOGLE_MAPS_KEY`).
- F11: la descrizione è facoltativa; se vuota il server riceve il titolo come testo (il testo è obbligatorio lato server).
- F3: la riga «Da quale giornata?» esiste solo se hai giornate chiuse.
- F8: le spunte ✓ nelle righe non ci sono, c'è «letto» accanto all'ora.
- Fishy nelle pagine senza barra in basso: non lo decido io (layout).
- «I8» sta in `/board`; `ProfileView` (impostazioni) non è toccato: è del lotto «io».
- Il menù del profilo (`ProfileMenu`) resta com'è, dietro il pulsante «Altre cose del mio profilo».
- Offline: la finta rete tolta lascia le pagine in piedi, ma un «Mi piace» senza rete dà un errore non gestito nello store (`toggleLike`), come nella versione di prima.

## Per il lotto finale (non l'ho fatto: non è nel mio perimetro)

1. Nascondere la barra in basso in `/feed?cerca=1`, `/groups` (nuovo/modifica), `/post/:id`, `/chat/group/new` con `meta.hideBottomNav` o con la query; ora lo fanno le pagine con `useNoBottomNav` (da sostituire o lasciare).
2. Dare al router rotte esplicite per gli stati F2, F13, F18, F19 invece delle query.
3. `toneOf('/board')` deve dare `io` (ora lo prendo con `tone="io"` esplicito) e `/post/new`, `/story/new` potrebbero mostrare Fishy.
4. `/post/new` senza `type` ora apre la scelta F2 (il link di `CloseSessionView` arriva lì).
5. `toggleLike` / `toggleSave` / `toggleLike` storie nello store non gestiscono la rete assente.
