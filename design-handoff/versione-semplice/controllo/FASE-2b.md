# Controllo della fase 2, secondo giro

Branch `claude/versione-semplice-fase1b` (`ac0d0e1`, `33d62e2`), 30 dicembre 2026. **Esito: la fase 2 è approvata, si può passare alla fase 3.** Prima servono dieci ritocchi, in un commit separato. Immagine: `confronto-fase-2b.png`.

## Verificato

- Base giusta, due soli commit nuovi, 278 test, build ok.
- I 5 difetti di `FASE-2.md` sono corretti. A4–A14 seguono i disegni.
- Con mare agitato Fishy e avviso dicono la stessa cosa. Provati anche solo vento forte e solo raffiche.
- `controllo.py`: 37 pagine nei 4 modi, 14 pagine a 360 e 320 px, 8 in burrasca, 14 sul computer. COPERTI, TAGLIATI, parola doppia vuoti.
- Tocchi veri: «Perché?», «Come viene calcolata», 24 e 48 ore, 15 giorni, giorno prima e dopo, rosa e venti di mezzo, storia dei venti, «Tutti i numeri», ordine, togli e annulla, aggiungi un posto.
- `parita.py`: 122 nomi non trovati, tutti cambiati o spostati. Nessuna funzione persa.
- Differenze accettate, disegni aggiornati: niente mappa in `A5`, niente «Conviene aspettare venerdì» in `A4`.

## Ritocchi prima della fase 3

`controllo.py` ha una voce nuova, **SPEZZATI**: parole divise su due righe perché la colonna è troppo stretta. Prima non si vedeva.

| | Dove | Difetto | Correzione |
|---|---|---|---|
| 1 | `/meteo/ore`, scritte da 24 px | Il vento va una lettera per riga, «Pioggia» è tagliata | `.hs-row`: con le scritte grandi due righe, sopra ora, icona e gradi, sotto «Vento 11, da NO» e «Pioggia 5%». L'intestazione si nasconde |
| 2 | `/posti`, da 24 px; anche a 320 px con scritte normali | «Bagn-o Cora-llo» | Se non c'è spazio, lo stato del mare va sotto il testo, non a destra |
| 3 | Pagine del meteo e Casa a 360 e 320 px con scritte grandi | Parole spezzate: «pomeriggio», «Maestrale», «Domenica», «Classifica», «Tramontana» | Stessa regola: la parola a destra scende sotto, l'icona si rimpicciolisce o sparisce. SPEZZATI vuoto a 390, 360 e 320 px nelle tre misure |
| 4 | `/meteo`, scritte normali | La quinta ora finisce da sola sulla riga sotto | Cinque colonne uguali a 390 px. Con le scritte grandi, righe piene |
| 5 | `/meteo/numeri`, tema chiaro | La luna sembra al contrario: la parte illuminata è marrone, l'ombra è bianca | `MoonIcon.vue`: luce gialla su disco blu scuro, come in `A9`, nei due temi |
| 6 | `/meteo/vento` | L'ago rosso va verso SE mentre sono evidenziati NO e «Da dove viene» | L'ago punta da dove viene il vento, come in `A8` |
| 7 | `/posti`, se il meteo non risponde | «Carico meteo e mare…» per sempre | Quando `cardsStatus` è `error` o `offline`: «Meteo non disponibile» e «Riprova» |
| 8 | Casa, se il meteo non risponde o manca l'altezza delle onde | Fishy dice «Andiamo a pescare?» senza sapere com'è il mare | «Ciao Mauro! Adesso non so com'è il mare.» Se nel posto il mare non c'è (lago, fiume) può invitare |
| 9 | Casa e `/meteo` in un lago o fiume | Titolo «Mare: dato mancante» ogni giorno | Se `marine.available` è falso il titolo è il tempo: «Oggi sole e poco vento». Nel meteo la riga dice «Qui non ci sono dati sul mare» |
| 10 | Bottone principale e titoli | Più piccoli dei disegni | `.sx-btn-main`: 21 px e 68 px di altezza. `.ph-title`: 34 px, con 8 px sotto i bottoni |

## Per la fase 4 e la 8

- I bottoni senza parola di `/dove-ho-pescato` (`E6`) vanno nella fase 4.
- «Vedi tutto» apre ancora il menu con le parole vecchie (Statistiche, Specie, Bacheca): fase 8 (`I16`).
