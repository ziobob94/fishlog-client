# Controllo lotto gare (1b3a5b7): approvato

Provato io: 331 test e build ok; `controllo.py` su 15 pagine in chiaro, scuro e molto grande a 390: COPERTI, TAGLIATI, SPEZZATI, parola doppia, tocchi sotto 48 px e contrasto vuoti; `prove_tocchi_gare.py` 23 su 23 ok, anche `--offline`. Coppie H1–H15 guardate: vicine ai disegni, le differenze del rapporto sono motivate. Perimetro rispettato (solo fipsas, `useFipsas.js` per la copia locale, `it.json` nei suoi gruppi).

## Per il lotto finale
- Il logout deve cancellare le chiavi `fl_fipsas_*` in localStorage (nomi dei concorrenti): `stores/auth.js`.
- `/gare/:id/:sezione?` senza `meta.sameView`; barra comune doppia e barra in basso da nascondere nei passi con azione fissa (H4, H5, H8, H10, H13, H14), come per il mercatino.
- Non bloccante: in H13 le cinque stampe partono tutte scelte, nel disegno solo «Oggi, tutti».
