# Controllo della fase 1, terzo giro

Branch `claude/versione-semplice-fase1b` (`9b9baac`), 30 dicembre 2026. **Esito: la fase 1 è a posto, si può passare alla fase 2.** Prima servono quattro piccoli ritocchi, in un commit separato.

## Verificato

- Base `origin/master` `0267441`, nessun commit di master manca. Un solo commit nuovo, nessun resto della fase 2. 262 test, build ok.
- 100 pagine (25 per Sole, Sera, scritte da 20 e da 24 px): COPERTI, TAGLIATI e parola doppia vuoti, nessuna pagina scorre di lato, nessun errore.
- 15 pagine anche a 360 e 320 px: niente coperto, tagliato o fuori dallo schermo.
- Toccati davvero: «Condividi» apre la sua finestra, «Modifica» apre la modifica.
- Tutte e 9 le correzioni di `FASE-1b.md` sono fatte.
- Funzioni: `parita.py` confronta bottoni, collegamenti e campi con master in 34 pagine, telefono e computer. `/seller` non è confrontata: con i dati finti resta vuota anche in master.

## Quattro ritocchi prima della fase 2

| | Dove | Cosa manca | Causa |
|---|---|---|---|
| 1 | `/post/:id`, telefono | Non c'è più Fishy, che in master c'era. La barra in basso si vede, quindi serve anche Fishy | `PostDetailView.vue` usa `PageHeader compact`, che non lo mostra. Usare l'intestazione normale |
| 2 | Computer, 13 pagine (meteo, giorno, numeri, specie, classifica, chat, amici, gruppi, profilo, bacheca, avvisi, gare, profilo di un altro) | «Indietro» non c'è più | `PageHeader.vue`: da 768 px `.ph-row1 { display: none }`. Nascondere solo Fishy e «Menu», non «Indietro» |
| 3 | `/session/:id`, telefono | «Indietro», Fishy, «Condividi», «Modifica» toccano i bordi dello schermo | `.pg-top` e `.pg-acts` in `main.css` senza margine laterale: 16 px come il resto |
| 4 | Intestazioni, telefono | Bottoni a 2 px dal bordo in alto (meteo, numeri, mercatino, chat); in `/feed` una striscia chiara di 8 px sopra la fascia | Il margine negativo di `PageHeader` non corrisponde allo spazio di `main` in `App.vue`. La fascia parte da 0, i bottoni a 16 px più `env(safe-area-inset-top)` |

## Non bloccano, da fare nella loro fase

- Icone ancora senza parola: stella e posizione nel meteo (fase 2), filtro in `/feed` (fase 5).
- `index.html` ha `maximum-scale=1.0`, che impedisce di ingrandire con le dita. C'era già. Toglierlo: serve a chi vede poco.
