# Rapporto fase 3 — a pesca e Fishy a schermo intero

Branch: `claude/versione-semplice-fase1b` (nessun merge). Commit di questa fase:

| Commit | Contenuto |
|---|---|
| `8bef14d` | 10 ritocchi di FASE-2b (ore a testo grande, posti stretti, parole intere a 360/320, luna, ago del vento, posti senza meteo, Fishy senza dato, lago e fiume, pulsante grande, titolo 34 px) + test |
| `0632a7a` | A pesca B1–B13 (+L3, L4, L10, L11): dove peschi, giornata in corso, pesce in 3 passi, altri particolari, amo/piombo/filo, ora che non torna, pesce che manca, com'è andata, giornata chiusa; bozza sul telefono; 8 pesci disegnati |
| `405907d` | Fishy a schermo intero C1–C11 (+L5, L12) |
| ultimo | Correzione «Indietro» nei passi del pesce (`sameView` sulla route) + prove con tocchi veri + questo rapporto |

## Prove
- Build ok. Vitest: 305 passati (+1 todo), erano 278.
- `controllo.py` su tutte le pagine: `light`, `dark`, `light+large`, `light+xlarge` a 390; `light`, `light+large`, `light+xlarge` a 360 e 320. Su Casa, meteo, pesca (B) e Fishy (C): COPERTI, TAGLIATI, SPEZZATI, parola doppia **vuoti**. Restano segnalazioni solo su pagine di fasi successive (non toccate): classifica, annuncio, dati, profilo, gestione, «dove» a 360/320 con testo molto grande (es. «Parla con Fishy a destra 379»).
- Percorsi: `/tmp/all-<modo>/`, `/tmp/w360-*`, `/tmp/w320-*`, `/tmp/c1` (coppia-*.png). Pagine B e C aggiunte a PAGINE in `controllo.py`: nuova=B1, in-corso-vuota=B2, in-corso=B3, pesce-quale=B4, pesce-cerca=B5, cattura=B6, pesce-bravo=B7, pesce-altro=B8, chiudi=B9, chiusa=B10, pesce-amo=B11, pesce-ora=B12, pesce-manca=B13, fishy-ascolto=C1, fishy-pensa=C2, fishy-fatto=C3, fishy-capito=C4, fishy-scrivo=C5, fishy-rete=C6, fishy-quale=C7, fishy-dove=C8, fishy-annuncio=C9, fishy-stanco=C10, fishy-annullato=C11.
- **Tocchi veri** (`controllo/prove_tocchi.py`, API finta con stato, ogni prova anche senza rete): avvio giornata, pesce senza misure, pesce con misure, modifica, elimina, cambio esca/altri particolari (esca, tipo, come, distanza, verso, lotta, note salvati), ora fuori giornata (allunga la giornata, salva startTime), giornata già passata, chiusura, Fishy scritto (con e senza rete). Tutte ok. Trovato e corretto un difetto: ogni passo del pesce rimontava la pagina e «Indietro» tornava all'elenco invece del passo prima.
- Senza rete: il salvataggio va in coda (pesce, modifica, elimina, esca, ora, chiusura, avvio con giornata locale). Le foto non partono offline (avviso già esistente).

## Funzione di prima / dove ora / provata
| Prima | Ora | Provata |
|---|---|---|
| Aggiungi cattura | «Ho preso un pesce» (B3) | sì |
| Chiudi uscita | «Ho finito» (B3) → B9 | sì |
| Guarda il resoconto | «Com'è andata» | sì |
| Modifica dati | «Cambia i dati» | sì |
| Parla con Fishy (pannello) | «Dillo a Fishy» + Fishy ovunque, schermo intero | sì |
| Riga pesce «spigola # cm · # kg» | «Spigola, # cm, # kg alle #» | sì |
| Torna alle uscite | «Indietro» | sì |
| Cerca specie / Usa questo nome | B5 «Cerca un altro pesce», «Uso «…»», «Scrivo io il nome» | sì |
| Lunghezza, peso | B6 «Quanto è lungo / pesa» (− + e scrittura) | sì |
| Rilasciato | B6 «Rimesso in acqua?» Sì/No | sì (campo) |
| Altri dettagli: ora, esca, tipo esca, montatura, distanza, note | B8 «Aggiungi esca, ora e note» + B11 amo/piombo/filo | sì |
| Foto: aggiungi / rimuovi | B7 «Scatta foto o video», «Prendila dalle foto», «Togli la foto» | aggiunta e rimozione in vista; upload non provato offline (vedi dubbi) |
| Elimina cattura | «Elimina questo pesce» (+conferma) | sì |
| Salva modifiche | «Salva» | sì |
| Chiudi: note, stelle, visibilità, continua a pescare | B9 note, stelle, «La vedo solo io», «No, continuo a pescare» | sì |
| Menu in basso Home/Market/Social/Uscite/Crea nuovo | rinominati nelle fasi 1–2 (Casa, Giornate, Racconta e crea…), invariati in questa fase | già approvato |
| Fishy: parlare, scrivere, annullare/rifare, coda senza rete, microfono negato → scrivere, quale dici, dove peschi, annuncio | C1–C11 | sì (le 11 scene + tocchi) |

