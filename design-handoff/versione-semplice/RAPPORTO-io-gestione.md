# Rapporto lotto 5 «io-gestione» (fase 8, schermate I1–I16 e N1–N7)

Branch: `claude/versione-semplice-lotto-io-gestione` (da `646a9d4`). Nessun merge.

## Risultati
- `vitest`: 335 passati, 1 todo (base 305). `vite build`: ok.
- `controllo.py`, 27 pagine, 4 modi (chiaro, scuro, chiaro+grande, chiaro+enorme) a 390; chiaro/grande/enorme a 360 e 320: coperti, tagliati, spezzati, parola doppia, overflow, testi sotto 15 px, bersagli sotto 48 px, contrasto, errori JS: tutti vuoti. Restano solo le «icone mute» già accettate (due pulsanti di PlaceInput con aria-label, un pulsante di MotionDebug).
- `parita.py` (prima = master, dopo = branch) su `/profile` e `/admin`: i NON TROVATO sono tutte rinomine o spostamenti (tabella sotto).
- `prove_tocchi_io.py` (tocchi veri, con doppione dell'API che registra le scritture): 16 prove ok, in linea e con `--offline` (la pagina resta in piedi con messaggio, nessun errore JS).

## Come si raggiungono le parti (router non toccato)
- `/profile?section=aspetto|notifications|privacy|accesso|dati|telefono|tutto|negozio|gusti`
- `/admin?parte=persone|giornate|negozi|server|leggi|legge[&legge=<id>]`
- `/profile/edit` (I5), `/notifications` (I3), `/login`, `/register`, `/forgot-password`, `/reset-password`, confirm-email, tre pagine legali.

## Funzione di prima / dove ora / provata
| Funzione di prima | Dove ora | Provata |
|---|---|---|
| Nome, foto (scatta / dalle foto), @username | I5 `/profile/edit` | foto_nome, foto_file |
| Taglia testo, tema, movimento | I2 aspetto (Sole/Sera/Da solo; movimento Come il telefono/Sì/No) | aspetto |
| Email di avviso per tipo | I9 notifications, Sì/No + barra Salva | avvisi_email |
| Visibilità profilo (privato/utenti/amici/pubblico), messaggi dal market | I4 privacy, salvataggio automatico | privacy |
| Cambia password, email, account collegati | I10 accesso | accesso |
| Scarica i miei dati, link legali, cancella account con password | I11 dati + I12 (sheet) | dati, legali |
| Installa sull'telefono | I15 telefono | hub |
| Chiedi a Fishy, inizia a pescare, altri link (gruppi, bacheca, gare, classifica, specie, admin) | I16 tutto | hub |
| Negozio, preferenze market | sezioni negozio e gusti | negozio_gusti |
| Sessione ed Esci | I1 hub | hub |
| Notifiche: segna lette, tutti letti, cancella tutti, accetta/rifiuta amicizia | I3 | avvisi |
| Login, registrazione (14 anni), password dimenticata, nuova password, conferma email, callback | I6, I7, I13, I14, confirm-email | entra, crea, recupero |
| Admin utenti (ruolo, cancella, cerca, paginazione) | N2 persone | gestione |
| Admin sessioni (nascondi) | N3 giornate | gestione |
| Admin negozi (approva, rifiuta con motivo, documento) | N4 negozi | gestione |
| Admin configurazione e quota meteo | N5 server | server_leggi |
| Normativa: aggiungi, modifica, cancella, cerca | N6 leggi + N7 legge | server_leggi |
| Informativa, Termini, Cookie | tre pagine legali con PageHeader | legali |

## Parità: NON TROVATO spiegati
- `/profile`: Cambia password/email (da «aggiorna password/email»), Cancella il mio profilo (da «elimina il mio account»), Scarica i miei dati (da «esporta»), Privacy (da «informativa privacy»), Mi può scrivere (da «messaggi dal market»), Fammela vedere (da «mostra password»), le quattro scelte di visibilità (prima un select), Pesci del mare (da «specie»), Per chi gestisce (da «admin»), «auto» ora «Da solo».
- `/admin`: tab e tabella sostituiti da Persone, Giornate, Negozi da controllare, Impostazioni del server, Leggi sulla pesca, Cerca nome o email, Cancella, Prima/Dopo, selettore ruolo.
- Login/registrazione/recupero: Accedi→Entra, Registrati→Crea il tuo profilo, Continua con…→Entra con…, Invia link→Mandami il link.

## Differenze dai disegni (e perché)
- Icona «T» al posto di «Aa» nell'hub.
- Link «Fammela vedere / Nascondila» sulle password (nessuna funzione persa, serve a chi ha difficoltà).
- «*» rosso sui campi obbligatori: lo aggiunge `formValidation.js`.
- Quarta visibilità «I miei amici»: esiste già nell'app, per non perdere la funzione.
- I14 mostrato a stati separati invece che in lista.
- N7 si raggiunge con `&legge=<id>`.
- «Entra con Google/Facebook» senza loghi.
- «Negozi vicini» porta a `/market`.
- Il modulo di registrazione mantiene la casella «14 anni».
- `PlaceInput` senza MapPin a sinistra.

## File condivisi toccati (solo aggiunte)
`stores/theme.js` (stato `auto`, `setAuto`, listener matchMedia), `utils/initials.js` (`firstLetter`), `PasswordInput`, `LegalFooter`, `LocalStorageNotice`, `ProfileMenu`; `it.json` solo nei gruppi `profile.io`, `notifications.io`, `login.io`, `register.io`, `forgotPassword.io`, `resetPassword.io`, `confirmEmail.io`, `admin.io` e `notifications.messages.*` (parole del disegno). Nuovo CSS `src/assets/io-simple.css`.

## Per il lotto finale
1. `/admin` ha bisogno di `meta.ownHeader` nel router: ora uso la classe `html.io-own-header` per nascondere la `.topbar`; va tolta.
2. `BottomSheet`/`motion.js`: `setPointerCapture` sul foglio inghiotte i click del mouse sui pulsanti dentro (i tocchi veri funzionano; nelle prove uso `.tap()`).
3. `LegalFooter` si sovrappone alla barra in basso (layout condiviso).
4. L'asterisco dei campi obbligatori viene da `formValidation.js`.
5. Menu e barra laterale: puntare a `/profile?section=…` dove serve.
6. I tab di `MarketView` («Negozi vicini») sono stato locale senza query.
7. `ProfileView.vue` è in realtà la pagina impostazioni: è in questo lotto; il lotto amici tiene solo l'intestazione (`ProfileHeader`, `PostGrid`, `/board`).
8. `PageTransition` rimonta la pagina a ogni cambio di `fullPath`: lo stato non passa tra le parti (ho usato query e salvataggi immediati).
