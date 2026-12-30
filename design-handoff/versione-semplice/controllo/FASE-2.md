# Controllo della fase 2, Casa e meteo

Branch `claude/versione-semplice-fase1b` (`46ce9b0`, `652831d`), 30 dicembre 2026. **Esito: la fase 2 non è ancora finita.** Casa e «Che tempo fa» sono vicine ai disegni. Restano cinque difetti e undici schermate (A4–A14) da rifare come nei disegni. Immagine: `confronto-fase-2.png`.

## A posto

- Base giusta, due soli commit nuovi, 271 test, build ok.
- I 4 ritocchi di `FASE-1c.md` sono fatti.
- `controllo.py` su 35 pagine nei 4 modi (140 foto) e su 13 pagine a 360 e 320 px: COPERTI, TAGLIATI e parola doppia vuoti.
- Provati con tocchi veri: «Dillo a Fishy» ascolta subito, cambio posto e mare intero, «Questo è un mio posto», ordine dei posti, storia dei venti, un vento della rosa, 15 giorni e un giorno, «Indietro», «Vedi tutto», senza rete.
- `parita.py` ora confronta la pagina vecchia con la somma delle nuove: 40 nomi non trovati, tutti cambi di nome o numeri spostati nel meteo. L'unica funzione persa è la numero 2 qui sotto, che il confronto dei nomi non può vedere.

## Difetti, da correggere per primi

| | Dove | Difetto | Causa e correzione |
|---|---|---|---|
| 1 | Casa | **Con mare agitato e vento a 55 km/h Fishy dice «Il mare è agitato. Andiamo a pescare?»**, e sotto c'è «meglio restare a terra» | `hello` in `HomeView.vue` guarda solo le onde. Usare `stayAshore`: quando dice di restare a terra Fishy non invita. Testo e aspetto in `A15`. Un solo avviso in Casa: quello di Fishy, oppure il riquadro rosso di oggi se c'è una giornata in corso (`A2`) |
| 2 | `/meteo/pesci` | **«Il dettaglio ora per ora non è disponibile» e «Nessuna finestra oggi», sempre**, mentre `/meteo` dice dalle 16 alle 18 | In `FishActivitySheet.vue` il caricamento parte solo da `watch(modelValue)`, che nella pagina non cambia mai. Caricare anche quando `page` è vero. Mostrare tutti e cinque i motivi con il loro testo: oggi `visibleFactors` ne tiene tre e la nota parla di cinque |
| 3 | Casa, dalle 12 alle 18 | «Buon pomeriggio, Mauro» va su tre righe e la barca copre la data. Con scritte da 24 px anche «Io» scende sul mare | `HomeHero.vue`: saluto a 26 px (1,53rem). Il disegno sta sotto le scritte, mai dietro: se il testo è più alto cresce la testata. «Avvisi» e «Io» restano a destra. Dalle 22 alle 5 «Buonasera», non «Buonanotte» |
| 4 | Casa sul computer | Sole e barca tagliati, saluto sopra la barca, Avvisi e Io doppi | `HomeHero.vue`: `slice` su una testata larga taglia il disegno, e `.hh-act { display: flex }` vince su `md:hidden` |
| 5 | Meteo | «Onde di 300 cm»; nell'avviso maiuscole a metà frase | Da 1 metro in su scrivere «3 metri», «1,2 metri». Avviso: «Vento forte a 55 km/h, raffiche a 75 km/h, mare agitato: meglio restare a terra o scegliere un posto riparato.» |

## Pagine da rifare come nei disegni

Oggi contengono i pezzi vecchi dentro la pagina nuova. Le funzioni ci sono; aspetto, parole e ordine no.

| Disegno | Pagina | Cosa non torna |
|---|---|---|
| `A4` | `/meteo/giorno/:date` | Titolo con la data, non «Domani». «Giorno prima» e «Giorno dopo» ripetuti e impilati. Pagina lunghissima: i numeri in più vanno in fondo, sotto «Tutti i numeri» |
| `A5` | `/posti` | Schede, non elenco. «Le mie località», «Modifica elenco» invece di «Aggiungi un posto», «Cambia ordine o togli» |
| `A6` | Cambia posto | Due icone senza parola accanto al campo. Serve «Scegli sulla mappa» scritto |
| `A7` | `/meteo/mare` | Riquadri con sigle («da NO», «periodo 4 s»). Prima la frase e il grafico, poi l'elenco |
| `A8` | `/meteo/vento` | Rosa con lettere da 9 px, non toccabili bene. Dentro ci sono anche pressione, umidità e pioggia: vanno in `A9` |
| `A9` | `/meteo/numeri` | Titolo «Colpo d'occhio per la pesca», pressione due volte |
| `A10` | `/meteo/giorni` | Righe con sigle e icone senza parola, «Oggi 29», «Mer 30» |
| `A11` | `/meteo/ore` | Si vedono 3 ore, le altre solo scorrendo di lato: contro la regola 5. Elenco e «Mostra le altre ore» |
| `A12` | `/meteo/pesci` | Vedi difetto 2. Riquadri, icone, motivi con testo |
| `A13`, `A14` | Ordine dei posti, storia dei venti | Aspetto vecchio. Le funzioni vanno bene |

Più piccole: in `/meteo` «9°» va in Fraunces 800; le cinque ore devono stare senza scorrere (oggi 377 px in 352); «dalle 16 alle 18» senza «:00»; «marea che sale» accanto alle onde quando il dato c'è (`factorDetail('tide')` lo calcola già); «Casa» accesa in basso anche in meteo, posti e dove ho pescato; nel menu «Che tempo fa» al posto di «Meteo e mare»; via gli import non usati in `WeatherPage.vue`.

I bottoni senza parola di `/dove-ho-pescato` si sistemano nella fase 4 (`E6`).