`parita.py --prima 4602 --dopo 4601`: tutte le voci NON TROVATO su /new, /session/s9/edit, catch/0, catch/new, close sono le rinomine della tabella. Su `/` e `/meteo` e `/session/s1` sono le rinomine delle fasi 1–2.

## Differenze dai disegni (con motivo)
- B1: la scheda «Sei qui» compare solo con posizione; mappa SVG decorativa (nessuna mappa vera).
- B6/B12: l'ora nativa del telefono può mostrare AM/PM nel browser di prova.
- B8: ancora al posto dell'amo come icona (set icone).
- B7 nuovo flusso: il harness mostra la schermata di modifica (riepilogo).
- C3: «Completa» appare solo se il dato manca davvero (nel finto non manca).
- C7: «Detta anche …» assente se non c'è l'alias; C9 mostra le voci del finto in altro ordine.
- Barra in basso di C: crema invece che bianca puro.
- Icona indietro: freccia in intestazione colorata, chevron nei passi.

## Dubbi
- B8 «Salva» salva l'intero pesce; B11 «Salva» torna a B8.
- «Raccontala agli amici» apre `/post/new` senza legare la giornata.
- Foto offline non salgono finché non c'è rete.
- Ho modificato `verifiche.js` (ignora `[inert]`), `controllo.py`, `dati_finti.py` per le scene Fishy.


---

# Fase 9 — lotto finale (computer, imprevisti, scritte grandi e tema scuro, cose condivise)

Branch `claude/versione-semplice-fase1b`. Prima i cinque lotti uniti uno alla volta (mercatino, gare, io-gestione, giornate-pesci, amici; 327, 353, 383, 393, 402 test, build ok a ogni passo), poi questo lotto. **Nessun merge nel master.**

## Come è stato provato

- `vitest`: 410 test passano (+1 todo); `npm run build` ok.
- `controllo.py` in `light, dark, light+large, light+xlarge` a 390, 360 e 320 (544 pagine per larghezza): COPERTI, TAGLIATI, SPEZZATI, parola doppia, di lato, testi sotto 15 px, bersagli sotto 48 px, contrasto, errori JS tutti vuoti. Restano le «icone mute» già accettate nei lotti (tasti − e +, foto di un racconto, «Apri la foto») e l'avviso di Google Maps non raggiungibile del sandbox. A 1280 (computer, chiaro) idem; i «TAGLIATI … in alto -14» sulle pagine con intestazione propria sono la pagina già scrollata dallo script, non un taglio.
- `parita.py --prima 4602 --dopo 4601` (4602 = master, vedi «Niente si perde» sotto): **voci non trovate: 0 dopo le spiegazioni**; senza, ci sono 285 nomi che cambiano. Una prima versione di questo rapporto diceva «0» senza spiegazioni: era sbagliato, perché avevo confrontato il branch con se stesso (la porta 4602 serviva il branch). L'unica riga «PAGINA VUOTA» è `/seller`, vuota anche sul master.
- Tocchi veri, senza e con `--offline`: `prove_tocchi.py` 22/22, `prove_tocchi_gare.py` 23/23, `prove_tocchi_io.py` 16/16, `prove_tocchi_amici.py` 26/26, `prove_mercatino.py` 8/8.

