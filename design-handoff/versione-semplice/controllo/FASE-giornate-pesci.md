# Controllo lotto giornate-pesci (7a5b32e): 2 ritocchi, poi approvato

Provato io: 315 test e build ok; `controllo.py` su 14 pagine (D1–D19, E1–E9) in chiaro, scuro e molto grande a 390, e molto grande a 360 e 320: tutto vuoto. Coppie guardate: vicine ai disegni. Le pagine della fase 3 non sono peggiorate (controllate con gli strumenti della fase 3 su `MediaUploader` e `SessionForm`, che questo lotto ha toccato): vuote; 11 tocchi veri su 12 delle fasi precedenti e 10 nuovi ok.

## Da correggere
1. **Hai rovinato gli strumenti di controllo.** `dati_finti.py`, `controllo.py` e `verifiche.js` nel tuo branch sono tornati alla versione vecchia di `design/restyling-handoff`: hanno perso `assistente()`, `SCENA_FISHY`, `ONG0` e le scene Fishy della fase 3. Per questo `prove_tocchi.py fishy` fallisce con «u.results is not iterable». **Non è un difetto dell'app:** con gli strumenti di `646a9d4` la prova passa sul tuo branch. Riporta quei tre file alla versione di `646a9d4` (`git checkout 646a9d4 -- design-handoff/versione-semplice/controllo/dati_finti.py controllo.py verifiche.js`) e **aggiungi soltanto** le tue scene e pagine. Poi `prove_tocchi.py` deve dare tutto ok, `fishy` compreso, e scrivilo nel rapporto.
2. **D9 «Cancello la giornata»:** «Spariscono anche i N pesci e le N foto» senza singolare («1 pesci»). Corretto singolare e plurale (anche «1 foto»).

## Per il lotto finale
- `/species/:name` senza `meta.ownHeader`: sul telefono due barre (topbar e testata).
- Il topbar nascosto toglie «Avvisi» dalle pagine con testata propria: va previsto nella testata.
- `AskSheet` (D9, D18) può diventare il foglio di conferma comune al posto di `ConfirmHost`.
- Pulizia a fine lavori delle chiavi di `it.json` non più usate (`catchesRanking.*`, `species.*`, `leaderboard.*`).
