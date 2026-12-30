# Controllo della fase 1 corretta

Branch `claude/versione-semplice-fase1b` (`3edbb95`), 29 dicembre 2026. 25 pagine a 390 px in Sole, Sera e con scritte da 20 e 24 px, più altre 10 pagine interne e il computer. Immagine: `confronto-fase-1b.png`.

## Risolto

- **Base giusta**: parte da `origin/master` `0267441`, nessun commit di master manca. «Vicino a te», rosa a 16 direzioni, dettaglio meteo e correzioni QA ci sono. 262 test, build ok.
- Nessun resto della fase 2 nei commit.
- Fishy robot (disegno, animazioni, favicon, icone), ultimo a destra, senza fumetto, un tocco e ascolta. Restano ascolto, invio, riuscito, errore, senza rete, numero in attesa.
- «Indietro» con la parola, titolo su una riga sua, colore di sezione e onda.
- «Pesca» non spunta più in `/new` e `/session/:id`.
- Contrasto e bottoni da 48 px: a posto in quasi tutte le pagine.

## Da correggere prima della fase 2

| | Dove | Difetto | Causa |
|---|---|---|---|
| 1 | `/session/:id` | **Fishy copre «Condividi» e «Modifica»: non si toccano più.** Scorrendo escono dallo schermo prima di liberarsi | `fishyFloat` fisso a destra sopra i `.hero-btn` di `SessionView.vue` |
| 2 | `/classifica`, `/chat` | Titolo accanto a Fishy, fuori dallo schermo; Fishy non è a destra | Vecchie regole `.page-header { display: flex }` in `LeaderboardView.vue:105` e `ChatView.vue:320`. Togliere anche quelle inutili in `GroupChatView`, `NewSessionView`, `EditSessionView`, `UserProfileView`, `ShopView`, `SellerView`, `SpeciesView`, dopo aver guardato la pagina |
| 3 | `/feed` | Testata tagliata in alto di 7 px (14 con scritte da 24) | Margine negativo di `PageHeader` ma la pagina non ha il bordo interno |
| 4 | `/meteo` | «Aggiorna» e sotto «Aggiorna meteo e mare» | L'etichetta automatica si aggiunge anche a chi ha già la parola |
| 5 | menu, accesso, registrazione, computer | Logo vecchio: pesce azzurro e colori di prima | `FishLogo.vue` ha cambiato solo il carattere |
| 6 | `/session/:id`, `/session/:id/edit`, `/market/:id` | Ancora la sola freccia, senza «Indietro» | Testate proprie della pagina |
| 7 | `/session/:id/edit` | «Termina uscita» tocca i bordi del bottone | Bottone troppo stretto |
| 8 | scritte da 24 px | Escono a destra: «Come vedere gli elenchi» (Mercatino), «Elimina» (Gruppi), titolo e bottone di Messaggi; «Torna alle uscite» tagliato in alto | Righe che non vanno a capo |
| 9 | `/session/:id/close`, `/profile/edit` | «Continua a pescare» e «Annulla» alti 36 px | Bottoni di solo testo |

Etichette troppo lunghe: la parola sotto l'icona deve essere corta. «Come vedere gli elenchi» → «Vista», «Usa la mia posizione» → «Qui», «Aggiorna meteo e mare» → «Aggiorna». L'etichetta completa resta in `aria-label`.

Restano alle fasi successive: titoli e parole delle pagine, maiuscole spaziate, struttura.

## Pronto per la fase 2 quando

`controllo.py --modi light,dark,light+large,light+xlarge` dà **COPERTI, TAGLIATI e parola doppia vuoti in tutte le pagine**. Lo strumento ora trova questi difetti da solo. «Cerca un luogo» con contrasto 1,14 è un falso allarme.
