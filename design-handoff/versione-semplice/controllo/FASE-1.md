# Controllo della fase 1

Branch `claude/versione-semplice-fase1` (`badf198`), 29 dicembre 2026. 25 pagine a 390 px in Sole e in Sera, 8 anche con le scritte da 24 px, confrontate con il master `0267441` e con i disegni. Dati finti, Google Maps assente.

## Va bene

Colori Sole e Sera, Fraunces e Nunito, barra in basso, «Pesca» che apre la pagina nuova o la giornata in corso, un tocco su Fishy e ascolta, tre misure di scritte, menu «Racconta e crea» provvisorio, nessuno scorrimento di lato, nessun testo sotto 15 px (solo le iniziali negli avatar della pagina Amici, 12 px).

## 0. Bloccante: base sbagliata

Il branch parte da `97fa792` (v1.99.0) di una **storia vecchia**: quella di `origin/master` è stata riscritta e l'antenato comune è la v1.1.0. Mancano le PR da **#198 a #205**:

| PR | Cosa si perde |
|---|---|
| #198 | Tocco su ore e riquadri: apre la pagina di dettaglio meteo |
| #199 | Correzioni QA: contrasto, traduzioni, errore 429, avviso cookie, Fishy, testo grande |
| #200, #201 | Pulsante Storia visibile, rosa a 16 direzioni |
| #202–#205 | Scheda «Vicino a te» con i negozi (`NearbyShops.vue`, `fishingShops.js`) e i suoi errori |

Test: 243 nel branch, 262 nel master. Portando il commit su `origin/master` ci sono **42 file in conflitto**: nei conflitti si parte sempre dalla versione di master e si riapplicano colori e misure.

## Da correggere prima della fase 2

1. **Fishy robot.** `Fishy.vue` e `FishyAnimated.vue` disegnano ancora il pesce vecchio. Il robot è in `../../vue-starter/Fishy.vue` (stessi stati; adattare i nomi `expression`: rest, listen, think, happy, confused, offline, limit). Anche le animazioni, `FishLogo.vue`, favicon e icone PWA (`../../assets/`).
2. **Fishy è l'ultimo a destra.** Oggi ha campanella, messaggi o «Io» dopo di sé. Il fumetto «Parla con Fishy» copre ricerca, schede e testi: toglierlo, la parola è già sul bottone.
3. **Intestazione (`PageHeader.vue`, `AppTopbar.vue`).** «Indietro» è solo una freccia in 18 pagine su 25. Prima riga: «Indietro» o «Menu» con la parola a sinistra, Fishy a destra. Seconda riga: titolo intero (oggi «Meteo e m…») e le altre icone. Colore della sezione e onda come nei disegni.
4. **«Pesca» spunta sopra il bottone fisso** in `/new` e `/session/:id`: dove c'è un'azione fissa in basso la barra va nascosta.
5. **Scritte da 24 px.** In Casa le ore si toccano e «PRESSIONE» è tagliata; i numeri rossi coprono Messaggi e Avvisi; la barra in basso non cresce; in `/session/:id` 38 testi restano piccoli perché sono in px. Usare rem ovunque.
6. **Contrasto.** Bianco su giallo (`#f2a900`) è 2:1: «Riprendi», «Usato», podio della Classifica. Sul giallo la scritta è bruna `#2b1d14` (8:1). In Sera: «Nuovo» 2,9 e «foto salvate» 3,0.
7. **Bottoni sotto 48 px** nei componenti di base: filtri a pillola 32, schede 36, `btn-sm` 36, bottoni con sola icona 38–44, interruttori.
8. **Icone senza parola** nei componenti di base: dove manca lo spazio, parola sotto l'icona come nella barra.
9. **Numeri piccoli in Fraunces.** `.fl-mono` ora è Fraunces anche a 15 px (ore, date, coordinate). Fraunces solo da 22 px in su; sotto, Nunito con cifre allineate. La regola 4 del LEGGIMI era poco chiara: è stata corretta.

Restano alle fasi successive: titoli e parole delle pagine, maiuscole spaziate, righelli e onde decorative, struttura delle pagine.

## Il dubbio su «Da solo»

Va bene in fase 8. Senza una scelta salvata l'app segue già il telefono: non cambiare questo comportamento.

## Come rifare il controllo

`controllo.py` fotografa l'app con dati finti e crea le coppie disegno e app. Istruzioni in testa al file.