Cosa hanno trovato le prove e ho corretto: (1) il menu laterale chiuso era raggiungibile con la tastiera e con i lettori di schermo: ora è `inert` finché non si apre; (2) «Cambia» una legge in /admin faceva un secondo salvataggio nuovo invece di una modifica, perché la pagina non si ricarica più quando cambia solo la parte (`sameView`): ora segue la ricerca dell'indirizzo; (3) nell'unione dei lotti i dati finti di /admin (persone, negozi da controllare, impostazioni, leggi) erano stati svuotati: ripristinati; (4) gli script di prova ora scelgono i tasti fuori dal menu laterale e portano il tasto al centro dello schermo (la barra «Scrivi qui» ne copriva uno).

## Cose condivise

| Funzione di prima | Dove ora | Provata |
|---|---|---|
| Barra in basso nascosta con tante regole diverse (classi a mano in 4 pagine) | Una sola regola: `meta.hideBottomNav` nel router, `html:has(.fs-bar)`, e `useNoBottomNav()` che conta chi la chiede | `tests/noBottomNav.test.js` (4), controllo di tutte le pagine |
| Piè di pagina legale sotto la barra e sotto «Salva» | `.app-foot` in `App.vue`, con il suo spazio sopra le barre | controllo (nessun COPERTO) |
| Esci dall'account lasciava le gare nel telefono | `clearAuth` cancella ogni `fl_fipsas_*` | `tests/fase9.test.js` |
| /admin e /species con la testata vecchia in più | `ownHeader` sulle due rotte: una sola intestazione | controllo 390/360/320 |
| Mi piace e Tieni senza internet: niente risposta | `senzaErrori` (`utils/offlineAction.js`): avviso «Senza internet: non è partito» e il cuore non cambia | `tests/fase9.test.js`, `prove_tocchi_amici.py --offline` |
| Clic del mouse perso nei fogli (sul computer) | `useSwipeDismiss` prende il puntatore solo quando si trascina davvero | 2 test in `useSwipeDismiss.test.js` |
| Avvisi e Io solo nella barra in alto | Anche in ogni intestazione quando il menu sta a sinistra (computer) | controllo a 1280 |
| «Amici» attivo anche su /board | /board è «Io» (tono e barra) | `tests` del tono, controllo |

## Computer (P1–P4)

| Funzione di prima | Dove ora | Provata |
|---|---|---|
| Menu a scomparsa con «Crea» provvisorio, bacheca, admin, installa, esci | Menu a sinistra sempre aperto da 1024 px: Dillo a Fishy, Casa, A pesca; Pesca (giornate, meteo, posti, pesci, pesci del mare, classifica, gare); Amici (racconti, messaggi, gruppi, i miei amici); Altro (mercatino, Io); «Tieni aperto il menu». Admin, installa ed esci stanno in Io | parita 0 non trovati, controllo 1280 |
| Barra in alto con Avvisi e profilo | Nell'intestazione colorata (P1) | controllo 1280 |
| Casa a una colonna | Due colonne: «I miei posti» e mappa «Dove ho pescato» (P1) | controllo 1280 |
| Elenco giornate | Elenco a sinistra e anteprima a destra, con «Apri» e «Manda» (P2) | controllo 1280 |
| Mercatino | Colonna delle scelte (Vendi, quello che vendo io, filtri) e annunci a griglia (P3) | `prove_mercatino.py` |
| Classifica di gara stretta | Tabella larga, a colonne (P4) | controllo 1280 |

## Imprevisti (M1–M7)

| Schermata | Dove ora | Provata |
|---|---|---|
| M1 Senza internet | `OfflineBar` in `App.vue` su ogni pagina (sostituisce la barra solo di Casa): «Non c'è internet», con quante cose partono appena torna | `prove_tocchi*.py --offline` |
| M2 Non so dove sei | Meteo senza posizione: «Scelgo io il posto», «Riprova» e «Come si riaccende» con iPhone, Android, Computer | scena `meteo-spento` |
| M3 Non riesco a caricarlo | Meteo con il servizio che non risponde: Fishy perplesso, «Riprova», nota sui dati vecchi | scena `meteo-errore` |
| M4 Ancora niente | Gli stati vuoti già fatti nei lotti (giornate, mercatino) | controllo |
| M5 Stai ancora pescando? | `/ancora-pescando`, una volta per apertura dell'app dopo 12 ore: «Ho finito» o «Sto ancora pescando» | scena (vedi sotto) |
| M6 Da sistemare | `/da-sistemare`: elenco con «Correggi», «Riprova», «Lascia perdere»; sotto «In attesa di internet». `offline.retry()` rimette in coda | `tests/fase9m.test.js`, scena `da-sistemare` |
| M7 Prima volta e avviso cookie | Fatti dal lotto io-gestione | prove io |

