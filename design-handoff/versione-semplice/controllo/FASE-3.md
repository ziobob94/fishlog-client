# Controllo fase 3: APPROVATA su 646a9d4 (prima e18011a: 5 ritocchi, fatti)

Branch `claude/versione-semplice-fase1b`, commit 8bef14d, 0632a7a, 405907d, e18011a. Immagine: `confronto-fase-3.png` (Fishy in tema Sera: la scritta bianca sul fondo azzurro).

**Provato io, da capo:** 305 test e build ok. `controllo.py` su 29 pagine (B, C, Casa, meteo, posti) in chiaro, scuro, scritte grandi e molto grandi a 390, e chiaro e molto grande a 360 e 320: COPERTI, TAGLIATI, SPEZZATI e parola doppia vuoti ovunque. Guardate le coppie con i disegni B1–B13 e C1–C11: l'app è vicina ai disegni. Il flusso del pesce in tre passi funziona (1 di 3, 2 di 3, 3 di 3; «Indietro» torna al passo prima; Bravo con foto, «Salva» e «Salva, altro pesce»). `prove_tocchi.py` in linea: 12 su 12 ok.

## Da correggere

1. **Fishy in tema Sera: il messaggio che hai detto è illeggibile.** Scritta bianca su fondo azzurro chiaro, contrasto 1,83 (C2, C3, C4, C6, C9, C10 in scuro). Nel tema Sera la scritta dentro quella nuvoletta deve essere scura (almeno 4,5). Controlla anche la nuvoletta in `light+xlarge`.
2. **`chiusa` (B10): «Il più grande» è a 13,6 px.** Regola: mai sotto 15 px. Anche a 360 e 320.
3. **`chiudi` (B9) a 320 px: le 5 stelle sono larghe 45 px.** Almeno 48 × 48.
4. **`prove_tocchi.py fishy --offline` fallisce** (`Locator.wait_for` scade): il test cerca «Fatto|Sono in coda|senza internet|Salvato», ma la scena senza rete dice «Non c'è internet» e «Me lo sono segnato». L'app va bene (C6 è uguale al disegno), il test no. Il rapporto dice che tutte le 12 prove sono ok anche senza rete: correggi il test e rilancialo con `--offline`.
5. **B1 «Dove peschi?»: «Che acqua è?» parte senza niente di scelto.** Nel disegno «Mare» è già scelto. Prendi l'ultimo scelto, altrimenti «Mare». Nessun campo si toglie. (Se invece ritieni che questo cambi i dati salvati, dillo nel rapporto e lascia com'è.)

Non servono: gli «icone mute» di meno/più, stelle e «Apri la foto» (hanno il nome per i lettori di schermo e il disegno è uguale), e il contrasto «Cerca un luogo» (falso allarme noto).

## Dopo i ritocchi

Un solo commit. Rilancia `controllo.py` su `fishy-fatto,fishy-capito,chiusa,chiudi` in `light,dark,light+xlarge` a 390 e `chiudi,chiusa` a 320, più `prove_tocchi.py` e `prove_tocchi.py --offline`. Scrivimi il commit, e io approvo.
