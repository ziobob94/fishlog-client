# Controllo lotto io-gestione (e0317a8): un ritocco, poi approvato

Provato io: 335 test e build ok; `controllo.py` su 25 pagine (I1–I16 e N1–N7) in chiaro, scuro e molto grande: tutto vuoto, contrasto compreso; `prove_tocchi_io.py` 16 su 16, anche `--offline`. Coppie guardate (chiaro e Sera): vicine ai disegni, differenze motivate. File condivisi toccati solo con aggiunte (`theme.js` con test, `initials.js`, `PasswordInput`, `LocalStorageNotice`).

## Da correggere
1. **I3:** il titolo della pagina `/notifications` è «Notifiche», il disegno e il menu dicono «Avvisi». Titolo «Avvisi» (resta «2 da leggere» sotto).

## Per il lotto finale (anche dal loro rapporto)
- **Il `LegalFooter` (in `App.vue`) finisce dietro la barra in basso e dietro «Salva»** in quasi tutte queste pagine: «FishLog · Privacy · Termini» è tagliato. Deve stare sopra o dentro lo spazio della pagina, mai sotto le barre fisse. Controllare a 390 e con scritte molto grandi.
- `/admin`: `meta.ownHeader` nel router al posto della classe `html.io-own-header`; barra comune doppia da togliere nelle pagine con testata propria.
- `BottomSheet`/`motion.js`: `setPointerCapture` fa perdere i click del mouse sui bottoni dentro il foglio (sul computer): da provare con il mouse, non solo con `.tap()`.
- `sameView`, menu e barra laterale verso `/profile?section=…`, tab «Negozi vicini» in MarketView.
