# Controllo lotto amici (49c277d): 2 ritocchi, poi approvato

Provato io: 314 test e build ok; `controllo.py` su 22 pagine (F1–F21, I8) in chiaro, scuro e molto grande a 390: COPERTI, TAGLIATI, SPEZZATI, parola doppia, tocchi sotto 48 px e contrasto vuoti (la sola voce è l'errore noto della chiave di Google Maps); 25 tocchi veri del lotto e 12 della fase 3 ok. Coppie guardate: vicine ai disegni. Perimetro rispettato.

## Da correggere
1. **F7 Messaggi, le schede:** «Da leggere2» e «Gruppi2» si leggono come una parola sola (il numero è attaccato). Scrivi «Da leggere (2)» e «Gruppi (2)», oppure un numerino a parte con il nome per i lettori di schermo. Controlla anche le schede di F1 e F13.
2. **F4 Le risposte, riga di ogni commento:** l'ora, «Mi piace», «Reagisci», «Rispondi» e «Cancella» vanno a capo in modo disordinato (a 390 px sono su 3 righe con grandi vuoti). Fai così: sotto il testo, una riga con l'ora; sotto ancora, una riga con le azioni, tutte a capo ordinato (due per riga se non stanno), ognuna con almeno 48 px di altezza. Con scritte molto grandi una colonna.

## Per il lotto finale
- Barra in basso da nascondere con una regola unica (ora `useNoBottomNav` pagina per pagina), rotte per F2, F13, F18, F19, `toneOf('/board')` = io.
- `toggleLike`, `toggleSave` e il «Mi piace» alle storie senza rete danno un errore non gestito nello store: va gestito (coda o messaggio «Senza internet»). Era già così prima, ma «niente va perso» chiede almeno il messaggio.
- «Menu» doppio e barra comune sopra le testate delle pagine (come negli altri lotti).