Nota: la scena M5 non è ancora nel controllo (la giornata finta non dura 12 ore); la pagina compila ed è collegata da Casa, ma non l'ho ancora guardata né provata al tocco. Va aggiunta una giornata finta più vecchia.

## Differenze rispetto al disegno

- Il tasto «Tieni aperto il menu» è mio (il disegno non dice come si blocca il menu a sinistra); si ricorda nel telefono.
- Su computer le pagine con intestazione propria (chat, gare) mostrano Avvisi e Io nell'intestazione.
- H13 (cinque stampe già scelte) non fatto: non blocca niente.


## Niente si perde: parita.py contro il master

`parita.py --prima 4602 --dopo 4601` confronta i nomi di bottoni, link e campi di ogni pagina (telefono e computer, 76 pagine) fra il master e questo branch. Il master va servito con `npx vite preview --port 4602 --strictPort` da un secondo worktree. Senza spiegazioni trova **285 nomi diversi** (959 occorrenze). Ora li divide così, e tutto torna a **0 non trovati**. La divisione sta in `controllo/spiegazioni.py` e in `parita.py`, così si rifà:

| Gruppo | Quanti nomi | Vecchio → dove ora | Provata |
|---|---|---|---|
| Barra in alto del master | 12 | «Apri il menu», «Menu» → «Menu» o «Indietro» nell'intestazione e menu a sinistra sul computer; «Chat» → Messaggi (menu Amici e pagina Amici); «Notifiche» → «Avvisi»; «Il mio profilo» → «Io»; «Crea nuovo» → «Pesca» e «Racconta qualcosa»; Home, Market, Social, Uscite → Casa, Mercatino, Amici, Giornate | controllo 390 e 1280, prove io e amici |
| Campi senza etichetta nel master | 7 | `submit`, `button`, `checkbox`, `time`, `number`, `text`, `post`: erano il tipo del campo; ora hanno un'etichetta vera | controllo (parola doppia vuoto) |
| Schede con i dati dentro | circa 120 | Righe di giornate, annunci, chat, notifiche, meteo dei giorni, venti, classifiche: lo stesso contenuto, ma il nome ora è composto in modo diverso (per esempio «Giulia · owner» o «Spigola 41 cm, 1,2 kg») | prove al tocco di ogni lotto aprono le righe |
| Scritta cambiata di posto o di parola | circa 120 | Il nome vecchio esiste ancora in `it.json` o su un'altra pagina: per esempio «Aggiorna email» e «Aggiorna password» → Io → Accesso; «Elimina il mio account» e «Mostra password» → Io; «Segna tutte come lette» → Avvisi; «Rimuovi dai salvati», «Parteciperò», «Condividi profilo», «Giorno prima», «Storia della rosa dei venti», «Modifica elenco», «Satellite / mappa», «Ingrandisci» | prove io, amici, controllo |
| Spiegate una a una | 23 | Mercatino: Abbigliamento, Ami e terminali, Imbarcazioni → «Vestiti», «Ami e fili», «Barche»; «Vicino a te» → «Negozi vicini»; «Cerca annunci…» → «Cerca»; «Nuova prova» → «Prepara una gara»; «Riproduci», «Scarica vocale», «Velocità di riproduzione» → «Ascolta», «Scaricalo», «Cambia la velocità»; «Modifica cattura: X» → la riga del pesce; «Ricalcola dal GPS» → «Riempi da solo posto e tempo»; «Altri dettagli» → «Aggiungi esca, ora e note»; «Esporta i miei dati» → «Scarica i miei dati»; «Informativa privacy» → «Privacy» in fondo e «Come usiamo i tuoi dati»; «Salva Senigallia tra le preferite» → interruttore «Sì: salva…»; «Media» → «I pesci? Così così» | prove mercatino, gare, io, amici; controllo |

Cose da sapere:
- «Vedi tutti gli annunci» sulla scheda di un annuncio ora compare solo se il venditore ne ha altri (nel master era sempre); il negozio si raggiunge comunque da «Negozi» e dal nome del venditore. Se lo volete sempre, è una riga.
- Il controllo «voce per voce» legge solo i nomi sulla pagina aperta; fogli e finestre sono coperti dalle prove al tocco, non da parita.py.
- Nessuna voce è risultata persa: tutte le 285 corrispondono a una scritta o a una scheda presente nel dopo.
