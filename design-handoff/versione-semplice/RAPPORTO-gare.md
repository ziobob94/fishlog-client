# Rapporto lotto 4 «gare» (fase 7, H1–H15)

Branch `claude/versione-semplice-lotto-gare` (da `claude/versione-semplice-fase1b`, commit `646a9d4`). Nessun merge.
Nome file: `RAPPORTO-gare.md` (come da PROSSIMO.md), perché `RAPPORTO.md` è quello della fase 3.

## Esito dei controlli
- Build ok. Test: **331 passati** (base 305, +26: `gareFlusso.test.js`, `fipsasPesatura.test.js`, copertura chiavi i18n, testi FIPSAS invariati).
- `controllo.py`, 14 pagine gara, a 390 in 4 modi (chiaro, scuro, chiaro+large, chiaro+xlarge): COPERTI/TAGLIATI/SPEZZATI/parola doppia vuoti.
  A 360 e 320 (chiaro, large, xlarge): vuoti dopo i ritocchi CSS (carte e righe classifica a una colonna, avatar nascosti nelle righe strette, campo del contatore minimo 48 px, link in casella con scorrimento).
- «icone mute» 4: i tasti − e + dei contatori (pesata, regole), con aria-label; stesso precedente B6.
- `parita.py` contro master: 160 voci «NON TROVATO», tutte rinomine o spostamenti (vedi sotto).
- Prove con tocchi veri (`controllo/prove_tocchi_gare.py`, 23 scenari): tutte ok.
- Screenshot a 390 in `/mnt/project-files/fishlog-design/gare-lotto/` (coppia-*.png, rapporto.json).

## Funzione di prima / dove ora / provata
| Funzione di prima | Dove ora | Provata |
|---|---|---|
| Elenco prove, «Nuova prova» | H1 «Prepara una gara» (campo + bottone), riga con trofeo/bandiera, carta «Oggi si pesa» | crea |
| Dati prova, salva | Passo «Dati» (H7), «Salva» | dati |
| Duplica per la prova successiva | Hub, «Copia per la prossima prova» (solo organizzatore) | duplica |
| Regole + testi FIPSAS (penalità, pari, cappotto, assente) | Passo «Regole» (H8), testi invariati; blocco dopo sorteggio | regole, regole_sorteggiata |
| 7 regole da confermare | Stesse, in «Regole» | regole |
| Giudici | Passo «Giudici» (H9) | giudici, giudice_solo_legge |
| Contatori, società, squadre incomplete | Hub (tessere) e «Chi c'è» | persona, cerca |
| Ricerca concorrenti | «Chi c'è» | cerca |
| Aggiungi concorrente / CSV con anteprima | «Aggiungi persone» (H10), singolo e file CSV con conferma | aggiungi |
| Bloccato dopo sorteggio | Messaggio in «Aggiungi persone» | aggiungi_bloccato |
| Stato, elimina | Scheda persona (H11): carte-stato, «Togli dalla gara» (con conferma, nuova) | persona |
| Sorteggio, rifai, conflitti, settore tecnico, non pieno | Passo «Sorteggio» (H4) | sorteggio |
| Pesatura per settore, coda offline, chiudi/riapri, sola lettura | Passo «Pesatura» (H12) | pesata, pesata_offline, chiudi/riapri, riapri_senza_rete |
| Editor pesata: bonus auto/manuale, cappotto, annulla | H5 (contatori, anteprima punti) | pesata, bonus_a_mano, niente_pesci |
| Classifiche (4 + pieni), pari merito, cappotto, tag | H6, chips + «Tutte le colonne» | classifica |
| Stampa 5 documenti, direttore/giudice, anteprima, PDF | H13, scelta multipla, «Aprilo grande» | stampa |
| Link pubblico, QR, privacy | H14, QR vero, «Copia il link», Sì/No | link, pubblica_senza_rete, pubblica_non_valida |
| Pagina pubblica, offline, link non valido | H15 | pubblica_senza_rete |

## parita.py: «NON TROVATO» spiegati
Schede → passi/chips dell'hub; «Nuova prova» → «Prepara una gara»; «Salva la prova» → «Salva»; «Rimuovi» → «Togli»; «Duplica per la prova successiva» → «Copia per la prossima prova»; «Aggiungi concorrente» → «Aggiungi persone»; «Importa da CSV» → «Scegli un file CSV»; «Elimina X» → «Togli dalla gara»; select stato → carte-stato; «Chiudi la pesatura del settore» → «Chiudi il settore X»; tab classifiche → chips; «Anteprima A4» → «Aprilo grande»; checkbox → carte con ruolo checkbox; input link → casella + «Copia il link»; «Rendi pubblica» → Sì/No.

## Differenze dai disegni
- H1 righe e campo come in H1 ma con trofeo/bandiera; squadre nominate «società, squadra A»; tessere «squadre complete».
- H12 cappotto: «Cappotto, posto N» / «Fatto»; «Punti in più» sostituisce il riepilogo bonus.
- H13 selezione multipla; H14 QR vero + testo link; H15 FishLogo col robot e «Tutte le colonne».
- Numeri a 4 cifre senza punto (1120), come `fmtPunti`.
- Chip «Oggi» predefinito; niente navigazione a tab da tastiera; freccia indietro del PageHeader condiviso; icone lucide Scale/Dices.

## Dubbi
Nessuno bloccante.

## Per il lotto finale
- Router: `/gare/:id/:sezione?` senza `meta.sameView` → la vista si rimonta a ogni passo/persona (PageTransition usa `fullPath`). Mitigato con copia in localStorage (`fl_fipsas_<tipo>_<id>`, stale-while-revalidate).
- Il logout dovrebbe cancellare le chiavi `fl_fipsas_*` (nomi dei concorrenti); `stores/auth.js` è di un altro lotto.
- «Network Error» offline come pageerror a livello app, presente anche fuori dalle gare.
- Fuori dalla lista stretta ho toccato: `composables/useFipsas.js` (cache) e gli strumenti in `design-handoff/.../controllo` (`controllo.py`, `dati_finti.py`, `parita.py`, nuovo `prove_tocchi_gare.py`).
