# [1.2.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.1.0...client-v1.2.0) (2026-12-30)


### Bug Fixes

* **a11y:** bersagli di tocco ≥ 44 px su intestazione, Feed, reazioni, filtri, visore, foto, audio e chat ([47a2ea8](https://github.com/ziobob94/fishlog-client/commit/47a2ea8af5daa37d3eb48f456ce05eb872adab32))
* aggiorna la lista chat in realtime alla ricezione di un messaggio ([2604ac7](https://github.com/ziobob94/fishlog-client/commit/2604ac7b4e49bae861bfa1c4a63c29c6560565c2))
* Aggiungi filtri per data e posizione nella vista feed ([3a5021d](https://github.com/ziobob94/fishlog-client/commit/3a5021d4205ea5e5c61a8d88ad6192638f7e059f))
* aggiungi padding alla header della chat e migliora la gestione dei messaggi ([e4b7029](https://github.com/ziobob94/fishlog-client/commit/e4b7029fab6eac8d94a1273d22677e31e54558b0))
* allineamento messaggi, separatori di giornata, bolle più compatte ([42a6e17](https://github.com/ziobob94/fishlog-client/commit/42a6e174091af3f97c6682e1bd431230b1bee1aa))
* animazioni pagina visibili anche con Riduci movimento, transizione tra i tab del Market, visualizzazioni mostrate nel dettaglio annuncio ([192bb36](https://github.com/ziobob94/fishlog-client/commit/192bb36e85fbc81db40abe4bf2d29a1d367273aa))
* **assistant:** Fishy si usa con un tocco (tocca per parlare, tocca per inviare) ([#158](https://github.com/ziobob94/fishlog-client/issues/158)) ([0580e7a](https://github.com/ziobob94/fishlog-client/commit/0580e7afc51c8434f5c1bb6e2333aed01122fe70))
* azioni dell'annuncio compatte e allineate a destra, pill di stato senza freccia sovrapposta ([5d1f1bf](https://github.com/ziobob94/fishlog-client/commit/5d1f1bf7555747db45f09ef052c7fd02560d79bb))
* badge eBay poco leggibile sopra le foto chiare ([4f430b1](https://github.com/ziobob94/fishlog-client/commit/4f430b1e0c347a7920fd549af75540781a1a28df))
* badge stato richiesta va su due righe nella lista amici suggeriti ([4e96751](https://github.com/ziobob94/fishlog-client/commit/4e96751b4449ec5b0ac9eb242a1bd3c3c5d70d41))
* barra di navigazione inferiore più compatta (altezza e safe-area) ([daa14b6](https://github.com/ziobob94/fishlog-client/commit/daa14b6bcde68190a86715fc293278e1bbe353d3))
* bottone rimozione amico come icona con conferma, overflow righe liste ([1096d89](https://github.com/ziobob94/fishlog-client/commit/1096d89cf07b4de9c8587c4f4fb8e92650a19fd7))
* campo di testo di Fishy non più schiacciato da «Invia»; foglio entro il viewport con tastiera ([#179](https://github.com/ziobob94/fishlog-client/issues/179)) ([9a5e13e](https://github.com/ziobob94/fishlog-client/commit/9a5e13e11880ac0324db5867868bde6e07a355b7))
* chat a tutta altezza invece di calcolo vh approssimato ([41f9231](https://github.com/ziobob94/fishlog-client/commit/41f9231d1e9cb0caa9e263e78af3d88f3d1442db))
* **chat:** blocca lo scroll del documento nelle viste a scroll interno ([2f1209f](https://github.com/ziobob94/fishlog-client/commit/2f1209f3e9fed235251dc2ea2d8f5bb801955fb6))
* **chat:** il vocale parte al primo tocco (stato play legato agli eventi dell'audio) ([39fc6f7](https://github.com/ziobob94/fishlog-client/commit/39fc6f7ededaac16e539d0b35b1606428dd41712))
* **chat:** vincola l'altezza delle viste fullHeight così scorre solo la lista messaggi ([d695e08](https://github.com/ziobob94/fishlog-client/commit/d695e080248c14181e68c6de8329ab6e6ec4dc47))
* checkbox attrezzatura del sondaggio market rese illeggibili dallo stile globale label ([095a9d3](https://github.com/ziobob94/fishlog-client/commit/095a9d33402ce411ae50d4a7132bcd7ed3cd65a1))
* comment out new session link in sidebar ([11ecfa2](https://github.com/ziobob94/fishlog-client/commit/11ecfa2ff38e3f79a01feece9af867a1fb028d3e))
* conteggi della Classifica (media delle catture, uscite e catture nel podio) ([8543224](https://github.com/ziobob94/fishlog-client/commit/85432244d16c40d0d62bec15012ad7449317041f))
* conteggio visualizzazioni storie ([2f7b635](https://github.com/ziobob94/fishlog-client/commit/2f7b63510b6898ac78437741377aa383848fd532))
* correzioni dal report QA (contrasto, traduzioni, 429, banner cookie, Fishy, tono, testo grande) ([#199](https://github.com/ziobob94/fishlog-client/issues/199)) ([d0598d0](https://github.com/ziobob94/fishlog-client/commit/d0598d03fa92a637af568ee3e03e667128e251a5))
* **feed:** badge chat tagliato in cima all'intestazione ([ae03295](https://github.com/ziobob94/fishlog-client/commit/ae0329507184f329aea6929545cc7f04003051df))
* filtri e paginazione dei risultati eBay nel market ([14e6bd0](https://github.com/ziobob94/fishlog-client/commit/14e6bd01a4e9bf4d0cc81a5565943216cd1ca69e))
* **fishy:** evita testo ripetuto nel riconoscimento vocale su Android ([#180](https://github.com/ziobob94/fishlog-client/issues/180)) ([774ecbd](https://github.com/ziobob94/fishlog-client/commit/774ecbd8f6bb84ce11e889487c8fbb59fa4cc9d3))
* **fishy:** mascotte statica allineata al mockup (pesce a sinistra con esca ambra) ([#171](https://github.com/ziobob94/fishlog-client/issues/171)) ([9959686](https://github.com/ziobob94/fishlog-client/commit/99596862c619f8f4807b14799a22873e8c386087))
* **fishy:** nasconde «da completare» quando peso o misura sono stati inseriti ([#178](https://github.com/ziobob94/fishlog-client/issues/178)) ([aefa5b3](https://github.com/ziobob94/fishlog-client/commit/aefa5b310d9b6a63855472bf27e1d38d7646b404))
* **fishy:** non aprire il microfono all'apertura del foglio, solo dopo il primo ascolto ([#185](https://github.com/ziobob94/fishlog-client/issues/185)) ([b0ac002](https://github.com/ziobob94/fishlog-client/commit/b0ac002c8595c37820c9cf93537b71587b84beb9))
* **fishy:** un solo permesso microfono per foglio su iOS e timer dall'audio acceso ([#182](https://github.com/ziobob94/fishlog-client/issues/182)) ([0093c36](https://github.com/ziobob94/fishlog-client/commit/0093c3633e0423cbb8c42d8cf9438a88fa89a323))
* **forms:** collega etichette e campi, caselle e radio con dimensione propria, hover link accessibile ([705c06f](https://github.com/ziobob94/fishlog-client/commit/705c06f8526cfaee1d96c4725a08eb3e9e6b6343))
* **home:** il mappamondo torna visibile (larghezza a 0 nella griglia dell'accordion) ([1620b82](https://github.com/ziobob94/fishlog-client/commit/1620b82b8d1cf3491be77c5d5d4f963ade3bf6f8)), closes [#107](https://github.com/ziobob94/fishlog-client/issues/107)
* **home:** rimuove il pulsante «Espandi» dal mappamondo ([d6df6fe](https://github.com/ziobob94/fishlog-client/commit/d6df6fe25c1ace6a8fb6c3ca9953738fc8639fa7))
* **home:** rimuove la striscia «Stai guardando…» dal blocco meteo ([#194](https://github.com/ziobob94/fishlog-client/issues/194)) ([c5ad581](https://github.com/ziobob94/fishlog-client/commit/c5ad581583fe9ca42ff7d72718dc2edddd791a63))
* **home:** spazio uniforme tra i blocchi del meteo aperto ([f968610](https://github.com/ziobob94/fishlog-client/commit/f968610595a65fadb70a582a3d1e077d8f77ab28))
* **i18n:** «Social» al posto di «Community» in noGroupsNote ([25ab812](https://github.com/ziobob94/fishlog-client/commit/25ab8125791d91d44cffec650753b02118bcb7f5))
* icona chat a bolla ovunque (il Social usava l'aeroplanino) ([ebbc228](https://github.com/ziobob94/fishlog-client/commit/ebbc22893cbfdbdfaa30c3c8d6144f9f0b1bd904))
* la scheda attività dei pesci non compare senza dati mare ([#169](https://github.com/ziobob94/fishlog-client/issues/169)) ([17bf042](https://github.com/ziobob94/fishlog-client/commit/17bf04209496c2b9c2d0ae41479e39f516410152))
* la tab bar arriva al bordo nelle viste a scroll interno (Social, Chat) ([eecfbc9](https://github.com/ziobob94/fishlog-client/commit/eecfbc96ebf7c6001ffa01480ae790b00be3b64f))
* layout chat (input coperto dal menu) e link Market mancante in sidebar ([c1a5095](https://github.com/ziobob94/fishlog-client/commit/c1a5095fbd2a090f1b3705cdf9fe05bce3313298))
* **layout:** rispetta safe-area in alto e in basso nel menu laterale ([ffa16e3](https://github.com/ziobob94/fishlog-client/commit/ffa16e3ba9ac45b5b3adeb5e1a9c1e69d40f1bf6))
* le animazioni tornano su mobile con l'impostazione «Animazioni complete» ([ca7b97f](https://github.com/ziobob94/fishlog-client/commit/ca7b97f66eed2a4f28dc8d861c0b2627e635c9d9))
* le notifiche di like/commento aprono il post collegato ([#115](https://github.com/ziobob94/fishlog-client/issues/115)) ([221c1d3](https://github.com/ziobob94/fishlog-client/commit/221c1d3810ec7e0af70abe5ee858adafebcd504b))
* le pagine a tutta larghezza non vengono più tagliate ai bordi (contenitore delle transizioni) ([a38c5fa](https://github.com/ziobob94/fishlog-client/commit/a38c5fa5b58fde248ef8a0b80d15da7023628ecc))
* lista luoghi con tastiera aperta in alto, intera e scorrevole ([#172](https://github.com/ziobob94/fishlog-client/issues/172)) ([4b25125](https://github.com/ziobob94/fishlog-client/commit/4b25125ee41cbf620820b4af44c69916f6db428d))
* loader Google Maps non duplica i tag dopo un errore, pulsante Riprova senza ricaricare la pagina ([108f3f5](https://github.com/ziobob94/fishlog-client/commit/108f3f57931c427de2a2808cb31c3d583258be35))
* loader Google Maps singleton con callback, errore 'script vuoto' distinto dal blocco di rete (referrer), debug aggiornato ([db766f2](https://github.com/ziobob94/fishlog-client/commit/db766f28f27d82423e59f5a6c3549f32b69c3701))
* mappamondo della Home come prima dell'espansione (compatto, senza «Espandi») ([6140be0](https://github.com/ziobob94/fishlog-client/commit/6140be0b67743d583d0d92fa3c157bcc5676b726))
* **market:** «Vicino a te» crashava per il Map oscurato; errore mappa separato dalla lista ([#204](https://github.com/ziobob94/fishlog-client/issues/204)) ([235267f](https://github.com/ziobob94/fishlog-client/commit/235267fc853b6f2b8ce6f577a5a2f9c0d169a4ca))
* **market:** «Vicino a te» solo negozi di articoli da pesca ed esche ([#205](https://github.com/ziobob94/fishlog-client/issues/205)) ([6baa473](https://github.com/ziobob94/fishlog-client/commit/6baa4737642906b2d9b884c2854bbafb7dd1b3ef))
* **market:** annuncio mai più pagina vuota, stato di errore e venditore assente ([24911c3](https://github.com/ziobob94/fishlog-client/commit/24911c3419ef6d36659160ac80e22713d97706c4))
* **market:** errori specifici nella scheda «Vicino a te» (chiave, dominio, API, fatturazione) ([#203](https://github.com/ziobob94/fishlog-client/issues/203)) ([d3e4939](https://github.com/ziobob94/fishlog-client/commit/d3e4939230d792905c982a1b7b0aa724476eb341))
* **market:** top bar fissa durante lo scroll su mobile ([22e269b](https://github.com/ziobob94/fishlog-client/commit/22e269b87ad4a2a3e7e074c6870637541db2e0ee))
* **media:** metro graduato solo sui placeholder, non sulle foto reali ([b4e19e1](https://github.com/ziobob94/fishlog-client/commit/b4e19e1d0b38b7111d82bed25354e69ae8b67986))
* **menu:** chiudi i menu a comparsa con tap fuori ed Esc ([b120c78](https://github.com/ziobob94/fishlog-client/commit/b120c7892083cdae06abc92623e11bcc1f836a3b))
* **meteo:** allinea la pagina Meteo al mockup 56 (riquadri con icone, badge modello, colpo d'occhio a due colonne, confronto prima delle ore) ([4f1b7e4](https://github.com/ziobob94/fishlog-client/commit/4f1b7e46c052fc583f10df6c7631d700f4122c55))
* **meteo:** etichette dei giorni e valori massimo/minimo non si sovrappongono nei grafici scorrevoli ([7cc503c](https://github.com/ziobob94/fishlog-client/commit/7cc503cd60c916b21161c12f4b20aaec69ea8da9))
* **meteo:** icona e orario di alba/tramonto centrati sulla barretta gialla ([5e70995](https://github.com/ziobob94/fishlog-client/commit/5e709957607cab982fd24228d0bc0f50d968f358))
* **meteo:** il separatore di affidabilità sta tra due giorni, senza linea doppia ([8e39e42](https://github.com/ziobob94/fishlog-client/commit/8e39e420a498eee1e813ad38f05eff69f532e4e9))
* **meteo:** ore, giorni e maree come nel mockup 56 ([5901fed](https://github.com/ziobob94/fishlog-client/commit/5901fed5a381b832cf33a5d0933a16141611d3b5))
* **meteo:** ripristina parentesi persa nella risoluzione del merge ([01da7ec](https://github.com/ziobob94/fishlog-client/commit/01da7ec5c903b3d9aeaa15a0932a570d6d938f2c))
* **meteo:** suggerimenti luogo sempre verso il basso e visibili con la tastiera ([2fe683b](https://github.com/ziobob94/fishlog-client/commit/2fe683b7844063818c999b9b249402c5fcc31ca0))
* mostra agli admin il dettaglio errore della ricerca eBay del market ([06c545e](https://github.com/ziobob94/fishlog-client/commit/06c545e77d9080c95f2807f12b4d9646ce6bfd91))
* **motion:** animazioni più affidabili su iOS (comparsa liste, direzione pagina, swipe di sistema, diagnostica fps) ([bd390f7](https://github.com/ziobob94/fishlog-client/commit/bd390f725ae54075bc6bce386d48789f9fff36db))
* **motion:** cambio tab in sequenza, senza sovrapposizione delle pagine ([6d2fede](https://github.com/ziobob94/fishlog-client/commit/6d2fedea2433531d1920d9c6f6fe5058dda19ad3))
* **nav:** menu hamburger di nuovo disponibile su mobile (Home e intestazioni delle schermate principali) ([95f7901](https://github.com/ziobob94/fishlog-client/commit/95f79017762feaa8d3db573973231b92dd6df428))
* pannello notifiche fuori schermo su mobile ([d62b97a](https://github.com/ziobob94/fishlog-client/commit/d62b97a51fbaab95e050cabaad5ebb780abfde00))
* pesci probabili, con soli dati di stagione niente «Molto probabile» ([d6999f5](https://github.com/ziobob94/fishlog-client/commit/d6999f54f60c884891b122c8fa4a7bfbb00df6c9))
* posizione attivabile dalla Home e mappamondo espanso a tutto schermo ([8bffe6a](https://github.com/ziobob94/fishlog-client/commit/8bffe6a2745bb48f438a1168927ef959d1f307ec))
* **post:** rimuove il bordo ridondante sotto l'header nel dettaglio post ([fa25d4a](https://github.com/ziobob94/fishlog-client/commit/fa25d4a92040a62bc52fcc611fc413e4b9d0f531))
* **pwa:** icone di installazione dal nuovo logo (apple-touch-icon, manifest, maskable, favicon) con URL versionati ([4316b28](https://github.com/ziobob94/fishlog-client/commit/4316b28bf2a74d0680ef3fa8dd67994322217b57))
* riduce la fascia vuota sotto la tab bar inferiore ([56f29eb](https://github.com/ziobob94/fishlog-client/commit/56f29eb5b576c68866e316e0205d82cd013efba4))
* riduce lo spazio vuoto sotto la topbar su mobile ([8a0add3](https://github.com/ziobob94/fishlog-client/commit/8a0add3fb4bbbd71a08d0e740a4a9dbb16c29785))
* rimossa l'icona ridondante "nuovo gruppo" dalla lista chat ([5dd89c4](https://github.com/ziobob94/fishlog-client/commit/5dd89c49f463e3b43513d01483f23676c76ab2ff))
* **sessione:** avviso «uscire senza salvare» solo con modifiche reali ([#147](https://github.com/ziobob94/fishlog-client/issues/147)) ([a7c68fc](https://github.com/ziobob94/fishlog-client/commit/a7c68fcf135f8f2c80b5889a1d48292f4e426fa5))
* **session:** metro graduato solo sul placeholder senza foto ([3fd8cef](https://github.com/ziobob94/fishlog-client/commit/3fd8cefc66fe0e3d5d7b0d0a3fedea4d8f32cb4b))
* **session:** mostra le foto intere nel dettaglio uscita e nel feed senza tagliarle ([a75a2cb](https://github.com/ziobob94/fishlog-client/commit/a75a2cb64e435e65100939e985cb91e3872a6521))
* sincronizza il centro notifiche quando la chat viene letta altrove ([719af5c](https://github.com/ziobob94/fishlog-client/commit/719af5ca8b970f45b22db3dbb7a4a9ce201186be))
* **social:** apri i commenti sopra la barra in basso ([26a9ab2](https://github.com/ziobob94/fishlog-client/commit/26a9ab2d36a121abf50af047124c171e242306a6))
* **social:** avatar dei commenti tondo e non schiacciato ([#141](https://github.com/ziobob94/fishlog-client/issues/141)) ([6ea18be](https://github.com/ziobob94/fishlog-client/commit/6ea18be28eec501bfa101c2a4efa09a4907f1446))
* **social:** il feed scorre fino alla barra, senza fascia vuota sopra la bottom nav ([#145](https://github.com/ziobob94/fishlog-client/issues/145)) ([84ba4b5](https://github.com/ziobob94/fishlog-client/commit/84ba4b53a653fd7870985a4902c95ac4fa7d39bb))
* spazio in fondo alla pagina per bottom bar e safe-area, il contenuto non resta coperto ([96a6326](https://github.com/ziobob94/fishlog-client/commit/96a6326876ecc13e4542526d8d409a20808f6b10))
* **storie:** animazione tra utenti e niente schermo vuoto al cambio ([010d8ac](https://github.com/ziobob94/fishlog-client/commit/010d8ac55b32af0a230eceac4f3daf79c307f397))
* **stories:** rende leggibili le CTA su ogni sfondo e non taglia la foto ([677ab74](https://github.com/ziobob94/fishlog-client/commit/677ab740edc4aec3f61e837a34734f392d492a6e))
* string ([78e442d](https://github.com/ziobob94/fishlog-client/commit/78e442d42ffc6f920abef823475de5f545d180fb))
* switch delle tab del market a larghezza piena e segmenti uguali ([d19688a](https://github.com/ziobob94/fishlog-client/commit/d19688a1d527559e5fbe4faf8ecde557eabb1815))
* **ui:** etichette senza emoji in SessionForm, filtro acqua Specie e anteprima chat (icone Lucide) ([c2dbf52](https://github.com/ziobob94/fishlog-client/commit/c2dbf52f5526a0c3b59796111664e441b1b0d814))
* **uscite:** top bar fissa durante lo scroll su mobile ([2cc2592](https://github.com/ziobob94/fishlog-client/commit/2cc25928169f7535d34960f6dc33d832ff363a61))
* vocali illeggibili su alcuni dispositivi (durata 0 / errore) ([db0d006](https://github.com/ziobob94/fishlog-client/commit/db0d006adfbcfe98394c3d44495ad637751f5275))


### Features

* «Confronta con 3bmeteo» una sola volta, in fondo alla pagina Meteo ([7e2d606](https://github.com/ziobob94/fishlog-client/commit/7e2d60673408c8003f5cfb5ea42a4197d5fb51f8))
* «In stagione» e «Tutte» nella ricerca specie ([5d130a7](https://github.com/ziobob94/fishlog-client/commit/5d130a7634fbad7e9c0040d80b178acd5851a20c))
* Aggiungi componente PasswordInput e integra in diverse viste per migliorare la gestione delle password ([5846a71](https://github.com/ziobob94/fishlog-client/commit/5846a71667261b73459868ad6421107f68ef2671))
* Aggiungi funzionalità di auto-compilazione per meteo e condizioni acqua, con miglioramenti UI e messaggi di avviso ([1d8106f](https://github.com/ziobob94/fishlog-client/commit/1d8106ff10bb736c3a2f58fe507d1200c3920c12))
* Aggiungi funzionalità di ricerca e invio richieste di amicizia nella chat ([0ba4adc](https://github.com/ziobob94/fishlog-client/commit/0ba4adc3b18a9dda159d4528946a316f6f609786))
* Aggiungi funzionalità di ricerca per posizione nella vista eventi ([65f7d69](https://github.com/ziobob94/fishlog-client/commit/65f7d69daa6ae69625f2a6df6dd67b7c7e65f773))
* Aggiungi gestione degli errori di caricamento dei chunk e ricarica della pagina ([f2034ce](https://github.com/ziobob94/fishlog-client/commit/f2034ce6b4c2e78795af025bc43826ac34bee43c))
* Aggiungi gestione delle preferenze di notifica nel profilo utente ([9bbb7cc](https://github.com/ziobob94/fishlog-client/commit/9bbb7cc7f5bd1af71fee58edbc67f8e2897382c5))
* Aggiungi gestione delle richieste di amicizia e badge di notifica nel profilo ([f39e2b0](https://github.com/ziobob94/fishlog-client/commit/f39e2b0027cedf4bcf8940605f0ca91bc1e68942))
* Aggiungi margine per i pulsanti OAuth nelle viste di login e registrazione ([0aed136](https://github.com/ziobob94/fishlog-client/commit/0aed136edfe70b80b6603ecd7e0147f999d4a648))
* aggiungi market (annunci P2P, vetrine negozio, fallback eBay) ([cf25ac8](https://github.com/ziobob94/fishlog-client/commit/cf25ac887eb8e94430f2ca7ddae2779e45cf1505))
* Aggiungi messaggio per chat senza amici e stile per i pulsanti OAuth nella pagina di login ([29c11e1](https://github.com/ziobob94/fishlog-client/commit/29c11e186e6702b90bcc0fa6ab0be19f7dba77d8))
* allinea Storie, Post, Negozio, Annuncio, Pesci e FIPSAS al design ([#177](https://github.com/ziobob94/fishlog-client/issues/177)) ([efca596](https://github.com/ziobob94/fishlog-client/commit/efca596fe1ce02f7301e972f03e650d5da13ae92))
* **assistant:** Fishy, assistente vocale generico sempre visibile ([#157](https://github.com/ziobob94/fishlog-client/issues/157)) ([61a180e](https://github.com/ziobob94/fishlog-client/commit/61a180e0ea486b234973c36f1f598bc8e65b7326))
* **auth:** pagine profilo, recupero password e conferma email ([67fca7c](https://github.com/ziobob94/fishlog-client/commit/67fca7c1b29e5a453c3204e493a0c88ba5bfc7c1))
* azioni dell'annuncio come icone sotto la foto, a destra; barra in basso solo per Contatta ([7e97d4d](https://github.com/ziobob94/fishlog-client/commit/7e97d4dcfd68f585cb9398988e4b94759e7e9be2))
* bottom nav mobile con le sezioni principali, nascosta in chat ([9ca1182](https://github.com/ziobob94/fishlog-client/commit/9ca118236317d38f4a597df1e1ada8e5028b162c))
* **catture:** mostra le foto delle catture in dettaglio, riepilogo e uscita in corso ([ff64d52](https://github.com/ziobob94/fishlog-client/commit/ff64d5287a17e138c0e33c36f02b3de2dd9fb240))
* centro notifiche realtime e fix badge amicizie/chat ([a07343a](https://github.com/ziobob94/fishlog-client/commit/a07343a15859b15029e808882e6c88144ae41494))
* chat completa - orario, media, file, posizione, vocali ([f30f4c7](https://github.com/ziobob94/fishlog-client/commit/f30f4c7de64bfd173f231f0cdf05f6f63fdc26e6))
* chat di gruppo (client) ([957e017](https://github.com/ziobob94/fishlog-client/commit/957e01780c8ca179f138ff6a7b4e5dfe5584c985))
* **chat:** vocali con velocità x1,5/x2, seek sull'onda e download ([1ec5c02](https://github.com/ziobob94/fishlog-client/commit/1ec5c0242cf249d177c337576520f8d54a1642a6))
* classifica leggera su contenuto pubblico ([cddd0ce](https://github.com/ziobob94/fishlog-client/commit/cddd0ceff07d3e80735a5bd51cec6868daf6e347))
* collegamenti al meteo nella Home (accesso rapido e titolo della scheda) ([4eb445b](https://github.com/ziobob94/fishlog-client/commit/4eb445b2d5f9e9121282ab0c509e4d0214d660fe))
* **design:** classifica con podio e punteggi in mono ([a6c3c7e](https://github.com/ziobob94/fishlog-client/commit/a6c3c7e005a72a5e211ae2b0b966e197658e825c))
* **design:** Dettaglio uscita, Modifica uscita, Specie, Classifica, Accesso, Registrazione, Venditore allineati ai mockup; iniziali a due lettere ([9524222](https://github.com/ziobob94/fishlog-client/commit/9524222f8ef1dc9a248e6f675bbc8a6e39433592))
* **design:** filtri uscite a chip, sezioni numerate del form, chat e specie rifiniti ([aeab4fe](https://github.com/ziobob94/fishlog-client/commit/aeab4fe73277a637016fcb279a0a30af38db1645))
* **design:** fondamenta, guscio e componenti distintivi del restyling ([08696f2](https://github.com/ziobob94/fishlog-client/commit/08696f2c491e2ef756a7b1079a564ab70b51de26))
* **design:** intestazioni per schermata, Uscite, Chat, Amici, Nuovo gruppo, Nuovo annuncio, Home e Profilo allineati al design ([bf06e68](https://github.com/ziobob94/fishlog-client/commit/bf06e687dbfdeb63f0efe052b60a433330d677ce))
* **design:** Nuovo post con uscita collegata e cattura in evidenza, cornice a metro sui post ([ed30374](https://github.com/ziobob94/fishlog-client/commit/ed30374366b7549cad8cb5d635cb13cbb4e5ae23))
* **design:** pagina Notifiche con gruppi, azioni sulle richieste e nuovi tipi ([f32ffae](https://github.com/ziobob94/fishlog-client/commit/f32ffaed208b9bee66d6116a1cbb29f3a5e551d4))
* **design:** restyling Accesso e Registrazione con isobate e galleggiante ([1f88319](https://github.com/ziobob94/fishlog-client/commit/1f88319e1426d998f22b950c9a3e3b3aa4f46e1e))
* **design:** restyling Amici e Gruppi ([1063696](https://github.com/ziobob94/fishlog-client/commit/106369668a68867b74d30a5c601b9d0c662ed5aa))
* **design:** restyling Chat (lista, conversazione, allegati) e Market (testata, chip, filtri, card, dettaglio annuncio) ([9296367](https://github.com/ziobob94/fishlog-client/commit/929636768faca1da0249f68c0f7be5a4cc3c178d))
* **design:** restyling dettaglio uscita, card community/market, colori testo accessibili ([eebcd90](https://github.com/ziobob94/fishlog-client/commit/eebcd90178218e6f6636f00cbbaefbcb7de651cc))
* **design:** restyling Home, Uscite e card uscita; testo scuro sui riempimenti ocean ([af6eadf](https://github.com/ziobob94/fishlog-client/commit/af6eadfbe1fbe2fa4d713e112869d622f5c498f4))
* **design:** scelta tema a segmenti nel profilo ([cf254d3](https://github.com/ziobob94/fishlog-client/commit/cf254d39427f3d0f91941ba6fdfdc0e3cf9996cf))
* **design:** statistiche con grafico per mese e specie più catturate ([30a7153](https://github.com/ziobob94/fishlog-client/commit/30a7153cfc7ec233a761e6c1b8fecabc431f956b))
* **design:** tab e icone a 44 px, focus visibile, reduced-motion, tab Market riordinate ([470a91e](https://github.com/ziobob94/fishlog-client/commit/470a91e7df2a1ff8b473371b00dd147ba0090a54))
* diagnostica animazioni in Profilo (impostazioni, preferenza di sistema, prova di transizione CSS, build) ([54c5946](https://github.com/ziobob94/fishlog-client/commit/54c594690aa594a47e66016abd06f84dc5eeec84))
* elimina singola notifica o svuota il centro notifiche ([2e92340](https://github.com/ziobob94/fishlog-client/commit/2e92340f9a0da3df73b26096301681fe44b2bc3c))
* errori di Google Maps diagnosticabili (chiave, referrer, API, fatturazione, script bloccato, timeout) in UI e console ([3ba5e3c](https://github.com/ziobob94/fishlog-client/commit/3ba5e3c6e02b0231996345454bc8390efe80e414))
* **fishy:** foglio allineato alle board 73 e 74 (stato vuoto, pulsante, testata, luogo mancante, stati) ([#176](https://github.com/ziobob94/fishlog-client/issues/176)) ([79f6399](https://github.com/ziobob94/fishlog-client/commit/79f6399eaaa2476e6e16f0bbed9b5f1691615af8))
* **fishy:** restyling di Fishy: mascotte, pulsante a stati e foglio ([#160](https://github.com/ziobob94/fishlog-client/issues/160)) ([3702df9](https://github.com/ziobob94/fishlog-client/commit/3702df92d82f0b051c1362518571a4e2eb1c7e76))
* **foto:** converti le foto in WebP compresso prima dell'upload ([6947a97](https://github.com/ziobob94/fishlog-client/commit/6947a972429867c501e08b22a2a9f594f5dc052f))
* **gare:** formato FIPSAS surf casting: prova, iscritti, sorteggio, pesatura, classifiche, stampa ([#151](https://github.com/ziobob94/fishlog-client/issues/151)) ([d573b6f](https://github.com/ziobob94/fishlog-client/commit/d573b6f400b03ce842bb9cd1d941aacfbf575f18))
* **gare:** voce Gare nel menu laterale e negli accessi rapidi della Home ([#152](https://github.com/ziobob94/fishlog-client/issues/152)) ([6cfe7ee](https://github.com/ziobob94/fishlog-client/commit/6cfe7ee6c38f7eda013c65c3c015d2ca2d535302))
* grafico dell'altezza dell'onda (48 h) e messaggio quando le maree non sono disponibili ([15d4392](https://github.com/ziobob94/fishlog-client/commit/15d4392d3c5366a7c0e4d78900f4726a3dd2022a))
* home con meteo in evidenza, mappamondo espandibile e confronto con 3bmeteo ([20ddc84](https://github.com/ziobob94/fishlog-client/commit/20ddc840d918c6736433d15b1459feda1f1c9e99))
* Home riorganizzata (scheda Adesso unica, scorciatoie in una riga, due colonne su desktop) e saluto di Fishy ([#168](https://github.com/ziobob94/fishlog-client/issues/168)) ([55833e5](https://github.com/ziobob94/fishlog-client/commit/55833e562c2b99f5a802749f9686b3e1b1c90ea4))
* **home:** attività dei pesci in una scheda separata dal meteo ([#195](https://github.com/ziobob94/fishlog-client/issues/195)) ([caff84c](https://github.com/ziobob94/fishlog-client/commit/caff84cd37abf7d574def8b515b23aab11763605))
* **home:** attività dei pesci nella Home e nelle schede delle località ([#159](https://github.com/ziobob94/fishlog-client/issues/159)) ([bc3c229](https://github.com/ziobob94/fishlog-client/commit/bc3c229bad86fddb8da5b6a5280dbab63bbfd5f3))
* **home:** badge meteo compatto più leggibile ([e400550](https://github.com/ziobob94/fishlog-client/commit/e400550c9afd35d544ba763211ef5f62b1863e19))
* **home:** dettaglio meteo al tap su previsioni orarie, icona e temperatura; rimuove il link Apri meteo e mare ([#193](https://github.com/ziobob94/fishlog-client/issues/193)) ([6e86cf2](https://github.com/ziobob94/fishlog-client/commit/6e86cf2b1c5c3c7df253937a280022c5a7a2694e))
* **home:** dettaglio orario al tap sui riquadri meteo (vento, pressione, onda, pioggia) ([7d8c7fa](https://github.com/ziobob94/fishlog-client/commit/7d8c7fac406744f381ddad1d87c8d4b6a32dc223))
* **home:** hero condizioni live e hub raggruppato ([1f20f6e](https://github.com/ziobob94/fishlog-client/commit/1f20f6ee6e12250db1793555848ab6028d3afdf5))
* **home:** home con zone, Oggi in mare, sezioni con CTA e footer ricco ([ad2924c](https://github.com/ziobob94/fishlog-client/commit/ad2924ca3159a9e70e6b9ab768a6641230729a88))
* **home:** mappamondo con le tue pescate (d3-geo + world-atlas), logo che segue il tema ([8612c6e](https://github.com/ziobob94/fishlog-client/commit/8612c6ee671290a6e9827bdaa3935eedf130cb71))
* **home:** meteo e «Le tue pescate» ad accordion con stato ricordato ([6621905](https://github.com/ziobob94/fishlog-client/commit/6621905a14fdffbb8feb090a47508a151e42bc6c))
* **home:** riassetto di legenda, suggerimento ed elenco uscite sotto la mappa ([db553a2](https://github.com/ziobob94/fishlog-client/commit/db553a21b334da1cc08c33b8e433ee09af21bdfc))
* **home:** riga uscita in corso con durata e catture; «Amici» solo con richieste in attesa (mockup 78) ([4a430f5](https://github.com/ziobob94/fishlog-client/commit/4a430f5ec206bec999217e923e31c009ecd0bcb7))
* **home:** sezione «Le mie località» con preferite, gestione, aggiunta e stella nel Meteo ([#154](https://github.com/ziobob94/fishlog-client/issues/154)) ([d746dd3](https://github.com/ziobob94/fishlog-client/commit/d746dd3d3285c38beeed87b0ed80128270f37636))
* **home:** sezioni principali community, market, specie e footer compatto ([3c62f14](https://github.com/ziobob94/fishlog-client/commit/3c62f14d481dc4f24922cff5be37a024ea8fa098))
* **home:** striscia oraria meteo scorrevole fino a 7 giorni con separatore del giorno ([b632521](https://github.com/ziobob94/fishlog-client/commit/b63252157dfce0540622f214630283670aa19431))
* **i18n:** implement Italian localization for authentication and session views ([7ea5a03](https://github.com/ziobob94/fishlog-client/commit/7ea5a03675a9a2991ab16b28b83673997e9355be))
* input luogo unico con suggerimenti, posizione e scelta su mappa; nomi in italiano/latino ([1bdcf57](https://github.com/ziobob94/fishlog-client/commit/1bdcf57bda349f9c8ce1aa713633c891c6b3ab15))
* luoghi con Google (Places, Geocoding, Maps) in tutti i campi, regione e coordinate coerenti; fix foglio mappa che si chiudeva con due dita ([44a1151](https://github.com/ziobob94/fishlog-client/commit/44a1151f78c830da592437e65ce9e263f28e3e1d))
* market in 3 tab distinte (Annunci / Negozi / eBay) ([b7d683a](https://github.com/ziobob94/fishlog-client/commit/b7d683a1b648479152355481790b9955b0d36e1c))
* **market:** caricamento del documento di verifica nel percorso venditore e vista admin ([de6b9eb](https://github.com/ziobob94/fishlog-client/commit/de6b9eb4644b9e170daa06beeeed16c2ccd8b789))
* **market:** logo del negozio (carica, scheda negozio e vetrina), commenti rifiniti ([a254ddf](https://github.com/ziobob94/fishlog-client/commit/a254ddf7d1d0021aacdfbda38062141f488e5530))
* **market:** percorso venditore (richiesta, stato verifica, configura negozio) ([538dce7](https://github.com/ziobob94/fishlog-client/commit/538dce74f23a8b42a7fea05a73bfe793238c5a46))
* **market:** percorso venditore per privati senza P.IVA, documenti o verifica; i negozi restano verificati ([ed62a49](https://github.com/ziobob94/fishlog-client/commit/ed62a49b4545d9ec45b034a275783403dabb227a))
* **market:** scheda «Vicino a te» con negozi di pesca ed esche ([#202](https://github.com/ziobob94/fishlog-client/issues/202)) ([67dcd74](https://github.com/ziobob94/fishlog-client/commit/67dcd749160662ee064b9b5e0a3ca36ddf24aec5))
* **market:** senza verifica «Vendi» porta al percorso venditore ([45375ef](https://github.com/ziobob94/fishlog-client/commit/45375ef106a7e67ee0f2c36b330264d59bb93edb))
* meteo 7/15 giorni, dettaglio del giorno, icone WMO e attività dei pesci ([3bcae9e](https://github.com/ziobob94/fishlog-client/commit/3bcae9e7cea4275ac30ff3eba306f6ee7c58fd11))
* meteo di uscita e Home dal server (/api/weather) invece di Open-Meteo diretto ([2ca5cac](https://github.com/ziobob94/fishlog-client/commit/2ca5cac4d3febe04089a051660556ed6def399d0))
* meteo ora per ora continuo con alba e tramonto, fix dettaglio di oggi ([18cffe9](https://github.com/ziobob94/fishlog-client/commit/18cffe96a18cbd11ea5f549d00467d40190e5fb6))
* **meteo:** alba e tramonto in Ora per ora come barretta gialla con icona e orario ([b8f9255](https://github.com/ziobob94/fishlog-client/commit/b8f92551a8dd194d55b8d63af8d57741d97e5531))
* **meteo:** attribuzione e fonte ICON-2I nel pannello meteo ([5bb59db](https://github.com/ziobob94/fishlog-client/commit/5bb59dbf80695c738603422f396338005ab5166a))
* **meteo:** Confronta le previsioni in fondo alla pagina ([458bad9](https://github.com/ziobob94/fishlog-client/commit/458bad9fa2f3365aa0b5171fa2348f81972e6388))
* **meteo:** dato considerato fresco per 10 minuti invece di 15 ([5db8bbf](https://github.com/ziobob94/fishlog-client/commit/5db8bbf3502bee1c997f04fbdb8f4ce2334cc341))
* **meteo:** grafici onde e maree scorrevoli e nuovo grafico della pressione ([08575ec](https://github.com/ziobob94/fishlog-client/commit/08575ec22b4b4412d8d67bfbc118011ff723cbb7))
* **meteo:** icone di alba e tramonto al posto delle parole nel colpo d'occhio ([333fb3c](https://github.com/ziobob94/fishlog-client/commit/333fb3c2618bbf982823023a66b4696c40c513de))
* **meteo:** il tap su ore e riquadri apre la pagina di dettaglio meteo invece del modale ([#198](https://github.com/ziobob94/fishlog-client/issues/198)) ([6f2d0d5](https://github.com/ziobob94/fishlog-client/commit/6f2d0d57ddddccb8874584194bd4ca6aede902ea))
* modifica/eliminazione messaggi, larghezza minima bubble, chat senza riquadro ([095fd07](https://github.com/ziobob94/fishlog-client/commit/095fd07ba8baec267546dfcb49c856db3abaaf36))
* mostra stato verifica negozio in profilo, market e admin ([6140a2e](https://github.com/ziobob94/fishlog-client/commit/6140a2e9d659acdfcd8d52acdd5e241c982c8e12))
* **nav:** nuova home, bottom nav e sezioni market/chat/stats ([6edb34f](https://github.com/ziobob94/fishlog-client/commit/6edb34f37db2685af289b370596a61d185f07919))
* normativa con fonte citata + restyle scheda specie ([2b46995](https://github.com/ziobob94/fishlog-client/commit/2b4699581ee9b95f1825b610bd92059f23726a46))
* **notifiche:** il tap sull'avatar apre il profilo dell'utente ([#125](https://github.com/ziobob94/fishlog-client/issues/125)) ([aae810a](https://github.com/ziobob94/fishlog-client/commit/aae810abb1901e5b2540eec824da98fa8c84f539))
* numeri del profilo cliccabili e pagina classifica catture ([32177dc](https://github.com/ziobob94/fishlog-client/commit/32177dcd9cd0fadda04d6640c6bcb41408b43b29))
* **offline:** coda offline con IndexedDB e notifiche toast ([1882aec](https://github.com/ziobob94/fishlog-client/commit/1882aecbba8d3b2cb18b00776c2a7792198acaf7))
* ora per ora fino a 7 giorni (un giorno alla volta) e previsioni a 15 giorni con fonte dichiarata ([487c767](https://github.com/ziobob94/fishlog-client/commit/487c767969a806b5ef9f33bdfaf30fb9e92ddf3f))
* pannello Meteo e mare (pagina /meteo, scheda Home, cache offline, quota Google in Admin) ([ab64821](https://github.com/ziobob94/fishlog-client/commit/ab6482174f5167473e7351efd36dcac641cef5f9))
* **places:** suggerimenti Google con priorità ai luoghi vicini al punto scelto o al centro mappa ([#174](https://github.com/ziobob94/fishlog-client/issues/174)) ([b7b4cc0](https://github.com/ziobob94/fishlog-client/commit/b7b4cc040b197deb7ee4b0d05bdf6ed7dc83b608))
* **posts:** #hashtag cliccabili e feed filtrato per tag ([#144](https://github.com/ziobob94/fishlog-client/issues/144)) ([52786c4](https://github.com/ziobob94/fishlog-client/commit/52786c495927e9ace84dfc7c4a8a8aff9a566c2f)), closes [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag) [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag)
* **post:** sfondo sfocato per foto che non riempiono la larghezza ([#119](https://github.com/ziobob94/fishlog-client/issues/119)) ([8beeed9](https://github.com/ziobob94/fishlog-client/commit/8beeed9fa87c1e25f57cc7b37705458d024ced77))
* preferiti nella lista chat e divisori tra le righe ([76f8db1](https://github.com/ziobob94/fishlog-client/commit/76f8db14cd3afbcdf6c8a3b3e866d3326ca514dc))
* scheda meteo Home ad accordion, mappamondo come in origine ([849a3be](https://github.com/ziobob94/fishlog-client/commit/849a3bedaaa97537b0cad4b9e94d1df7bff3f85e))
* scheda meteo Home completa solo a mappamondo espanso, altrimenti compatta ([4588284](https://github.com/ziobob94/fishlog-client/commit/4588284859685a3cc10f517543be708ceb7130c4))
* scheda specie pubblica con calendario ed esche dai dati reali ([7f76645](https://github.com/ziobob94/fishlog-client/commit/7f766459c91457e85c6d616cebc8028ed7fd4902))
* **sessione:** salva dentro ogni sezione di «Dati dell'uscita», senza barra Annulla/Aggiorna ([#149](https://github.com/ziobob94/fishlog-client/issues/149)) ([76cb9bf](https://github.com/ziobob94/fishlog-client/commit/76cb9bfb9ebed7c1f976f53d687b8846be371c0b))
* **sessioni:** uscite di più giorni con giorno di fine, senza soglia di durata ([#173](https://github.com/ziobob94/fishlog-client/issues/173)) ([e361bf2](https://github.com/ziobob94/fishlog-client/commit/e361bf2e44a0c39c07b2f15d0598db3c876cd035))
* **sessions:** cattura a voce raggiungibile da ogni pagina ([#155](https://github.com/ziobob94/fishlog-client/issues/155)) ([05c0905](https://github.com/ziobob94/fishlog-client/commit/05c090577a5fbd4a0084b721a692d1ac99a08498))
* **sessions:** catture a voce in coda quando il servizio AI è al limite ([#156](https://github.com/ziobob94/fishlog-client/issues/156)) ([795f023](https://github.com/ziobob94/fishlog-client/commit/795f0238e37ded940675ecce28a0a90e923bff92))
* **sessions:** condividi un'uscita con un link pubblico ([#183](https://github.com/ziobob94/fishlog-client/issues/183)) ([489bca2](https://github.com/ziobob94/fishlog-client/commit/489bca221f907943bb098012730406ad29dca5fc))
* **sessions:** registra catture a voce nell'uscita in corso ([#153](https://github.com/ziobob94/fishlog-client/issues/153)) ([d3a7115](https://github.com/ziobob94/fishlog-client/commit/d3a7115ab46e25bd9eff739da1f82afbafdf0380))
* **session:** uscita in corso v2, pillole Modifica/Riepilogo e barra Fishy + Chiudi ([#181](https://github.com/ziobob94/fishlog-client/issues/181)) ([5d29c0f](https://github.com/ziobob94/fishlog-client/commit/5d29c0f85ed49b0aded1e91f04d0cd5f8caf61b3))
* **session:** uscita in corso, azioni sotto «Aggiungi cattura» e Fishy che ascolta subito ([#184](https://github.com/ziobob94/fishlog-client/issues/184)) ([56b9cfd](https://github.com/ziobob94/fishlog-client/commit/56b9cfdb8b693363a43e9d6d398c34b949b2bfaf))
* sistema di movimento (token, transizioni di pagina, toast, fogli, dialoghi, like, pull to refresh) ([8e9b9d1](https://github.com/ziobob94/fishlog-client/commit/8e9b9d1f2e655876fde19cf81c603d66e0baca95))
* **social:** «Nascondi commenti» quando i commenti sono aperti ([#143](https://github.com/ziobob94/fishlog-client/issues/143)) ([688287a](https://github.com/ziobob94/fishlog-client/commit/688287aac2e88f6fcedce80a93c9439c21b98ca1))
* **social:** contatori mi piace e commenti accanto alle azioni ([71f6285](https://github.com/ziobob94/fishlog-client/commit/71f6285f9418b005253faa77893d075f0b56f448))
* **social:** feed e bacheca personale basati sui post ([2204cf3](https://github.com/ziobob94/fishlog-client/commit/2204cf3bdac81725439206e59f159d91b7644632))
* **social:** like, risposte e reazioni ai commenti ([60bffac](https://github.com/ziobob94/fishlog-client/commit/60bffac22194a42bd1f0102cbc29917ef29b1007))
* sondaggio opzionale sulle preferenze market + sezione profilo ([dcc0978](https://github.com/ziobob94/fishlog-client/commit/dcc09782f2c35c3a6c7ad075c288104a09e2e3ed))
* **species:** crediti foto e fallback se l'immagine esterna non carica ([#146](https://github.com/ziobob94/fishlog-client/issues/146)) ([7d27c06](https://github.com/ziobob94/fishlog-client/commit/7d27c06cab88b8ec86d82a5d337666af379f1374))
* **species:** la ricerca mostra l'alias trovato ([#148](https://github.com/ziobob94/fishlog-client/issues/148)) ([083ad3d](https://github.com/ziobob94/fishlog-client/commit/083ad3d2aa2fe1e0a770c8191c9dc96fa9c3c587))
* **storie:** gesti stile Instagram nel visualizzatore (tap, pausa, swipe tra utenti, swipe giù) ([afaa037](https://github.com/ziobob94/fishlog-client/commit/afaa037cbc3115d21131bb7cacb7c2521320af64))
* suggeritore attrezzatura dai dati reali (filtri su scheda specie) ([9d01d0f](https://github.com/ziobob94/fishlog-client/commit/9d01d0f1c19e69f745111dfed673d8116bad54bf))
* tab "Negozi" nel market e vetrina pubblica di un negozio ([6019aeb](https://github.com/ziobob94/fishlog-client/commit/6019aeb2a8cae883f2f601d6bb4c5c7abef85b67))
* tab eBay per prima nel market (provvisorio) ([f0cd08b](https://github.com/ziobob94/fishlog-client/commit/f0cd08b3d95dc036835bd4ade96f75204d1ae345))
* tasto «Aggiorna» nella scheda meteo della Home ([3318ea1](https://github.com/ziobob94/fishlog-client/commit/3318ea12c0c1979e6c914cf607e73e4e80936f97))
* tasto Installa app (PWA manifest, service worker, prompt Android e istruzioni iOS) ([#10](https://github.com/ziobob94/fishlog-client/issues/10)) ([018d366](https://github.com/ziobob94/fishlog-client/commit/018d366b156763b9632ec9f0678f4ab520b12c30))
* tutte le mappe su Google Maps (Home e dettaglio), controlli sotto la mappa, avviso se manca la chiave; rimosso MapLibre/Esri ([95a6757](https://github.com/ziobob94/fishlog-client/commit/95a6757963403de06e684a7ec518f4c100c60ad1))
* **uscite:** aggiungi e modifica catture su uscita conclusa, form a sezioni Principali/Altri dettagli ([2e9f0e1](https://github.com/ziobob94/fishlog-client/commit/2e9f0e18f028462c04ab450eb05b1c6a51f86991))
* UserAvatar con anello storia e tocco storia o profilo ([a96ba92](https://github.com/ziobob94/fishlog-client/commit/a96ba92b2a58200a3fce8bc305138c96afecf60f))
* versione semplice dell'app (fasi 1-9) ([#207](https://github.com/ziobob94/fishlog-client/issues/207)) ([cefeb78](https://github.com/ziobob94/fishlog-client/commit/cefeb78843bc7d0d587ad82b43732365dbc38434))
* visibilità annunci, privacy messaggi dal Market, azioni a icone, visualizzazioni uniche ([9f4bee5](https://github.com/ziobob94/fishlog-client/commit/9f4bee524107cc927a4aa2d9fcc0a64bd004a7a6))
* **weather:** aggiunge la rosa dei venti al blocco Adesso ([#190](https://github.com/ziobob94/fishlog-client/issues/190)) ([b3ade09](https://github.com/ziobob94/fishlog-client/commit/b3ade096c58fc9faa12ce6d9c1124a33375e0216))
* **weather:** mostra i nomi dei venti (Tramontana, Grecale, ...) sulla rosa ([#192](https://github.com/ziobob94/fishlog-client/issues/192)) ([748f14e](https://github.com/ziobob94/fishlog-client/commit/748f14e2ad6d167d49533413b45fa548b656bef9))
* **weather:** pulsante «Usa la mia posizione» nella scheda meteo della Home ([#191](https://github.com/ziobob94/fishlog-client/issues/191)) ([907c605](https://github.com/ziobob94/fishlog-client/commit/907c6056aa9856a8160e71e3d83bab82ee43fb21))
* **weather:** storia e dettagli dei venti sulla rosa ([#197](https://github.com/ziobob94/fishlog-client/issues/197)) ([3533dcf](https://github.com/ziobob94/fishlog-client/commit/3533dcf108a16e7da11323a20bea886d168fb3e5))
* widget "Oggi dove sei" in home (condizioni live) ([bb73e0a](https://github.com/ziobob94/fishlog-client/commit/bb73e0a199e71f919c1a39354e48ee089dd050bf))

# [1.2.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.1.0...client-v1.2.0) (2026-12-29)


### Bug Fixes

* **a11y:** bersagli di tocco ≥ 44 px su intestazione, Feed, reazioni, filtri, visore, foto, audio e chat ([47a2ea8](https://github.com/ziobob94/fishlog-client/commit/47a2ea8af5daa37d3eb48f456ce05eb872adab32))
* aggiorna la lista chat in realtime alla ricezione di un messaggio ([2604ac7](https://github.com/ziobob94/fishlog-client/commit/2604ac7b4e49bae861bfa1c4a63c29c6560565c2))
* Aggiungi filtri per data e posizione nella vista feed ([3a5021d](https://github.com/ziobob94/fishlog-client/commit/3a5021d4205ea5e5c61a8d88ad6192638f7e059f))
* aggiungi padding alla header della chat e migliora la gestione dei messaggi ([e4b7029](https://github.com/ziobob94/fishlog-client/commit/e4b7029fab6eac8d94a1273d22677e31e54558b0))
* allineamento messaggi, separatori di giornata, bolle più compatte ([42a6e17](https://github.com/ziobob94/fishlog-client/commit/42a6e174091af3f97c6682e1bd431230b1bee1aa))
* animazioni pagina visibili anche con Riduci movimento, transizione tra i tab del Market, visualizzazioni mostrate nel dettaglio annuncio ([192bb36](https://github.com/ziobob94/fishlog-client/commit/192bb36e85fbc81db40abe4bf2d29a1d367273aa))
* **assistant:** Fishy si usa con un tocco (tocca per parlare, tocca per inviare) ([#158](https://github.com/ziobob94/fishlog-client/issues/158)) ([0580e7a](https://github.com/ziobob94/fishlog-client/commit/0580e7afc51c8434f5c1bb6e2333aed01122fe70))
* azioni dell'annuncio compatte e allineate a destra, pill di stato senza freccia sovrapposta ([5d1f1bf](https://github.com/ziobob94/fishlog-client/commit/5d1f1bf7555747db45f09ef052c7fd02560d79bb))
* badge eBay poco leggibile sopra le foto chiare ([4f430b1](https://github.com/ziobob94/fishlog-client/commit/4f430b1e0c347a7920fd549af75540781a1a28df))
* badge stato richiesta va su due righe nella lista amici suggeriti ([4e96751](https://github.com/ziobob94/fishlog-client/commit/4e96751b4449ec5b0ac9eb242a1bd3c3c5d70d41))
* barra di navigazione inferiore più compatta (altezza e safe-area) ([daa14b6](https://github.com/ziobob94/fishlog-client/commit/daa14b6bcde68190a86715fc293278e1bbe353d3))
* bottone rimozione amico come icona con conferma, overflow righe liste ([1096d89](https://github.com/ziobob94/fishlog-client/commit/1096d89cf07b4de9c8587c4f4fb8e92650a19fd7))
* campo di testo di Fishy non più schiacciato da «Invia»; foglio entro il viewport con tastiera ([#179](https://github.com/ziobob94/fishlog-client/issues/179)) ([9a5e13e](https://github.com/ziobob94/fishlog-client/commit/9a5e13e11880ac0324db5867868bde6e07a355b7))
* chat a tutta altezza invece di calcolo vh approssimato ([41f9231](https://github.com/ziobob94/fishlog-client/commit/41f9231d1e9cb0caa9e263e78af3d88f3d1442db))
* **chat:** blocca lo scroll del documento nelle viste a scroll interno ([2f1209f](https://github.com/ziobob94/fishlog-client/commit/2f1209f3e9fed235251dc2ea2d8f5bb801955fb6))
* **chat:** il vocale parte al primo tocco (stato play legato agli eventi dell'audio) ([39fc6f7](https://github.com/ziobob94/fishlog-client/commit/39fc6f7ededaac16e539d0b35b1606428dd41712))
* **chat:** vincola l'altezza delle viste fullHeight così scorre solo la lista messaggi ([d695e08](https://github.com/ziobob94/fishlog-client/commit/d695e080248c14181e68c6de8329ab6e6ec4dc47))
* checkbox attrezzatura del sondaggio market rese illeggibili dallo stile globale label ([095a9d3](https://github.com/ziobob94/fishlog-client/commit/095a9d33402ce411ae50d4a7132bcd7ed3cd65a1))
* comment out new session link in sidebar ([11ecfa2](https://github.com/ziobob94/fishlog-client/commit/11ecfa2ff38e3f79a01feece9af867a1fb028d3e))
* conteggi della Classifica (media delle catture, uscite e catture nel podio) ([8543224](https://github.com/ziobob94/fishlog-client/commit/85432244d16c40d0d62bec15012ad7449317041f))
* conteggio visualizzazioni storie ([2f7b635](https://github.com/ziobob94/fishlog-client/commit/2f7b63510b6898ac78437741377aa383848fd532))
* correzioni dal report QA (contrasto, traduzioni, 429, banner cookie, Fishy, tono, testo grande) ([#199](https://github.com/ziobob94/fishlog-client/issues/199)) ([d0598d0](https://github.com/ziobob94/fishlog-client/commit/d0598d03fa92a637af568ee3e03e667128e251a5))
* **feed:** badge chat tagliato in cima all'intestazione ([ae03295](https://github.com/ziobob94/fishlog-client/commit/ae0329507184f329aea6929545cc7f04003051df))
* filtri e paginazione dei risultati eBay nel market ([14e6bd0](https://github.com/ziobob94/fishlog-client/commit/14e6bd01a4e9bf4d0cc81a5565943216cd1ca69e))
* **fishy:** evita testo ripetuto nel riconoscimento vocale su Android ([#180](https://github.com/ziobob94/fishlog-client/issues/180)) ([774ecbd](https://github.com/ziobob94/fishlog-client/commit/774ecbd8f6bb84ce11e889487c8fbb59fa4cc9d3))
* **fishy:** mascotte statica allineata al mockup (pesce a sinistra con esca ambra) ([#171](https://github.com/ziobob94/fishlog-client/issues/171)) ([9959686](https://github.com/ziobob94/fishlog-client/commit/99596862c619f8f4807b14799a22873e8c386087))
* **fishy:** nasconde «da completare» quando peso o misura sono stati inseriti ([#178](https://github.com/ziobob94/fishlog-client/issues/178)) ([aefa5b3](https://github.com/ziobob94/fishlog-client/commit/aefa5b310d9b6a63855472bf27e1d38d7646b404))
* **fishy:** non aprire il microfono all'apertura del foglio, solo dopo il primo ascolto ([#185](https://github.com/ziobob94/fishlog-client/issues/185)) ([b0ac002](https://github.com/ziobob94/fishlog-client/commit/b0ac002c8595c37820c9cf93537b71587b84beb9))
* **fishy:** un solo permesso microfono per foglio su iOS e timer dall'audio acceso ([#182](https://github.com/ziobob94/fishlog-client/issues/182)) ([0093c36](https://github.com/ziobob94/fishlog-client/commit/0093c3633e0423cbb8c42d8cf9438a88fa89a323))
* **forms:** collega etichette e campi, caselle e radio con dimensione propria, hover link accessibile ([705c06f](https://github.com/ziobob94/fishlog-client/commit/705c06f8526cfaee1d96c4725a08eb3e9e6b6343))
* **home:** il mappamondo torna visibile (larghezza a 0 nella griglia dell'accordion) ([1620b82](https://github.com/ziobob94/fishlog-client/commit/1620b82b8d1cf3491be77c5d5d4f963ade3bf6f8)), closes [#107](https://github.com/ziobob94/fishlog-client/issues/107)
* **home:** rimuove il pulsante «Espandi» dal mappamondo ([d6df6fe](https://github.com/ziobob94/fishlog-client/commit/d6df6fe25c1ace6a8fb6c3ca9953738fc8639fa7))
* **home:** rimuove la striscia «Stai guardando…» dal blocco meteo ([#194](https://github.com/ziobob94/fishlog-client/issues/194)) ([c5ad581](https://github.com/ziobob94/fishlog-client/commit/c5ad581583fe9ca42ff7d72718dc2edddd791a63))
* **home:** spazio uniforme tra i blocchi del meteo aperto ([f968610](https://github.com/ziobob94/fishlog-client/commit/f968610595a65fadb70a582a3d1e077d8f77ab28))
* **i18n:** «Social» al posto di «Community» in noGroupsNote ([25ab812](https://github.com/ziobob94/fishlog-client/commit/25ab8125791d91d44cffec650753b02118bcb7f5))
* icona chat a bolla ovunque (il Social usava l'aeroplanino) ([ebbc228](https://github.com/ziobob94/fishlog-client/commit/ebbc22893cbfdbdfaa30c3c8d6144f9f0b1bd904))
* la scheda attività dei pesci non compare senza dati mare ([#169](https://github.com/ziobob94/fishlog-client/issues/169)) ([17bf042](https://github.com/ziobob94/fishlog-client/commit/17bf04209496c2b9c2d0ae41479e39f516410152))
* la tab bar arriva al bordo nelle viste a scroll interno (Social, Chat) ([eecfbc9](https://github.com/ziobob94/fishlog-client/commit/eecfbc96ebf7c6001ffa01480ae790b00be3b64f))
* layout chat (input coperto dal menu) e link Market mancante in sidebar ([c1a5095](https://github.com/ziobob94/fishlog-client/commit/c1a5095fbd2a090f1b3705cdf9fe05bce3313298))
* **layout:** rispetta safe-area in alto e in basso nel menu laterale ([ffa16e3](https://github.com/ziobob94/fishlog-client/commit/ffa16e3ba9ac45b5b3adeb5e1a9c1e69d40f1bf6))
* le animazioni tornano su mobile con l'impostazione «Animazioni complete» ([ca7b97f](https://github.com/ziobob94/fishlog-client/commit/ca7b97f66eed2a4f28dc8d861c0b2627e635c9d9))
* le notifiche di like/commento aprono il post collegato ([#115](https://github.com/ziobob94/fishlog-client/issues/115)) ([221c1d3](https://github.com/ziobob94/fishlog-client/commit/221c1d3810ec7e0af70abe5ee858adafebcd504b))
* le pagine a tutta larghezza non vengono più tagliate ai bordi (contenitore delle transizioni) ([a38c5fa](https://github.com/ziobob94/fishlog-client/commit/a38c5fa5b58fde248ef8a0b80d15da7023628ecc))
* lista luoghi con tastiera aperta in alto, intera e scorrevole ([#172](https://github.com/ziobob94/fishlog-client/issues/172)) ([4b25125](https://github.com/ziobob94/fishlog-client/commit/4b25125ee41cbf620820b4af44c69916f6db428d))
* loader Google Maps non duplica i tag dopo un errore, pulsante Riprova senza ricaricare la pagina ([108f3f5](https://github.com/ziobob94/fishlog-client/commit/108f3f57931c427de2a2808cb31c3d583258be35))
* loader Google Maps singleton con callback, errore 'script vuoto' distinto dal blocco di rete (referrer), debug aggiornato ([db766f2](https://github.com/ziobob94/fishlog-client/commit/db766f28f27d82423e59f5a6c3549f32b69c3701))
* mappamondo della Home come prima dell'espansione (compatto, senza «Espandi») ([6140be0](https://github.com/ziobob94/fishlog-client/commit/6140be0b67743d583d0d92fa3c157bcc5676b726))
* **market:** «Vicino a te» crashava per il Map oscurato; errore mappa separato dalla lista ([#204](https://github.com/ziobob94/fishlog-client/issues/204)) ([235267f](https://github.com/ziobob94/fishlog-client/commit/235267fc853b6f2b8ce6f577a5a2f9c0d169a4ca))
* **market:** «Vicino a te» solo negozi di articoli da pesca ed esche ([#205](https://github.com/ziobob94/fishlog-client/issues/205)) ([6baa473](https://github.com/ziobob94/fishlog-client/commit/6baa4737642906b2d9b884c2854bbafb7dd1b3ef))
* **market:** annuncio mai più pagina vuota, stato di errore e venditore assente ([24911c3](https://github.com/ziobob94/fishlog-client/commit/24911c3419ef6d36659160ac80e22713d97706c4))
* **market:** errori specifici nella scheda «Vicino a te» (chiave, dominio, API, fatturazione) ([#203](https://github.com/ziobob94/fishlog-client/issues/203)) ([d3e4939](https://github.com/ziobob94/fishlog-client/commit/d3e4939230d792905c982a1b7b0aa724476eb341))
* **market:** top bar fissa durante lo scroll su mobile ([22e269b](https://github.com/ziobob94/fishlog-client/commit/22e269b87ad4a2a3e7e074c6870637541db2e0ee))
* **media:** metro graduato solo sui placeholder, non sulle foto reali ([b4e19e1](https://github.com/ziobob94/fishlog-client/commit/b4e19e1d0b38b7111d82bed25354e69ae8b67986))
* **menu:** chiudi i menu a comparsa con tap fuori ed Esc ([b120c78](https://github.com/ziobob94/fishlog-client/commit/b120c7892083cdae06abc92623e11bcc1f836a3b))
* **meteo:** allinea la pagina Meteo al mockup 56 (riquadri con icone, badge modello, colpo d'occhio a due colonne, confronto prima delle ore) ([4f1b7e4](https://github.com/ziobob94/fishlog-client/commit/4f1b7e46c052fc583f10df6c7631d700f4122c55))
* **meteo:** etichette dei giorni e valori massimo/minimo non si sovrappongono nei grafici scorrevoli ([7cc503c](https://github.com/ziobob94/fishlog-client/commit/7cc503cd60c916b21161c12f4b20aaec69ea8da9))
* **meteo:** icona e orario di alba/tramonto centrati sulla barretta gialla ([5e70995](https://github.com/ziobob94/fishlog-client/commit/5e709957607cab982fd24228d0bc0f50d968f358))
* **meteo:** il separatore di affidabilità sta tra due giorni, senza linea doppia ([8e39e42](https://github.com/ziobob94/fishlog-client/commit/8e39e420a498eee1e813ad38f05eff69f532e4e9))
* **meteo:** ore, giorni e maree come nel mockup 56 ([5901fed](https://github.com/ziobob94/fishlog-client/commit/5901fed5a381b832cf33a5d0933a16141611d3b5))
* **meteo:** ripristina parentesi persa nella risoluzione del merge ([01da7ec](https://github.com/ziobob94/fishlog-client/commit/01da7ec5c903b3d9aeaa15a0932a570d6d938f2c))
* **meteo:** suggerimenti luogo sempre verso il basso e visibili con la tastiera ([2fe683b](https://github.com/ziobob94/fishlog-client/commit/2fe683b7844063818c999b9b249402c5fcc31ca0))
* mostra agli admin il dettaglio errore della ricerca eBay del market ([06c545e](https://github.com/ziobob94/fishlog-client/commit/06c545e77d9080c95f2807f12b4d9646ce6bfd91))
* **motion:** animazioni più affidabili su iOS (comparsa liste, direzione pagina, swipe di sistema, diagnostica fps) ([bd390f7](https://github.com/ziobob94/fishlog-client/commit/bd390f725ae54075bc6bce386d48789f9fff36db))
* **motion:** cambio tab in sequenza, senza sovrapposizione delle pagine ([6d2fede](https://github.com/ziobob94/fishlog-client/commit/6d2fedea2433531d1920d9c6f6fe5058dda19ad3))
* **nav:** menu hamburger di nuovo disponibile su mobile (Home e intestazioni delle schermate principali) ([95f7901](https://github.com/ziobob94/fishlog-client/commit/95f79017762feaa8d3db573973231b92dd6df428))
* pannello notifiche fuori schermo su mobile ([d62b97a](https://github.com/ziobob94/fishlog-client/commit/d62b97a51fbaab95e050cabaad5ebb780abfde00))
* pesci probabili, con soli dati di stagione niente «Molto probabile» ([d6999f5](https://github.com/ziobob94/fishlog-client/commit/d6999f54f60c884891b122c8fa4a7bfbb00df6c9))
* posizione attivabile dalla Home e mappamondo espanso a tutto schermo ([8bffe6a](https://github.com/ziobob94/fishlog-client/commit/8bffe6a2745bb48f438a1168927ef959d1f307ec))
* **post:** rimuove il bordo ridondante sotto l'header nel dettaglio post ([fa25d4a](https://github.com/ziobob94/fishlog-client/commit/fa25d4a92040a62bc52fcc611fc413e4b9d0f531))
* **pwa:** icone di installazione dal nuovo logo (apple-touch-icon, manifest, maskable, favicon) con URL versionati ([4316b28](https://github.com/ziobob94/fishlog-client/commit/4316b28bf2a74d0680ef3fa8dd67994322217b57))
* riduce la fascia vuota sotto la tab bar inferiore ([56f29eb](https://github.com/ziobob94/fishlog-client/commit/56f29eb5b576c68866e316e0205d82cd013efba4))
* riduce lo spazio vuoto sotto la topbar su mobile ([8a0add3](https://github.com/ziobob94/fishlog-client/commit/8a0add3fb4bbbd71a08d0e740a4a9dbb16c29785))
* rimossa l'icona ridondante "nuovo gruppo" dalla lista chat ([5dd89c4](https://github.com/ziobob94/fishlog-client/commit/5dd89c49f463e3b43513d01483f23676c76ab2ff))
* **sessione:** avviso «uscire senza salvare» solo con modifiche reali ([#147](https://github.com/ziobob94/fishlog-client/issues/147)) ([a7c68fc](https://github.com/ziobob94/fishlog-client/commit/a7c68fcf135f8f2c80b5889a1d48292f4e426fa5))
* **session:** metro graduato solo sul placeholder senza foto ([3fd8cef](https://github.com/ziobob94/fishlog-client/commit/3fd8cefc66fe0e3d5d7b0d0a3fedea4d8f32cb4b))
* **session:** mostra le foto intere nel dettaglio uscita e nel feed senza tagliarle ([a75a2cb](https://github.com/ziobob94/fishlog-client/commit/a75a2cb64e435e65100939e985cb91e3872a6521))
* sincronizza il centro notifiche quando la chat viene letta altrove ([719af5c](https://github.com/ziobob94/fishlog-client/commit/719af5ca8b970f45b22db3dbb7a4a9ce201186be))
* **social:** apri i commenti sopra la barra in basso ([26a9ab2](https://github.com/ziobob94/fishlog-client/commit/26a9ab2d36a121abf50af047124c171e242306a6))
* **social:** avatar dei commenti tondo e non schiacciato ([#141](https://github.com/ziobob94/fishlog-client/issues/141)) ([6ea18be](https://github.com/ziobob94/fishlog-client/commit/6ea18be28eec501bfa101c2a4efa09a4907f1446))
* **social:** il feed scorre fino alla barra, senza fascia vuota sopra la bottom nav ([#145](https://github.com/ziobob94/fishlog-client/issues/145)) ([84ba4b5](https://github.com/ziobob94/fishlog-client/commit/84ba4b53a653fd7870985a4902c95ac4fa7d39bb))
* spazio in fondo alla pagina per bottom bar e safe-area, il contenuto non resta coperto ([96a6326](https://github.com/ziobob94/fishlog-client/commit/96a6326876ecc13e4542526d8d409a20808f6b10))
* **storie:** animazione tra utenti e niente schermo vuoto al cambio ([010d8ac](https://github.com/ziobob94/fishlog-client/commit/010d8ac55b32af0a230eceac4f3daf79c307f397))
* **stories:** rende leggibili le CTA su ogni sfondo e non taglia la foto ([677ab74](https://github.com/ziobob94/fishlog-client/commit/677ab740edc4aec3f61e837a34734f392d492a6e))
* string ([78e442d](https://github.com/ziobob94/fishlog-client/commit/78e442d42ffc6f920abef823475de5f545d180fb))
* switch delle tab del market a larghezza piena e segmenti uguali ([d19688a](https://github.com/ziobob94/fishlog-client/commit/d19688a1d527559e5fbe4faf8ecde557eabb1815))
* **ui:** etichette senza emoji in SessionForm, filtro acqua Specie e anteprima chat (icone Lucide) ([c2dbf52](https://github.com/ziobob94/fishlog-client/commit/c2dbf52f5526a0c3b59796111664e441b1b0d814))
* **uscite:** top bar fissa durante lo scroll su mobile ([2cc2592](https://github.com/ziobob94/fishlog-client/commit/2cc25928169f7535d34960f6dc33d832ff363a61))
* vocali illeggibili su alcuni dispositivi (durata 0 / errore) ([db0d006](https://github.com/ziobob94/fishlog-client/commit/db0d006adfbcfe98394c3d44495ad637751f5275))


### Features

* «Confronta con 3bmeteo» una sola volta, in fondo alla pagina Meteo ([7e2d606](https://github.com/ziobob94/fishlog-client/commit/7e2d60673408c8003f5cfb5ea42a4197d5fb51f8))
* «In stagione» e «Tutte» nella ricerca specie ([5d130a7](https://github.com/ziobob94/fishlog-client/commit/5d130a7634fbad7e9c0040d80b178acd5851a20c))
* Aggiungi componente PasswordInput e integra in diverse viste per migliorare la gestione delle password ([5846a71](https://github.com/ziobob94/fishlog-client/commit/5846a71667261b73459868ad6421107f68ef2671))
* Aggiungi funzionalità di auto-compilazione per meteo e condizioni acqua, con miglioramenti UI e messaggi di avviso ([1d8106f](https://github.com/ziobob94/fishlog-client/commit/1d8106ff10bb736c3a2f58fe507d1200c3920c12))
* Aggiungi funzionalità di ricerca e invio richieste di amicizia nella chat ([0ba4adc](https://github.com/ziobob94/fishlog-client/commit/0ba4adc3b18a9dda159d4528946a316f6f609786))
* Aggiungi funzionalità di ricerca per posizione nella vista eventi ([65f7d69](https://github.com/ziobob94/fishlog-client/commit/65f7d69daa6ae69625f2a6df6dd67b7c7e65f773))
* Aggiungi gestione degli errori di caricamento dei chunk e ricarica della pagina ([f2034ce](https://github.com/ziobob94/fishlog-client/commit/f2034ce6b4c2e78795af025bc43826ac34bee43c))
* Aggiungi gestione delle preferenze di notifica nel profilo utente ([9bbb7cc](https://github.com/ziobob94/fishlog-client/commit/9bbb7cc7f5bd1af71fee58edbc67f8e2897382c5))
* Aggiungi gestione delle richieste di amicizia e badge di notifica nel profilo ([f39e2b0](https://github.com/ziobob94/fishlog-client/commit/f39e2b0027cedf4bcf8940605f0ca91bc1e68942))
* Aggiungi margine per i pulsanti OAuth nelle viste di login e registrazione ([0aed136](https://github.com/ziobob94/fishlog-client/commit/0aed136edfe70b80b6603ecd7e0147f999d4a648))
* aggiungi market (annunci P2P, vetrine negozio, fallback eBay) ([cf25ac8](https://github.com/ziobob94/fishlog-client/commit/cf25ac887eb8e94430f2ca7ddae2779e45cf1505))
* Aggiungi messaggio per chat senza amici e stile per i pulsanti OAuth nella pagina di login ([29c11e1](https://github.com/ziobob94/fishlog-client/commit/29c11e186e6702b90bcc0fa6ab0be19f7dba77d8))
* allinea Storie, Post, Negozio, Annuncio, Pesci e FIPSAS al design ([#177](https://github.com/ziobob94/fishlog-client/issues/177)) ([efca596](https://github.com/ziobob94/fishlog-client/commit/efca596fe1ce02f7301e972f03e650d5da13ae92))
* **assistant:** Fishy, assistente vocale generico sempre visibile ([#157](https://github.com/ziobob94/fishlog-client/issues/157)) ([61a180e](https://github.com/ziobob94/fishlog-client/commit/61a180e0ea486b234973c36f1f598bc8e65b7326))
* **auth:** pagine profilo, recupero password e conferma email ([67fca7c](https://github.com/ziobob94/fishlog-client/commit/67fca7c1b29e5a453c3204e493a0c88ba5bfc7c1))
* azioni dell'annuncio come icone sotto la foto, a destra; barra in basso solo per Contatta ([7e97d4d](https://github.com/ziobob94/fishlog-client/commit/7e97d4dcfd68f585cb9398988e4b94759e7e9be2))
* bottom nav mobile con le sezioni principali, nascosta in chat ([9ca1182](https://github.com/ziobob94/fishlog-client/commit/9ca118236317d38f4a597df1e1ada8e5028b162c))
* **catture:** mostra le foto delle catture in dettaglio, riepilogo e uscita in corso ([ff64d52](https://github.com/ziobob94/fishlog-client/commit/ff64d5287a17e138c0e33c36f02b3de2dd9fb240))
* centro notifiche realtime e fix badge amicizie/chat ([a07343a](https://github.com/ziobob94/fishlog-client/commit/a07343a15859b15029e808882e6c88144ae41494))
* chat completa - orario, media, file, posizione, vocali ([f30f4c7](https://github.com/ziobob94/fishlog-client/commit/f30f4c7de64bfd173f231f0cdf05f6f63fdc26e6))
* chat di gruppo (client) ([957e017](https://github.com/ziobob94/fishlog-client/commit/957e01780c8ca179f138ff6a7b4e5dfe5584c985))
* **chat:** vocali con velocità x1,5/x2, seek sull'onda e download ([1ec5c02](https://github.com/ziobob94/fishlog-client/commit/1ec5c0242cf249d177c337576520f8d54a1642a6))
* classifica leggera su contenuto pubblico ([cddd0ce](https://github.com/ziobob94/fishlog-client/commit/cddd0ceff07d3e80735a5bd51cec6868daf6e347))
* collegamenti al meteo nella Home (accesso rapido e titolo della scheda) ([4eb445b](https://github.com/ziobob94/fishlog-client/commit/4eb445b2d5f9e9121282ab0c509e4d0214d660fe))
* **design:** classifica con podio e punteggi in mono ([a6c3c7e](https://github.com/ziobob94/fishlog-client/commit/a6c3c7e005a72a5e211ae2b0b966e197658e825c))
* **design:** Dettaglio uscita, Modifica uscita, Specie, Classifica, Accesso, Registrazione, Venditore allineati ai mockup; iniziali a due lettere ([9524222](https://github.com/ziobob94/fishlog-client/commit/9524222f8ef1dc9a248e6f675bbc8a6e39433592))
* **design:** filtri uscite a chip, sezioni numerate del form, chat e specie rifiniti ([aeab4fe](https://github.com/ziobob94/fishlog-client/commit/aeab4fe73277a637016fcb279a0a30af38db1645))
* **design:** fondamenta, guscio e componenti distintivi del restyling ([08696f2](https://github.com/ziobob94/fishlog-client/commit/08696f2c491e2ef756a7b1079a564ab70b51de26))
* **design:** intestazioni per schermata, Uscite, Chat, Amici, Nuovo gruppo, Nuovo annuncio, Home e Profilo allineati al design ([bf06e68](https://github.com/ziobob94/fishlog-client/commit/bf06e687dbfdeb63f0efe052b60a433330d677ce))
* **design:** Nuovo post con uscita collegata e cattura in evidenza, cornice a metro sui post ([ed30374](https://github.com/ziobob94/fishlog-client/commit/ed30374366b7549cad8cb5d635cb13cbb4e5ae23))
* **design:** pagina Notifiche con gruppi, azioni sulle richieste e nuovi tipi ([f32ffae](https://github.com/ziobob94/fishlog-client/commit/f32ffaed208b9bee66d6116a1cbb29f3a5e551d4))
* **design:** restyling Accesso e Registrazione con isobate e galleggiante ([1f88319](https://github.com/ziobob94/fishlog-client/commit/1f88319e1426d998f22b950c9a3e3b3aa4f46e1e))
* **design:** restyling Amici e Gruppi ([1063696](https://github.com/ziobob94/fishlog-client/commit/106369668a68867b74d30a5c601b9d0c662ed5aa))
* **design:** restyling Chat (lista, conversazione, allegati) e Market (testata, chip, filtri, card, dettaglio annuncio) ([9296367](https://github.com/ziobob94/fishlog-client/commit/929636768faca1da0249f68c0f7be5a4cc3c178d))
* **design:** restyling dettaglio uscita, card community/market, colori testo accessibili ([eebcd90](https://github.com/ziobob94/fishlog-client/commit/eebcd90178218e6f6636f00cbbaefbcb7de651cc))
* **design:** restyling Home, Uscite e card uscita; testo scuro sui riempimenti ocean ([af6eadf](https://github.com/ziobob94/fishlog-client/commit/af6eadfbe1fbe2fa4d713e112869d622f5c498f4))
* **design:** scelta tema a segmenti nel profilo ([cf254d3](https://github.com/ziobob94/fishlog-client/commit/cf254d39427f3d0f91941ba6fdfdc0e3cf9996cf))
* **design:** statistiche con grafico per mese e specie più catturate ([30a7153](https://github.com/ziobob94/fishlog-client/commit/30a7153cfc7ec233a761e6c1b8fecabc431f956b))
* **design:** tab e icone a 44 px, focus visibile, reduced-motion, tab Market riordinate ([470a91e](https://github.com/ziobob94/fishlog-client/commit/470a91e7df2a1ff8b473371b00dd147ba0090a54))
* diagnostica animazioni in Profilo (impostazioni, preferenza di sistema, prova di transizione CSS, build) ([54c5946](https://github.com/ziobob94/fishlog-client/commit/54c594690aa594a47e66016abd06f84dc5eeec84))
* elimina singola notifica o svuota il centro notifiche ([2e92340](https://github.com/ziobob94/fishlog-client/commit/2e92340f9a0da3df73b26096301681fe44b2bc3c))
* errori di Google Maps diagnosticabili (chiave, referrer, API, fatturazione, script bloccato, timeout) in UI e console ([3ba5e3c](https://github.com/ziobob94/fishlog-client/commit/3ba5e3c6e02b0231996345454bc8390efe80e414))
* **fishy:** foglio allineato alle board 73 e 74 (stato vuoto, pulsante, testata, luogo mancante, stati) ([#176](https://github.com/ziobob94/fishlog-client/issues/176)) ([79f6399](https://github.com/ziobob94/fishlog-client/commit/79f6399eaaa2476e6e16f0bbed9b5f1691615af8))
* **fishy:** restyling di Fishy: mascotte, pulsante a stati e foglio ([#160](https://github.com/ziobob94/fishlog-client/issues/160)) ([3702df9](https://github.com/ziobob94/fishlog-client/commit/3702df92d82f0b051c1362518571a4e2eb1c7e76))
* **foto:** converti le foto in WebP compresso prima dell'upload ([6947a97](https://github.com/ziobob94/fishlog-client/commit/6947a972429867c501e08b22a2a9f594f5dc052f))
* **gare:** formato FIPSAS surf casting: prova, iscritti, sorteggio, pesatura, classifiche, stampa ([#151](https://github.com/ziobob94/fishlog-client/issues/151)) ([d573b6f](https://github.com/ziobob94/fishlog-client/commit/d573b6f400b03ce842bb9cd1d941aacfbf575f18))
* **gare:** voce Gare nel menu laterale e negli accessi rapidi della Home ([#152](https://github.com/ziobob94/fishlog-client/issues/152)) ([6cfe7ee](https://github.com/ziobob94/fishlog-client/commit/6cfe7ee6c38f7eda013c65c3c015d2ca2d535302))
* grafico dell'altezza dell'onda (48 h) e messaggio quando le maree non sono disponibili ([15d4392](https://github.com/ziobob94/fishlog-client/commit/15d4392d3c5366a7c0e4d78900f4726a3dd2022a))
* home con meteo in evidenza, mappamondo espandibile e confronto con 3bmeteo ([20ddc84](https://github.com/ziobob94/fishlog-client/commit/20ddc840d918c6736433d15b1459feda1f1c9e99))
* Home riorganizzata (scheda Adesso unica, scorciatoie in una riga, due colonne su desktop) e saluto di Fishy ([#168](https://github.com/ziobob94/fishlog-client/issues/168)) ([55833e5](https://github.com/ziobob94/fishlog-client/commit/55833e562c2b99f5a802749f9686b3e1b1c90ea4))
* **home:** attività dei pesci in una scheda separata dal meteo ([#195](https://github.com/ziobob94/fishlog-client/issues/195)) ([caff84c](https://github.com/ziobob94/fishlog-client/commit/caff84cd37abf7d574def8b515b23aab11763605))
* **home:** attività dei pesci nella Home e nelle schede delle località ([#159](https://github.com/ziobob94/fishlog-client/issues/159)) ([bc3c229](https://github.com/ziobob94/fishlog-client/commit/bc3c229bad86fddb8da5b6a5280dbab63bbfd5f3))
* **home:** badge meteo compatto più leggibile ([e400550](https://github.com/ziobob94/fishlog-client/commit/e400550c9afd35d544ba763211ef5f62b1863e19))
* **home:** dettaglio meteo al tap su previsioni orarie, icona e temperatura; rimuove il link Apri meteo e mare ([#193](https://github.com/ziobob94/fishlog-client/issues/193)) ([6e86cf2](https://github.com/ziobob94/fishlog-client/commit/6e86cf2b1c5c3c7df253937a280022c5a7a2694e))
* **home:** dettaglio orario al tap sui riquadri meteo (vento, pressione, onda, pioggia) ([7d8c7fa](https://github.com/ziobob94/fishlog-client/commit/7d8c7fac406744f381ddad1d87c8d4b6a32dc223))
* **home:** hero condizioni live e hub raggruppato ([1f20f6e](https://github.com/ziobob94/fishlog-client/commit/1f20f6ee6e12250db1793555848ab6028d3afdf5))
* **home:** home con zone, Oggi in mare, sezioni con CTA e footer ricco ([ad2924c](https://github.com/ziobob94/fishlog-client/commit/ad2924ca3159a9e70e6b9ab768a6641230729a88))
* **home:** mappamondo con le tue pescate (d3-geo + world-atlas), logo che segue il tema ([8612c6e](https://github.com/ziobob94/fishlog-client/commit/8612c6ee671290a6e9827bdaa3935eedf130cb71))
* **home:** meteo e «Le tue pescate» ad accordion con stato ricordato ([6621905](https://github.com/ziobob94/fishlog-client/commit/6621905a14fdffbb8feb090a47508a151e42bc6c))
* **home:** riassetto di legenda, suggerimento ed elenco uscite sotto la mappa ([db553a2](https://github.com/ziobob94/fishlog-client/commit/db553a21b334da1cc08c33b8e433ee09af21bdfc))
* **home:** riga uscita in corso con durata e catture; «Amici» solo con richieste in attesa (mockup 78) ([4a430f5](https://github.com/ziobob94/fishlog-client/commit/4a430f5ec206bec999217e923e31c009ecd0bcb7))
* **home:** sezione «Le mie località» con preferite, gestione, aggiunta e stella nel Meteo ([#154](https://github.com/ziobob94/fishlog-client/issues/154)) ([d746dd3](https://github.com/ziobob94/fishlog-client/commit/d746dd3d3285c38beeed87b0ed80128270f37636))
* **home:** sezioni principali community, market, specie e footer compatto ([3c62f14](https://github.com/ziobob94/fishlog-client/commit/3c62f14d481dc4f24922cff5be37a024ea8fa098))
* **home:** striscia oraria meteo scorrevole fino a 7 giorni con separatore del giorno ([b632521](https://github.com/ziobob94/fishlog-client/commit/b63252157dfce0540622f214630283670aa19431))
* **i18n:** implement Italian localization for authentication and session views ([7ea5a03](https://github.com/ziobob94/fishlog-client/commit/7ea5a03675a9a2991ab16b28b83673997e9355be))
* input luogo unico con suggerimenti, posizione e scelta su mappa; nomi in italiano/latino ([1bdcf57](https://github.com/ziobob94/fishlog-client/commit/1bdcf57bda349f9c8ce1aa713633c891c6b3ab15))
* luoghi con Google (Places, Geocoding, Maps) in tutti i campi, regione e coordinate coerenti; fix foglio mappa che si chiudeva con due dita ([44a1151](https://github.com/ziobob94/fishlog-client/commit/44a1151f78c830da592437e65ce9e263f28e3e1d))
* market in 3 tab distinte (Annunci / Negozi / eBay) ([b7d683a](https://github.com/ziobob94/fishlog-client/commit/b7d683a1b648479152355481790b9955b0d36e1c))
* **market:** caricamento del documento di verifica nel percorso venditore e vista admin ([de6b9eb](https://github.com/ziobob94/fishlog-client/commit/de6b9eb4644b9e170daa06beeeed16c2ccd8b789))
* **market:** logo del negozio (carica, scheda negozio e vetrina), commenti rifiniti ([a254ddf](https://github.com/ziobob94/fishlog-client/commit/a254ddf7d1d0021aacdfbda38062141f488e5530))
* **market:** percorso venditore (richiesta, stato verifica, configura negozio) ([538dce7](https://github.com/ziobob94/fishlog-client/commit/538dce74f23a8b42a7fea05a73bfe793238c5a46))
* **market:** percorso venditore per privati senza P.IVA, documenti o verifica; i negozi restano verificati ([ed62a49](https://github.com/ziobob94/fishlog-client/commit/ed62a49b4545d9ec45b034a275783403dabb227a))
* **market:** scheda «Vicino a te» con negozi di pesca ed esche ([#202](https://github.com/ziobob94/fishlog-client/issues/202)) ([67dcd74](https://github.com/ziobob94/fishlog-client/commit/67dcd749160662ee064b9b5e0a3ca36ddf24aec5))
* **market:** senza verifica «Vendi» porta al percorso venditore ([45375ef](https://github.com/ziobob94/fishlog-client/commit/45375ef106a7e67ee0f2c36b330264d59bb93edb))
* meteo 7/15 giorni, dettaglio del giorno, icone WMO e attività dei pesci ([3bcae9e](https://github.com/ziobob94/fishlog-client/commit/3bcae9e7cea4275ac30ff3eba306f6ee7c58fd11))
* meteo di uscita e Home dal server (/api/weather) invece di Open-Meteo diretto ([2ca5cac](https://github.com/ziobob94/fishlog-client/commit/2ca5cac4d3febe04089a051660556ed6def399d0))
* meteo ora per ora continuo con alba e tramonto, fix dettaglio di oggi ([18cffe9](https://github.com/ziobob94/fishlog-client/commit/18cffe96a18cbd11ea5f549d00467d40190e5fb6))
* **meteo:** alba e tramonto in Ora per ora come barretta gialla con icona e orario ([b8f9255](https://github.com/ziobob94/fishlog-client/commit/b8f92551a8dd194d55b8d63af8d57741d97e5531))
* **meteo:** attribuzione e fonte ICON-2I nel pannello meteo ([5bb59db](https://github.com/ziobob94/fishlog-client/commit/5bb59dbf80695c738603422f396338005ab5166a))
* **meteo:** Confronta le previsioni in fondo alla pagina ([458bad9](https://github.com/ziobob94/fishlog-client/commit/458bad9fa2f3365aa0b5171fa2348f81972e6388))
* **meteo:** dato considerato fresco per 10 minuti invece di 15 ([5db8bbf](https://github.com/ziobob94/fishlog-client/commit/5db8bbf3502bee1c997f04fbdb8f4ce2334cc341))
* **meteo:** grafici onde e maree scorrevoli e nuovo grafico della pressione ([08575ec](https://github.com/ziobob94/fishlog-client/commit/08575ec22b4b4412d8d67bfbc118011ff723cbb7))
* **meteo:** icone di alba e tramonto al posto delle parole nel colpo d'occhio ([333fb3c](https://github.com/ziobob94/fishlog-client/commit/333fb3c2618bbf982823023a66b4696c40c513de))
* **meteo:** il tap su ore e riquadri apre la pagina di dettaglio meteo invece del modale ([#198](https://github.com/ziobob94/fishlog-client/issues/198)) ([6f2d0d5](https://github.com/ziobob94/fishlog-client/commit/6f2d0d57ddddccb8874584194bd4ca6aede902ea))
* modifica/eliminazione messaggi, larghezza minima bubble, chat senza riquadro ([095fd07](https://github.com/ziobob94/fishlog-client/commit/095fd07ba8baec267546dfcb49c856db3abaaf36))
* mostra stato verifica negozio in profilo, market e admin ([6140a2e](https://github.com/ziobob94/fishlog-client/commit/6140a2e9d659acdfcd8d52acdd5e241c982c8e12))
* **nav:** nuova home, bottom nav e sezioni market/chat/stats ([6edb34f](https://github.com/ziobob94/fishlog-client/commit/6edb34f37db2685af289b370596a61d185f07919))
* normativa con fonte citata + restyle scheda specie ([2b46995](https://github.com/ziobob94/fishlog-client/commit/2b4699581ee9b95f1825b610bd92059f23726a46))
* **notifiche:** il tap sull'avatar apre il profilo dell'utente ([#125](https://github.com/ziobob94/fishlog-client/issues/125)) ([aae810a](https://github.com/ziobob94/fishlog-client/commit/aae810abb1901e5b2540eec824da98fa8c84f539))
* numeri del profilo cliccabili e pagina classifica catture ([32177dc](https://github.com/ziobob94/fishlog-client/commit/32177dcd9cd0fadda04d6640c6bcb41408b43b29))
* **offline:** coda offline con IndexedDB e notifiche toast ([1882aec](https://github.com/ziobob94/fishlog-client/commit/1882aecbba8d3b2cb18b00776c2a7792198acaf7))
* ora per ora fino a 7 giorni (un giorno alla volta) e previsioni a 15 giorni con fonte dichiarata ([487c767](https://github.com/ziobob94/fishlog-client/commit/487c767969a806b5ef9f33bdfaf30fb9e92ddf3f))
* pannello Meteo e mare (pagina /meteo, scheda Home, cache offline, quota Google in Admin) ([ab64821](https://github.com/ziobob94/fishlog-client/commit/ab6482174f5167473e7351efd36dcac641cef5f9))
* **places:** suggerimenti Google con priorità ai luoghi vicini al punto scelto o al centro mappa ([#174](https://github.com/ziobob94/fishlog-client/issues/174)) ([b7b4cc0](https://github.com/ziobob94/fishlog-client/commit/b7b4cc040b197deb7ee4b0d05bdf6ed7dc83b608))
* **posts:** #hashtag cliccabili e feed filtrato per tag ([#144](https://github.com/ziobob94/fishlog-client/issues/144)) ([52786c4](https://github.com/ziobob94/fishlog-client/commit/52786c495927e9ace84dfc7c4a8a8aff9a566c2f)), closes [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag) [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag)
* **post:** sfondo sfocato per foto che non riempiono la larghezza ([#119](https://github.com/ziobob94/fishlog-client/issues/119)) ([8beeed9](https://github.com/ziobob94/fishlog-client/commit/8beeed9fa87c1e25f57cc7b37705458d024ced77))
* preferiti nella lista chat e divisori tra le righe ([76f8db1](https://github.com/ziobob94/fishlog-client/commit/76f8db14cd3afbcdf6c8a3b3e866d3326ca514dc))
* scheda meteo Home ad accordion, mappamondo come in origine ([849a3be](https://github.com/ziobob94/fishlog-client/commit/849a3bedaaa97537b0cad4b9e94d1df7bff3f85e))
* scheda meteo Home completa solo a mappamondo espanso, altrimenti compatta ([4588284](https://github.com/ziobob94/fishlog-client/commit/4588284859685a3cc10f517543be708ceb7130c4))
* scheda specie pubblica con calendario ed esche dai dati reali ([7f76645](https://github.com/ziobob94/fishlog-client/commit/7f766459c91457e85c6d616cebc8028ed7fd4902))
* **sessione:** salva dentro ogni sezione di «Dati dell'uscita», senza barra Annulla/Aggiorna ([#149](https://github.com/ziobob94/fishlog-client/issues/149)) ([76cb9bf](https://github.com/ziobob94/fishlog-client/commit/76cb9bfb9ebed7c1f976f53d687b8846be371c0b))
* **sessioni:** uscite di più giorni con giorno di fine, senza soglia di durata ([#173](https://github.com/ziobob94/fishlog-client/issues/173)) ([e361bf2](https://github.com/ziobob94/fishlog-client/commit/e361bf2e44a0c39c07b2f15d0598db3c876cd035))
* **sessions:** cattura a voce raggiungibile da ogni pagina ([#155](https://github.com/ziobob94/fishlog-client/issues/155)) ([05c0905](https://github.com/ziobob94/fishlog-client/commit/05c090577a5fbd4a0084b721a692d1ac99a08498))
* **sessions:** catture a voce in coda quando il servizio AI è al limite ([#156](https://github.com/ziobob94/fishlog-client/issues/156)) ([795f023](https://github.com/ziobob94/fishlog-client/commit/795f0238e37ded940675ecce28a0a90e923bff92))
* **sessions:** condividi un'uscita con un link pubblico ([#183](https://github.com/ziobob94/fishlog-client/issues/183)) ([489bca2](https://github.com/ziobob94/fishlog-client/commit/489bca221f907943bb098012730406ad29dca5fc))
* **sessions:** registra catture a voce nell'uscita in corso ([#153](https://github.com/ziobob94/fishlog-client/issues/153)) ([d3a7115](https://github.com/ziobob94/fishlog-client/commit/d3a7115ab46e25bd9eff739da1f82afbafdf0380))
* **session:** uscita in corso v2, pillole Modifica/Riepilogo e barra Fishy + Chiudi ([#181](https://github.com/ziobob94/fishlog-client/issues/181)) ([5d29c0f](https://github.com/ziobob94/fishlog-client/commit/5d29c0f85ed49b0aded1e91f04d0cd5f8caf61b3))
* **session:** uscita in corso, azioni sotto «Aggiungi cattura» e Fishy che ascolta subito ([#184](https://github.com/ziobob94/fishlog-client/issues/184)) ([56b9cfd](https://github.com/ziobob94/fishlog-client/commit/56b9cfdb8b693363a43e9d6d398c34b949b2bfaf))
* sistema di movimento (token, transizioni di pagina, toast, fogli, dialoghi, like, pull to refresh) ([8e9b9d1](https://github.com/ziobob94/fishlog-client/commit/8e9b9d1f2e655876fde19cf81c603d66e0baca95))
* **social:** «Nascondi commenti» quando i commenti sono aperti ([#143](https://github.com/ziobob94/fishlog-client/issues/143)) ([688287a](https://github.com/ziobob94/fishlog-client/commit/688287aac2e88f6fcedce80a93c9439c21b98ca1))
* **social:** contatori mi piace e commenti accanto alle azioni ([71f6285](https://github.com/ziobob94/fishlog-client/commit/71f6285f9418b005253faa77893d075f0b56f448))
* **social:** feed e bacheca personale basati sui post ([2204cf3](https://github.com/ziobob94/fishlog-client/commit/2204cf3bdac81725439206e59f159d91b7644632))
* **social:** like, risposte e reazioni ai commenti ([60bffac](https://github.com/ziobob94/fishlog-client/commit/60bffac22194a42bd1f0102cbc29917ef29b1007))
* sondaggio opzionale sulle preferenze market + sezione profilo ([dcc0978](https://github.com/ziobob94/fishlog-client/commit/dcc09782f2c35c3a6c7ad075c288104a09e2e3ed))
* **species:** crediti foto e fallback se l'immagine esterna non carica ([#146](https://github.com/ziobob94/fishlog-client/issues/146)) ([7d27c06](https://github.com/ziobob94/fishlog-client/commit/7d27c06cab88b8ec86d82a5d337666af379f1374))
* **species:** la ricerca mostra l'alias trovato ([#148](https://github.com/ziobob94/fishlog-client/issues/148)) ([083ad3d](https://github.com/ziobob94/fishlog-client/commit/083ad3d2aa2fe1e0a770c8191c9dc96fa9c3c587))
* **storie:** gesti stile Instagram nel visualizzatore (tap, pausa, swipe tra utenti, swipe giù) ([afaa037](https://github.com/ziobob94/fishlog-client/commit/afaa037cbc3115d21131bb7cacb7c2521320af64))
* suggeritore attrezzatura dai dati reali (filtri su scheda specie) ([9d01d0f](https://github.com/ziobob94/fishlog-client/commit/9d01d0f1c19e69f745111dfed673d8116bad54bf))
* tab "Negozi" nel market e vetrina pubblica di un negozio ([6019aeb](https://github.com/ziobob94/fishlog-client/commit/6019aeb2a8cae883f2f601d6bb4c5c7abef85b67))
* tab eBay per prima nel market (provvisorio) ([f0cd08b](https://github.com/ziobob94/fishlog-client/commit/f0cd08b3d95dc036835bd4ade96f75204d1ae345))
* tasto «Aggiorna» nella scheda meteo della Home ([3318ea1](https://github.com/ziobob94/fishlog-client/commit/3318ea12c0c1979e6c914cf607e73e4e80936f97))
* tasto Installa app (PWA manifest, service worker, prompt Android e istruzioni iOS) ([#10](https://github.com/ziobob94/fishlog-client/issues/10)) ([018d366](https://github.com/ziobob94/fishlog-client/commit/018d366b156763b9632ec9f0678f4ab520b12c30))
* tutte le mappe su Google Maps (Home e dettaglio), controlli sotto la mappa, avviso se manca la chiave; rimosso MapLibre/Esri ([95a6757](https://github.com/ziobob94/fishlog-client/commit/95a6757963403de06e684a7ec518f4c100c60ad1))
* **uscite:** aggiungi e modifica catture su uscita conclusa, form a sezioni Principali/Altri dettagli ([2e9f0e1](https://github.com/ziobob94/fishlog-client/commit/2e9f0e18f028462c04ab450eb05b1c6a51f86991))
* UserAvatar con anello storia e tocco storia o profilo ([a96ba92](https://github.com/ziobob94/fishlog-client/commit/a96ba92b2a58200a3fce8bc305138c96afecf60f))
* visibilità annunci, privacy messaggi dal Market, azioni a icone, visualizzazioni uniche ([9f4bee5](https://github.com/ziobob94/fishlog-client/commit/9f4bee524107cc927a4aa2d9fcc0a64bd004a7a6))
* **weather:** aggiunge la rosa dei venti al blocco Adesso ([#190](https://github.com/ziobob94/fishlog-client/issues/190)) ([b3ade09](https://github.com/ziobob94/fishlog-client/commit/b3ade096c58fc9faa12ce6d9c1124a33375e0216))
* **weather:** mostra i nomi dei venti (Tramontana, Grecale, ...) sulla rosa ([#192](https://github.com/ziobob94/fishlog-client/issues/192)) ([748f14e](https://github.com/ziobob94/fishlog-client/commit/748f14e2ad6d167d49533413b45fa548b656bef9))
* **weather:** pulsante «Usa la mia posizione» nella scheda meteo della Home ([#191](https://github.com/ziobob94/fishlog-client/issues/191)) ([907c605](https://github.com/ziobob94/fishlog-client/commit/907c6056aa9856a8160e71e3d83bab82ee43fb21))
* **weather:** storia e dettagli dei venti sulla rosa ([#197](https://github.com/ziobob94/fishlog-client/issues/197)) ([3533dcf](https://github.com/ziobob94/fishlog-client/commit/3533dcf108a16e7da11323a20bea886d168fb3e5))
* widget "Oggi dove sei" in home (condizioni live) ([bb73e0a](https://github.com/ziobob94/fishlog-client/commit/bb73e0a199e71f919c1a39354e48ee089dd050bf))

# [1.2.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.1.0...client-v1.2.0) (2026-12-29)


### Bug Fixes

* **a11y:** bersagli di tocco ≥ 44 px su intestazione, Feed, reazioni, filtri, visore, foto, audio e chat ([47a2ea8](https://github.com/ziobob94/fishlog-client/commit/47a2ea8af5daa37d3eb48f456ce05eb872adab32))
* aggiorna la lista chat in realtime alla ricezione di un messaggio ([2604ac7](https://github.com/ziobob94/fishlog-client/commit/2604ac7b4e49bae861bfa1c4a63c29c6560565c2))
* Aggiungi filtri per data e posizione nella vista feed ([3a5021d](https://github.com/ziobob94/fishlog-client/commit/3a5021d4205ea5e5c61a8d88ad6192638f7e059f))
* aggiungi padding alla header della chat e migliora la gestione dei messaggi ([e4b7029](https://github.com/ziobob94/fishlog-client/commit/e4b7029fab6eac8d94a1273d22677e31e54558b0))
* allineamento messaggi, separatori di giornata, bolle più compatte ([42a6e17](https://github.com/ziobob94/fishlog-client/commit/42a6e174091af3f97c6682e1bd431230b1bee1aa))
* animazioni pagina visibili anche con Riduci movimento, transizione tra i tab del Market, visualizzazioni mostrate nel dettaglio annuncio ([192bb36](https://github.com/ziobob94/fishlog-client/commit/192bb36e85fbc81db40abe4bf2d29a1d367273aa))
* **assistant:** Fishy si usa con un tocco (tocca per parlare, tocca per inviare) ([#158](https://github.com/ziobob94/fishlog-client/issues/158)) ([0580e7a](https://github.com/ziobob94/fishlog-client/commit/0580e7afc51c8434f5c1bb6e2333aed01122fe70))
* azioni dell'annuncio compatte e allineate a destra, pill di stato senza freccia sovrapposta ([5d1f1bf](https://github.com/ziobob94/fishlog-client/commit/5d1f1bf7555747db45f09ef052c7fd02560d79bb))
* badge eBay poco leggibile sopra le foto chiare ([4f430b1](https://github.com/ziobob94/fishlog-client/commit/4f430b1e0c347a7920fd549af75540781a1a28df))
* badge stato richiesta va su due righe nella lista amici suggeriti ([4e96751](https://github.com/ziobob94/fishlog-client/commit/4e96751b4449ec5b0ac9eb242a1bd3c3c5d70d41))
* barra di navigazione inferiore più compatta (altezza e safe-area) ([daa14b6](https://github.com/ziobob94/fishlog-client/commit/daa14b6bcde68190a86715fc293278e1bbe353d3))
* bottone rimozione amico come icona con conferma, overflow righe liste ([1096d89](https://github.com/ziobob94/fishlog-client/commit/1096d89cf07b4de9c8587c4f4fb8e92650a19fd7))
* campo di testo di Fishy non più schiacciato da «Invia»; foglio entro il viewport con tastiera ([#179](https://github.com/ziobob94/fishlog-client/issues/179)) ([9a5e13e](https://github.com/ziobob94/fishlog-client/commit/9a5e13e11880ac0324db5867868bde6e07a355b7))
* chat a tutta altezza invece di calcolo vh approssimato ([41f9231](https://github.com/ziobob94/fishlog-client/commit/41f9231d1e9cb0caa9e263e78af3d88f3d1442db))
* **chat:** blocca lo scroll del documento nelle viste a scroll interno ([2f1209f](https://github.com/ziobob94/fishlog-client/commit/2f1209f3e9fed235251dc2ea2d8f5bb801955fb6))
* **chat:** il vocale parte al primo tocco (stato play legato agli eventi dell'audio) ([39fc6f7](https://github.com/ziobob94/fishlog-client/commit/39fc6f7ededaac16e539d0b35b1606428dd41712))
* **chat:** vincola l'altezza delle viste fullHeight così scorre solo la lista messaggi ([d695e08](https://github.com/ziobob94/fishlog-client/commit/d695e080248c14181e68c6de8329ab6e6ec4dc47))
* checkbox attrezzatura del sondaggio market rese illeggibili dallo stile globale label ([095a9d3](https://github.com/ziobob94/fishlog-client/commit/095a9d33402ce411ae50d4a7132bcd7ed3cd65a1))
* comment out new session link in sidebar ([11ecfa2](https://github.com/ziobob94/fishlog-client/commit/11ecfa2ff38e3f79a01feece9af867a1fb028d3e))
* conteggi della Classifica (media delle catture, uscite e catture nel podio) ([8543224](https://github.com/ziobob94/fishlog-client/commit/85432244d16c40d0d62bec15012ad7449317041f))
* conteggio visualizzazioni storie ([2f7b635](https://github.com/ziobob94/fishlog-client/commit/2f7b63510b6898ac78437741377aa383848fd532))
* correzioni dal report QA (contrasto, traduzioni, 429, banner cookie, Fishy, tono, testo grande) ([#199](https://github.com/ziobob94/fishlog-client/issues/199)) ([d0598d0](https://github.com/ziobob94/fishlog-client/commit/d0598d03fa92a637af568ee3e03e667128e251a5))
* **feed:** badge chat tagliato in cima all'intestazione ([ae03295](https://github.com/ziobob94/fishlog-client/commit/ae0329507184f329aea6929545cc7f04003051df))
* filtri e paginazione dei risultati eBay nel market ([14e6bd0](https://github.com/ziobob94/fishlog-client/commit/14e6bd01a4e9bf4d0cc81a5565943216cd1ca69e))
* **fishy:** evita testo ripetuto nel riconoscimento vocale su Android ([#180](https://github.com/ziobob94/fishlog-client/issues/180)) ([774ecbd](https://github.com/ziobob94/fishlog-client/commit/774ecbd8f6bb84ce11e889487c8fbb59fa4cc9d3))
* **fishy:** mascotte statica allineata al mockup (pesce a sinistra con esca ambra) ([#171](https://github.com/ziobob94/fishlog-client/issues/171)) ([9959686](https://github.com/ziobob94/fishlog-client/commit/99596862c619f8f4807b14799a22873e8c386087))
* **fishy:** nasconde «da completare» quando peso o misura sono stati inseriti ([#178](https://github.com/ziobob94/fishlog-client/issues/178)) ([aefa5b3](https://github.com/ziobob94/fishlog-client/commit/aefa5b310d9b6a63855472bf27e1d38d7646b404))
* **fishy:** non aprire il microfono all'apertura del foglio, solo dopo il primo ascolto ([#185](https://github.com/ziobob94/fishlog-client/issues/185)) ([b0ac002](https://github.com/ziobob94/fishlog-client/commit/b0ac002c8595c37820c9cf93537b71587b84beb9))
* **fishy:** un solo permesso microfono per foglio su iOS e timer dall'audio acceso ([#182](https://github.com/ziobob94/fishlog-client/issues/182)) ([0093c36](https://github.com/ziobob94/fishlog-client/commit/0093c3633e0423cbb8c42d8cf9438a88fa89a323))
* **forms:** collega etichette e campi, caselle e radio con dimensione propria, hover link accessibile ([705c06f](https://github.com/ziobob94/fishlog-client/commit/705c06f8526cfaee1d96c4725a08eb3e9e6b6343))
* **home:** il mappamondo torna visibile (larghezza a 0 nella griglia dell'accordion) ([1620b82](https://github.com/ziobob94/fishlog-client/commit/1620b82b8d1cf3491be77c5d5d4f963ade3bf6f8)), closes [#107](https://github.com/ziobob94/fishlog-client/issues/107)
* **home:** rimuove il pulsante «Espandi» dal mappamondo ([d6df6fe](https://github.com/ziobob94/fishlog-client/commit/d6df6fe25c1ace6a8fb6c3ca9953738fc8639fa7))
* **home:** rimuove la striscia «Stai guardando…» dal blocco meteo ([#194](https://github.com/ziobob94/fishlog-client/issues/194)) ([c5ad581](https://github.com/ziobob94/fishlog-client/commit/c5ad581583fe9ca42ff7d72718dc2edddd791a63))
* **home:** spazio uniforme tra i blocchi del meteo aperto ([f968610](https://github.com/ziobob94/fishlog-client/commit/f968610595a65fadb70a582a3d1e077d8f77ab28))
* **i18n:** «Social» al posto di «Community» in noGroupsNote ([25ab812](https://github.com/ziobob94/fishlog-client/commit/25ab8125791d91d44cffec650753b02118bcb7f5))
* icona chat a bolla ovunque (il Social usava l'aeroplanino) ([ebbc228](https://github.com/ziobob94/fishlog-client/commit/ebbc22893cbfdbdfaa30c3c8d6144f9f0b1bd904))
* la scheda attività dei pesci non compare senza dati mare ([#169](https://github.com/ziobob94/fishlog-client/issues/169)) ([17bf042](https://github.com/ziobob94/fishlog-client/commit/17bf04209496c2b9c2d0ae41479e39f516410152))
* la tab bar arriva al bordo nelle viste a scroll interno (Social, Chat) ([eecfbc9](https://github.com/ziobob94/fishlog-client/commit/eecfbc96ebf7c6001ffa01480ae790b00be3b64f))
* layout chat (input coperto dal menu) e link Market mancante in sidebar ([c1a5095](https://github.com/ziobob94/fishlog-client/commit/c1a5095fbd2a090f1b3705cdf9fe05bce3313298))
* **layout:** rispetta safe-area in alto e in basso nel menu laterale ([ffa16e3](https://github.com/ziobob94/fishlog-client/commit/ffa16e3ba9ac45b5b3adeb5e1a9c1e69d40f1bf6))
* le animazioni tornano su mobile con l'impostazione «Animazioni complete» ([ca7b97f](https://github.com/ziobob94/fishlog-client/commit/ca7b97f66eed2a4f28dc8d861c0b2627e635c9d9))
* le notifiche di like/commento aprono il post collegato ([#115](https://github.com/ziobob94/fishlog-client/issues/115)) ([221c1d3](https://github.com/ziobob94/fishlog-client/commit/221c1d3810ec7e0af70abe5ee858adafebcd504b))
* le pagine a tutta larghezza non vengono più tagliate ai bordi (contenitore delle transizioni) ([a38c5fa](https://github.com/ziobob94/fishlog-client/commit/a38c5fa5b58fde248ef8a0b80d15da7023628ecc))
* lista luoghi con tastiera aperta in alto, intera e scorrevole ([#172](https://github.com/ziobob94/fishlog-client/issues/172)) ([4b25125](https://github.com/ziobob94/fishlog-client/commit/4b25125ee41cbf620820b4af44c69916f6db428d))
* loader Google Maps non duplica i tag dopo un errore, pulsante Riprova senza ricaricare la pagina ([108f3f5](https://github.com/ziobob94/fishlog-client/commit/108f3f57931c427de2a2808cb31c3d583258be35))
* loader Google Maps singleton con callback, errore 'script vuoto' distinto dal blocco di rete (referrer), debug aggiornato ([db766f2](https://github.com/ziobob94/fishlog-client/commit/db766f28f27d82423e59f5a6c3549f32b69c3701))
* mappamondo della Home come prima dell'espansione (compatto, senza «Espandi») ([6140be0](https://github.com/ziobob94/fishlog-client/commit/6140be0b67743d583d0d92fa3c157bcc5676b726))
* **market:** «Vicino a te» crashava per il Map oscurato; errore mappa separato dalla lista ([#204](https://github.com/ziobob94/fishlog-client/issues/204)) ([235267f](https://github.com/ziobob94/fishlog-client/commit/235267fc853b6f2b8ce6f577a5a2f9c0d169a4ca))
* **market:** annuncio mai più pagina vuota, stato di errore e venditore assente ([24911c3](https://github.com/ziobob94/fishlog-client/commit/24911c3419ef6d36659160ac80e22713d97706c4))
* **market:** errori specifici nella scheda «Vicino a te» (chiave, dominio, API, fatturazione) ([#203](https://github.com/ziobob94/fishlog-client/issues/203)) ([d3e4939](https://github.com/ziobob94/fishlog-client/commit/d3e4939230d792905c982a1b7b0aa724476eb341))
* **market:** top bar fissa durante lo scroll su mobile ([22e269b](https://github.com/ziobob94/fishlog-client/commit/22e269b87ad4a2a3e7e074c6870637541db2e0ee))
* **media:** metro graduato solo sui placeholder, non sulle foto reali ([b4e19e1](https://github.com/ziobob94/fishlog-client/commit/b4e19e1d0b38b7111d82bed25354e69ae8b67986))
* **menu:** chiudi i menu a comparsa con tap fuori ed Esc ([b120c78](https://github.com/ziobob94/fishlog-client/commit/b120c7892083cdae06abc92623e11bcc1f836a3b))
* **meteo:** allinea la pagina Meteo al mockup 56 (riquadri con icone, badge modello, colpo d'occhio a due colonne, confronto prima delle ore) ([4f1b7e4](https://github.com/ziobob94/fishlog-client/commit/4f1b7e46c052fc583f10df6c7631d700f4122c55))
* **meteo:** etichette dei giorni e valori massimo/minimo non si sovrappongono nei grafici scorrevoli ([7cc503c](https://github.com/ziobob94/fishlog-client/commit/7cc503cd60c916b21161c12f4b20aaec69ea8da9))
* **meteo:** icona e orario di alba/tramonto centrati sulla barretta gialla ([5e70995](https://github.com/ziobob94/fishlog-client/commit/5e709957607cab982fd24228d0bc0f50d968f358))
* **meteo:** il separatore di affidabilità sta tra due giorni, senza linea doppia ([8e39e42](https://github.com/ziobob94/fishlog-client/commit/8e39e420a498eee1e813ad38f05eff69f532e4e9))
* **meteo:** ore, giorni e maree come nel mockup 56 ([5901fed](https://github.com/ziobob94/fishlog-client/commit/5901fed5a381b832cf33a5d0933a16141611d3b5))
* **meteo:** ripristina parentesi persa nella risoluzione del merge ([01da7ec](https://github.com/ziobob94/fishlog-client/commit/01da7ec5c903b3d9aeaa15a0932a570d6d938f2c))
* **meteo:** suggerimenti luogo sempre verso il basso e visibili con la tastiera ([2fe683b](https://github.com/ziobob94/fishlog-client/commit/2fe683b7844063818c999b9b249402c5fcc31ca0))
* mostra agli admin il dettaglio errore della ricerca eBay del market ([06c545e](https://github.com/ziobob94/fishlog-client/commit/06c545e77d9080c95f2807f12b4d9646ce6bfd91))
* **motion:** animazioni più affidabili su iOS (comparsa liste, direzione pagina, swipe di sistema, diagnostica fps) ([bd390f7](https://github.com/ziobob94/fishlog-client/commit/bd390f725ae54075bc6bce386d48789f9fff36db))
* **motion:** cambio tab in sequenza, senza sovrapposizione delle pagine ([6d2fede](https://github.com/ziobob94/fishlog-client/commit/6d2fedea2433531d1920d9c6f6fe5058dda19ad3))
* **nav:** menu hamburger di nuovo disponibile su mobile (Home e intestazioni delle schermate principali) ([95f7901](https://github.com/ziobob94/fishlog-client/commit/95f79017762feaa8d3db573973231b92dd6df428))
* pannello notifiche fuori schermo su mobile ([d62b97a](https://github.com/ziobob94/fishlog-client/commit/d62b97a51fbaab95e050cabaad5ebb780abfde00))
* pesci probabili, con soli dati di stagione niente «Molto probabile» ([d6999f5](https://github.com/ziobob94/fishlog-client/commit/d6999f54f60c884891b122c8fa4a7bfbb00df6c9))
* posizione attivabile dalla Home e mappamondo espanso a tutto schermo ([8bffe6a](https://github.com/ziobob94/fishlog-client/commit/8bffe6a2745bb48f438a1168927ef959d1f307ec))
* **post:** rimuove il bordo ridondante sotto l'header nel dettaglio post ([fa25d4a](https://github.com/ziobob94/fishlog-client/commit/fa25d4a92040a62bc52fcc611fc413e4b9d0f531))
* **pwa:** icone di installazione dal nuovo logo (apple-touch-icon, manifest, maskable, favicon) con URL versionati ([4316b28](https://github.com/ziobob94/fishlog-client/commit/4316b28bf2a74d0680ef3fa8dd67994322217b57))
* riduce la fascia vuota sotto la tab bar inferiore ([56f29eb](https://github.com/ziobob94/fishlog-client/commit/56f29eb5b576c68866e316e0205d82cd013efba4))
* riduce lo spazio vuoto sotto la topbar su mobile ([8a0add3](https://github.com/ziobob94/fishlog-client/commit/8a0add3fb4bbbd71a08d0e740a4a9dbb16c29785))
* rimossa l'icona ridondante "nuovo gruppo" dalla lista chat ([5dd89c4](https://github.com/ziobob94/fishlog-client/commit/5dd89c49f463e3b43513d01483f23676c76ab2ff))
* **sessione:** avviso «uscire senza salvare» solo con modifiche reali ([#147](https://github.com/ziobob94/fishlog-client/issues/147)) ([a7c68fc](https://github.com/ziobob94/fishlog-client/commit/a7c68fcf135f8f2c80b5889a1d48292f4e426fa5))
* **session:** metro graduato solo sul placeholder senza foto ([3fd8cef](https://github.com/ziobob94/fishlog-client/commit/3fd8cefc66fe0e3d5d7b0d0a3fedea4d8f32cb4b))
* **session:** mostra le foto intere nel dettaglio uscita e nel feed senza tagliarle ([a75a2cb](https://github.com/ziobob94/fishlog-client/commit/a75a2cb64e435e65100939e985cb91e3872a6521))
* sincronizza il centro notifiche quando la chat viene letta altrove ([719af5c](https://github.com/ziobob94/fishlog-client/commit/719af5ca8b970f45b22db3dbb7a4a9ce201186be))
* **social:** apri i commenti sopra la barra in basso ([26a9ab2](https://github.com/ziobob94/fishlog-client/commit/26a9ab2d36a121abf50af047124c171e242306a6))
* **social:** avatar dei commenti tondo e non schiacciato ([#141](https://github.com/ziobob94/fishlog-client/issues/141)) ([6ea18be](https://github.com/ziobob94/fishlog-client/commit/6ea18be28eec501bfa101c2a4efa09a4907f1446))
* **social:** il feed scorre fino alla barra, senza fascia vuota sopra la bottom nav ([#145](https://github.com/ziobob94/fishlog-client/issues/145)) ([84ba4b5](https://github.com/ziobob94/fishlog-client/commit/84ba4b53a653fd7870985a4902c95ac4fa7d39bb))
* spazio in fondo alla pagina per bottom bar e safe-area, il contenuto non resta coperto ([96a6326](https://github.com/ziobob94/fishlog-client/commit/96a6326876ecc13e4542526d8d409a20808f6b10))
* **storie:** animazione tra utenti e niente schermo vuoto al cambio ([010d8ac](https://github.com/ziobob94/fishlog-client/commit/010d8ac55b32af0a230eceac4f3daf79c307f397))
* **stories:** rende leggibili le CTA su ogni sfondo e non taglia la foto ([677ab74](https://github.com/ziobob94/fishlog-client/commit/677ab740edc4aec3f61e837a34734f392d492a6e))
* string ([78e442d](https://github.com/ziobob94/fishlog-client/commit/78e442d42ffc6f920abef823475de5f545d180fb))
* switch delle tab del market a larghezza piena e segmenti uguali ([d19688a](https://github.com/ziobob94/fishlog-client/commit/d19688a1d527559e5fbe4faf8ecde557eabb1815))
* **ui:** etichette senza emoji in SessionForm, filtro acqua Specie e anteprima chat (icone Lucide) ([c2dbf52](https://github.com/ziobob94/fishlog-client/commit/c2dbf52f5526a0c3b59796111664e441b1b0d814))
* **uscite:** top bar fissa durante lo scroll su mobile ([2cc2592](https://github.com/ziobob94/fishlog-client/commit/2cc25928169f7535d34960f6dc33d832ff363a61))
* vocali illeggibili su alcuni dispositivi (durata 0 / errore) ([db0d006](https://github.com/ziobob94/fishlog-client/commit/db0d006adfbcfe98394c3d44495ad637751f5275))


### Features

* «Confronta con 3bmeteo» una sola volta, in fondo alla pagina Meteo ([7e2d606](https://github.com/ziobob94/fishlog-client/commit/7e2d60673408c8003f5cfb5ea42a4197d5fb51f8))
* «In stagione» e «Tutte» nella ricerca specie ([5d130a7](https://github.com/ziobob94/fishlog-client/commit/5d130a7634fbad7e9c0040d80b178acd5851a20c))
* Aggiungi componente PasswordInput e integra in diverse viste per migliorare la gestione delle password ([5846a71](https://github.com/ziobob94/fishlog-client/commit/5846a71667261b73459868ad6421107f68ef2671))
* Aggiungi funzionalità di auto-compilazione per meteo e condizioni acqua, con miglioramenti UI e messaggi di avviso ([1d8106f](https://github.com/ziobob94/fishlog-client/commit/1d8106ff10bb736c3a2f58fe507d1200c3920c12))
* Aggiungi funzionalità di ricerca e invio richieste di amicizia nella chat ([0ba4adc](https://github.com/ziobob94/fishlog-client/commit/0ba4adc3b18a9dda159d4528946a316f6f609786))
* Aggiungi funzionalità di ricerca per posizione nella vista eventi ([65f7d69](https://github.com/ziobob94/fishlog-client/commit/65f7d69daa6ae69625f2a6df6dd67b7c7e65f773))
* Aggiungi gestione degli errori di caricamento dei chunk e ricarica della pagina ([f2034ce](https://github.com/ziobob94/fishlog-client/commit/f2034ce6b4c2e78795af025bc43826ac34bee43c))
* Aggiungi gestione delle preferenze di notifica nel profilo utente ([9bbb7cc](https://github.com/ziobob94/fishlog-client/commit/9bbb7cc7f5bd1af71fee58edbc67f8e2897382c5))
* Aggiungi gestione delle richieste di amicizia e badge di notifica nel profilo ([f39e2b0](https://github.com/ziobob94/fishlog-client/commit/f39e2b0027cedf4bcf8940605f0ca91bc1e68942))
* Aggiungi margine per i pulsanti OAuth nelle viste di login e registrazione ([0aed136](https://github.com/ziobob94/fishlog-client/commit/0aed136edfe70b80b6603ecd7e0147f999d4a648))
* aggiungi market (annunci P2P, vetrine negozio, fallback eBay) ([cf25ac8](https://github.com/ziobob94/fishlog-client/commit/cf25ac887eb8e94430f2ca7ddae2779e45cf1505))
* Aggiungi messaggio per chat senza amici e stile per i pulsanti OAuth nella pagina di login ([29c11e1](https://github.com/ziobob94/fishlog-client/commit/29c11e186e6702b90bcc0fa6ab0be19f7dba77d8))
* allinea Storie, Post, Negozio, Annuncio, Pesci e FIPSAS al design ([#177](https://github.com/ziobob94/fishlog-client/issues/177)) ([efca596](https://github.com/ziobob94/fishlog-client/commit/efca596fe1ce02f7301e972f03e650d5da13ae92))
* **assistant:** Fishy, assistente vocale generico sempre visibile ([#157](https://github.com/ziobob94/fishlog-client/issues/157)) ([61a180e](https://github.com/ziobob94/fishlog-client/commit/61a180e0ea486b234973c36f1f598bc8e65b7326))
* **auth:** pagine profilo, recupero password e conferma email ([67fca7c](https://github.com/ziobob94/fishlog-client/commit/67fca7c1b29e5a453c3204e493a0c88ba5bfc7c1))
* azioni dell'annuncio come icone sotto la foto, a destra; barra in basso solo per Contatta ([7e97d4d](https://github.com/ziobob94/fishlog-client/commit/7e97d4dcfd68f585cb9398988e4b94759e7e9be2))
* bottom nav mobile con le sezioni principali, nascosta in chat ([9ca1182](https://github.com/ziobob94/fishlog-client/commit/9ca118236317d38f4a597df1e1ada8e5028b162c))
* **catture:** mostra le foto delle catture in dettaglio, riepilogo e uscita in corso ([ff64d52](https://github.com/ziobob94/fishlog-client/commit/ff64d5287a17e138c0e33c36f02b3de2dd9fb240))
* centro notifiche realtime e fix badge amicizie/chat ([a07343a](https://github.com/ziobob94/fishlog-client/commit/a07343a15859b15029e808882e6c88144ae41494))
* chat completa - orario, media, file, posizione, vocali ([f30f4c7](https://github.com/ziobob94/fishlog-client/commit/f30f4c7de64bfd173f231f0cdf05f6f63fdc26e6))
* chat di gruppo (client) ([957e017](https://github.com/ziobob94/fishlog-client/commit/957e01780c8ca179f138ff6a7b4e5dfe5584c985))
* **chat:** vocali con velocità x1,5/x2, seek sull'onda e download ([1ec5c02](https://github.com/ziobob94/fishlog-client/commit/1ec5c0242cf249d177c337576520f8d54a1642a6))
* classifica leggera su contenuto pubblico ([cddd0ce](https://github.com/ziobob94/fishlog-client/commit/cddd0ceff07d3e80735a5bd51cec6868daf6e347))
* collegamenti al meteo nella Home (accesso rapido e titolo della scheda) ([4eb445b](https://github.com/ziobob94/fishlog-client/commit/4eb445b2d5f9e9121282ab0c509e4d0214d660fe))
* **design:** classifica con podio e punteggi in mono ([a6c3c7e](https://github.com/ziobob94/fishlog-client/commit/a6c3c7e005a72a5e211ae2b0b966e197658e825c))
* **design:** Dettaglio uscita, Modifica uscita, Specie, Classifica, Accesso, Registrazione, Venditore allineati ai mockup; iniziali a due lettere ([9524222](https://github.com/ziobob94/fishlog-client/commit/9524222f8ef1dc9a248e6f675bbc8a6e39433592))
* **design:** filtri uscite a chip, sezioni numerate del form, chat e specie rifiniti ([aeab4fe](https://github.com/ziobob94/fishlog-client/commit/aeab4fe73277a637016fcb279a0a30af38db1645))
* **design:** fondamenta, guscio e componenti distintivi del restyling ([08696f2](https://github.com/ziobob94/fishlog-client/commit/08696f2c491e2ef756a7b1079a564ab70b51de26))
* **design:** intestazioni per schermata, Uscite, Chat, Amici, Nuovo gruppo, Nuovo annuncio, Home e Profilo allineati al design ([bf06e68](https://github.com/ziobob94/fishlog-client/commit/bf06e687dbfdeb63f0efe052b60a433330d677ce))
* **design:** Nuovo post con uscita collegata e cattura in evidenza, cornice a metro sui post ([ed30374](https://github.com/ziobob94/fishlog-client/commit/ed30374366b7549cad8cb5d635cb13cbb4e5ae23))
* **design:** pagina Notifiche con gruppi, azioni sulle richieste e nuovi tipi ([f32ffae](https://github.com/ziobob94/fishlog-client/commit/f32ffaed208b9bee66d6116a1cbb29f3a5e551d4))
* **design:** restyling Accesso e Registrazione con isobate e galleggiante ([1f88319](https://github.com/ziobob94/fishlog-client/commit/1f88319e1426d998f22b950c9a3e3b3aa4f46e1e))
* **design:** restyling Amici e Gruppi ([1063696](https://github.com/ziobob94/fishlog-client/commit/106369668a68867b74d30a5c601b9d0c662ed5aa))
* **design:** restyling Chat (lista, conversazione, allegati) e Market (testata, chip, filtri, card, dettaglio annuncio) ([9296367](https://github.com/ziobob94/fishlog-client/commit/929636768faca1da0249f68c0f7be5a4cc3c178d))
* **design:** restyling dettaglio uscita, card community/market, colori testo accessibili ([eebcd90](https://github.com/ziobob94/fishlog-client/commit/eebcd90178218e6f6636f00cbbaefbcb7de651cc))
* **design:** restyling Home, Uscite e card uscita; testo scuro sui riempimenti ocean ([af6eadf](https://github.com/ziobob94/fishlog-client/commit/af6eadfbe1fbe2fa4d713e112869d622f5c498f4))
* **design:** scelta tema a segmenti nel profilo ([cf254d3](https://github.com/ziobob94/fishlog-client/commit/cf254d39427f3d0f91941ba6fdfdc0e3cf9996cf))
* **design:** statistiche con grafico per mese e specie più catturate ([30a7153](https://github.com/ziobob94/fishlog-client/commit/30a7153cfc7ec233a761e6c1b8fecabc431f956b))
* **design:** tab e icone a 44 px, focus visibile, reduced-motion, tab Market riordinate ([470a91e](https://github.com/ziobob94/fishlog-client/commit/470a91e7df2a1ff8b473371b00dd147ba0090a54))
* diagnostica animazioni in Profilo (impostazioni, preferenza di sistema, prova di transizione CSS, build) ([54c5946](https://github.com/ziobob94/fishlog-client/commit/54c594690aa594a47e66016abd06f84dc5eeec84))
* elimina singola notifica o svuota il centro notifiche ([2e92340](https://github.com/ziobob94/fishlog-client/commit/2e92340f9a0da3df73b26096301681fe44b2bc3c))
* errori di Google Maps diagnosticabili (chiave, referrer, API, fatturazione, script bloccato, timeout) in UI e console ([3ba5e3c](https://github.com/ziobob94/fishlog-client/commit/3ba5e3c6e02b0231996345454bc8390efe80e414))
* **fishy:** foglio allineato alle board 73 e 74 (stato vuoto, pulsante, testata, luogo mancante, stati) ([#176](https://github.com/ziobob94/fishlog-client/issues/176)) ([79f6399](https://github.com/ziobob94/fishlog-client/commit/79f6399eaaa2476e6e16f0bbed9b5f1691615af8))
* **fishy:** restyling di Fishy: mascotte, pulsante a stati e foglio ([#160](https://github.com/ziobob94/fishlog-client/issues/160)) ([3702df9](https://github.com/ziobob94/fishlog-client/commit/3702df92d82f0b051c1362518571a4e2eb1c7e76))
* **foto:** converti le foto in WebP compresso prima dell'upload ([6947a97](https://github.com/ziobob94/fishlog-client/commit/6947a972429867c501e08b22a2a9f594f5dc052f))
* **gare:** formato FIPSAS surf casting: prova, iscritti, sorteggio, pesatura, classifiche, stampa ([#151](https://github.com/ziobob94/fishlog-client/issues/151)) ([d573b6f](https://github.com/ziobob94/fishlog-client/commit/d573b6f400b03ce842bb9cd1d941aacfbf575f18))
* **gare:** voce Gare nel menu laterale e negli accessi rapidi della Home ([#152](https://github.com/ziobob94/fishlog-client/issues/152)) ([6cfe7ee](https://github.com/ziobob94/fishlog-client/commit/6cfe7ee6c38f7eda013c65c3c015d2ca2d535302))
* grafico dell'altezza dell'onda (48 h) e messaggio quando le maree non sono disponibili ([15d4392](https://github.com/ziobob94/fishlog-client/commit/15d4392d3c5366a7c0e4d78900f4726a3dd2022a))
* home con meteo in evidenza, mappamondo espandibile e confronto con 3bmeteo ([20ddc84](https://github.com/ziobob94/fishlog-client/commit/20ddc840d918c6736433d15b1459feda1f1c9e99))
* Home riorganizzata (scheda Adesso unica, scorciatoie in una riga, due colonne su desktop) e saluto di Fishy ([#168](https://github.com/ziobob94/fishlog-client/issues/168)) ([55833e5](https://github.com/ziobob94/fishlog-client/commit/55833e562c2b99f5a802749f9686b3e1b1c90ea4))
* **home:** attività dei pesci in una scheda separata dal meteo ([#195](https://github.com/ziobob94/fishlog-client/issues/195)) ([caff84c](https://github.com/ziobob94/fishlog-client/commit/caff84cd37abf7d574def8b515b23aab11763605))
* **home:** attività dei pesci nella Home e nelle schede delle località ([#159](https://github.com/ziobob94/fishlog-client/issues/159)) ([bc3c229](https://github.com/ziobob94/fishlog-client/commit/bc3c229bad86fddb8da5b6a5280dbab63bbfd5f3))
* **home:** badge meteo compatto più leggibile ([e400550](https://github.com/ziobob94/fishlog-client/commit/e400550c9afd35d544ba763211ef5f62b1863e19))
* **home:** dettaglio meteo al tap su previsioni orarie, icona e temperatura; rimuove il link Apri meteo e mare ([#193](https://github.com/ziobob94/fishlog-client/issues/193)) ([6e86cf2](https://github.com/ziobob94/fishlog-client/commit/6e86cf2b1c5c3c7df253937a280022c5a7a2694e))
* **home:** dettaglio orario al tap sui riquadri meteo (vento, pressione, onda, pioggia) ([7d8c7fa](https://github.com/ziobob94/fishlog-client/commit/7d8c7fac406744f381ddad1d87c8d4b6a32dc223))
* **home:** hero condizioni live e hub raggruppato ([1f20f6e](https://github.com/ziobob94/fishlog-client/commit/1f20f6ee6e12250db1793555848ab6028d3afdf5))
* **home:** home con zone, Oggi in mare, sezioni con CTA e footer ricco ([ad2924c](https://github.com/ziobob94/fishlog-client/commit/ad2924ca3159a9e70e6b9ab768a6641230729a88))
* **home:** mappamondo con le tue pescate (d3-geo + world-atlas), logo che segue il tema ([8612c6e](https://github.com/ziobob94/fishlog-client/commit/8612c6ee671290a6e9827bdaa3935eedf130cb71))
* **home:** meteo e «Le tue pescate» ad accordion con stato ricordato ([6621905](https://github.com/ziobob94/fishlog-client/commit/6621905a14fdffbb8feb090a47508a151e42bc6c))
* **home:** riassetto di legenda, suggerimento ed elenco uscite sotto la mappa ([db553a2](https://github.com/ziobob94/fishlog-client/commit/db553a21b334da1cc08c33b8e433ee09af21bdfc))
* **home:** riga uscita in corso con durata e catture; «Amici» solo con richieste in attesa (mockup 78) ([4a430f5](https://github.com/ziobob94/fishlog-client/commit/4a430f5ec206bec999217e923e31c009ecd0bcb7))
* **home:** sezione «Le mie località» con preferite, gestione, aggiunta e stella nel Meteo ([#154](https://github.com/ziobob94/fishlog-client/issues/154)) ([d746dd3](https://github.com/ziobob94/fishlog-client/commit/d746dd3d3285c38beeed87b0ed80128270f37636))
* **home:** sezioni principali community, market, specie e footer compatto ([3c62f14](https://github.com/ziobob94/fishlog-client/commit/3c62f14d481dc4f24922cff5be37a024ea8fa098))
* **home:** striscia oraria meteo scorrevole fino a 7 giorni con separatore del giorno ([b632521](https://github.com/ziobob94/fishlog-client/commit/b63252157dfce0540622f214630283670aa19431))
* **i18n:** implement Italian localization for authentication and session views ([7ea5a03](https://github.com/ziobob94/fishlog-client/commit/7ea5a03675a9a2991ab16b28b83673997e9355be))
* input luogo unico con suggerimenti, posizione e scelta su mappa; nomi in italiano/latino ([1bdcf57](https://github.com/ziobob94/fishlog-client/commit/1bdcf57bda349f9c8ce1aa713633c891c6b3ab15))
* luoghi con Google (Places, Geocoding, Maps) in tutti i campi, regione e coordinate coerenti; fix foglio mappa che si chiudeva con due dita ([44a1151](https://github.com/ziobob94/fishlog-client/commit/44a1151f78c830da592437e65ce9e263f28e3e1d))
* market in 3 tab distinte (Annunci / Negozi / eBay) ([b7d683a](https://github.com/ziobob94/fishlog-client/commit/b7d683a1b648479152355481790b9955b0d36e1c))
* **market:** caricamento del documento di verifica nel percorso venditore e vista admin ([de6b9eb](https://github.com/ziobob94/fishlog-client/commit/de6b9eb4644b9e170daa06beeeed16c2ccd8b789))
* **market:** logo del negozio (carica, scheda negozio e vetrina), commenti rifiniti ([a254ddf](https://github.com/ziobob94/fishlog-client/commit/a254ddf7d1d0021aacdfbda38062141f488e5530))
* **market:** percorso venditore (richiesta, stato verifica, configura negozio) ([538dce7](https://github.com/ziobob94/fishlog-client/commit/538dce74f23a8b42a7fea05a73bfe793238c5a46))
* **market:** percorso venditore per privati senza P.IVA, documenti o verifica; i negozi restano verificati ([ed62a49](https://github.com/ziobob94/fishlog-client/commit/ed62a49b4545d9ec45b034a275783403dabb227a))
* **market:** scheda «Vicino a te» con negozi di pesca ed esche ([#202](https://github.com/ziobob94/fishlog-client/issues/202)) ([67dcd74](https://github.com/ziobob94/fishlog-client/commit/67dcd749160662ee064b9b5e0a3ca36ddf24aec5))
* **market:** senza verifica «Vendi» porta al percorso venditore ([45375ef](https://github.com/ziobob94/fishlog-client/commit/45375ef106a7e67ee0f2c36b330264d59bb93edb))
* meteo 7/15 giorni, dettaglio del giorno, icone WMO e attività dei pesci ([3bcae9e](https://github.com/ziobob94/fishlog-client/commit/3bcae9e7cea4275ac30ff3eba306f6ee7c58fd11))
* meteo di uscita e Home dal server (/api/weather) invece di Open-Meteo diretto ([2ca5cac](https://github.com/ziobob94/fishlog-client/commit/2ca5cac4d3febe04089a051660556ed6def399d0))
* meteo ora per ora continuo con alba e tramonto, fix dettaglio di oggi ([18cffe9](https://github.com/ziobob94/fishlog-client/commit/18cffe96a18cbd11ea5f549d00467d40190e5fb6))
* **meteo:** alba e tramonto in Ora per ora come barretta gialla con icona e orario ([b8f9255](https://github.com/ziobob94/fishlog-client/commit/b8f92551a8dd194d55b8d63af8d57741d97e5531))
* **meteo:** attribuzione e fonte ICON-2I nel pannello meteo ([5bb59db](https://github.com/ziobob94/fishlog-client/commit/5bb59dbf80695c738603422f396338005ab5166a))
* **meteo:** Confronta le previsioni in fondo alla pagina ([458bad9](https://github.com/ziobob94/fishlog-client/commit/458bad9fa2f3365aa0b5171fa2348f81972e6388))
* **meteo:** dato considerato fresco per 10 minuti invece di 15 ([5db8bbf](https://github.com/ziobob94/fishlog-client/commit/5db8bbf3502bee1c997f04fbdb8f4ce2334cc341))
* **meteo:** grafici onde e maree scorrevoli e nuovo grafico della pressione ([08575ec](https://github.com/ziobob94/fishlog-client/commit/08575ec22b4b4412d8d67bfbc118011ff723cbb7))
* **meteo:** icone di alba e tramonto al posto delle parole nel colpo d'occhio ([333fb3c](https://github.com/ziobob94/fishlog-client/commit/333fb3c2618bbf982823023a66b4696c40c513de))
* **meteo:** il tap su ore e riquadri apre la pagina di dettaglio meteo invece del modale ([#198](https://github.com/ziobob94/fishlog-client/issues/198)) ([6f2d0d5](https://github.com/ziobob94/fishlog-client/commit/6f2d0d57ddddccb8874584194bd4ca6aede902ea))
* modifica/eliminazione messaggi, larghezza minima bubble, chat senza riquadro ([095fd07](https://github.com/ziobob94/fishlog-client/commit/095fd07ba8baec267546dfcb49c856db3abaaf36))
* mostra stato verifica negozio in profilo, market e admin ([6140a2e](https://github.com/ziobob94/fishlog-client/commit/6140a2e9d659acdfcd8d52acdd5e241c982c8e12))
* **nav:** nuova home, bottom nav e sezioni market/chat/stats ([6edb34f](https://github.com/ziobob94/fishlog-client/commit/6edb34f37db2685af289b370596a61d185f07919))
* normativa con fonte citata + restyle scheda specie ([2b46995](https://github.com/ziobob94/fishlog-client/commit/2b4699581ee9b95f1825b610bd92059f23726a46))
* **notifiche:** il tap sull'avatar apre il profilo dell'utente ([#125](https://github.com/ziobob94/fishlog-client/issues/125)) ([aae810a](https://github.com/ziobob94/fishlog-client/commit/aae810abb1901e5b2540eec824da98fa8c84f539))
* numeri del profilo cliccabili e pagina classifica catture ([32177dc](https://github.com/ziobob94/fishlog-client/commit/32177dcd9cd0fadda04d6640c6bcb41408b43b29))
* **offline:** coda offline con IndexedDB e notifiche toast ([1882aec](https://github.com/ziobob94/fishlog-client/commit/1882aecbba8d3b2cb18b00776c2a7792198acaf7))
* ora per ora fino a 7 giorni (un giorno alla volta) e previsioni a 15 giorni con fonte dichiarata ([487c767](https://github.com/ziobob94/fishlog-client/commit/487c767969a806b5ef9f33bdfaf30fb9e92ddf3f))
* pannello Meteo e mare (pagina /meteo, scheda Home, cache offline, quota Google in Admin) ([ab64821](https://github.com/ziobob94/fishlog-client/commit/ab6482174f5167473e7351efd36dcac641cef5f9))
* **places:** suggerimenti Google con priorità ai luoghi vicini al punto scelto o al centro mappa ([#174](https://github.com/ziobob94/fishlog-client/issues/174)) ([b7b4cc0](https://github.com/ziobob94/fishlog-client/commit/b7b4cc040b197deb7ee4b0d05bdf6ed7dc83b608))
* **posts:** #hashtag cliccabili e feed filtrato per tag ([#144](https://github.com/ziobob94/fishlog-client/issues/144)) ([52786c4](https://github.com/ziobob94/fishlog-client/commit/52786c495927e9ace84dfc7c4a8a8aff9a566c2f)), closes [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag) [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag)
* **post:** sfondo sfocato per foto che non riempiono la larghezza ([#119](https://github.com/ziobob94/fishlog-client/issues/119)) ([8beeed9](https://github.com/ziobob94/fishlog-client/commit/8beeed9fa87c1e25f57cc7b37705458d024ced77))
* preferiti nella lista chat e divisori tra le righe ([76f8db1](https://github.com/ziobob94/fishlog-client/commit/76f8db14cd3afbcdf6c8a3b3e866d3326ca514dc))
* scheda meteo Home ad accordion, mappamondo come in origine ([849a3be](https://github.com/ziobob94/fishlog-client/commit/849a3bedaaa97537b0cad4b9e94d1df7bff3f85e))
* scheda meteo Home completa solo a mappamondo espanso, altrimenti compatta ([4588284](https://github.com/ziobob94/fishlog-client/commit/4588284859685a3cc10f517543be708ceb7130c4))
* scheda specie pubblica con calendario ed esche dai dati reali ([7f76645](https://github.com/ziobob94/fishlog-client/commit/7f766459c91457e85c6d616cebc8028ed7fd4902))
* **sessione:** salva dentro ogni sezione di «Dati dell'uscita», senza barra Annulla/Aggiorna ([#149](https://github.com/ziobob94/fishlog-client/issues/149)) ([76cb9bf](https://github.com/ziobob94/fishlog-client/commit/76cb9bfb9ebed7c1f976f53d687b8846be371c0b))
* **sessioni:** uscite di più giorni con giorno di fine, senza soglia di durata ([#173](https://github.com/ziobob94/fishlog-client/issues/173)) ([e361bf2](https://github.com/ziobob94/fishlog-client/commit/e361bf2e44a0c39c07b2f15d0598db3c876cd035))
* **sessions:** cattura a voce raggiungibile da ogni pagina ([#155](https://github.com/ziobob94/fishlog-client/issues/155)) ([05c0905](https://github.com/ziobob94/fishlog-client/commit/05c090577a5fbd4a0084b721a692d1ac99a08498))
* **sessions:** catture a voce in coda quando il servizio AI è al limite ([#156](https://github.com/ziobob94/fishlog-client/issues/156)) ([795f023](https://github.com/ziobob94/fishlog-client/commit/795f0238e37ded940675ecce28a0a90e923bff92))
* **sessions:** condividi un'uscita con un link pubblico ([#183](https://github.com/ziobob94/fishlog-client/issues/183)) ([489bca2](https://github.com/ziobob94/fishlog-client/commit/489bca221f907943bb098012730406ad29dca5fc))
* **sessions:** registra catture a voce nell'uscita in corso ([#153](https://github.com/ziobob94/fishlog-client/issues/153)) ([d3a7115](https://github.com/ziobob94/fishlog-client/commit/d3a7115ab46e25bd9eff739da1f82afbafdf0380))
* **session:** uscita in corso v2, pillole Modifica/Riepilogo e barra Fishy + Chiudi ([#181](https://github.com/ziobob94/fishlog-client/issues/181)) ([5d29c0f](https://github.com/ziobob94/fishlog-client/commit/5d29c0f85ed49b0aded1e91f04d0cd5f8caf61b3))
* **session:** uscita in corso, azioni sotto «Aggiungi cattura» e Fishy che ascolta subito ([#184](https://github.com/ziobob94/fishlog-client/issues/184)) ([56b9cfd](https://github.com/ziobob94/fishlog-client/commit/56b9cfdb8b693363a43e9d6d398c34b949b2bfaf))
* sistema di movimento (token, transizioni di pagina, toast, fogli, dialoghi, like, pull to refresh) ([8e9b9d1](https://github.com/ziobob94/fishlog-client/commit/8e9b9d1f2e655876fde19cf81c603d66e0baca95))
* **social:** «Nascondi commenti» quando i commenti sono aperti ([#143](https://github.com/ziobob94/fishlog-client/issues/143)) ([688287a](https://github.com/ziobob94/fishlog-client/commit/688287aac2e88f6fcedce80a93c9439c21b98ca1))
* **social:** contatori mi piace e commenti accanto alle azioni ([71f6285](https://github.com/ziobob94/fishlog-client/commit/71f6285f9418b005253faa77893d075f0b56f448))
* **social:** feed e bacheca personale basati sui post ([2204cf3](https://github.com/ziobob94/fishlog-client/commit/2204cf3bdac81725439206e59f159d91b7644632))
* **social:** like, risposte e reazioni ai commenti ([60bffac](https://github.com/ziobob94/fishlog-client/commit/60bffac22194a42bd1f0102cbc29917ef29b1007))
* sondaggio opzionale sulle preferenze market + sezione profilo ([dcc0978](https://github.com/ziobob94/fishlog-client/commit/dcc09782f2c35c3a6c7ad075c288104a09e2e3ed))
* **species:** crediti foto e fallback se l'immagine esterna non carica ([#146](https://github.com/ziobob94/fishlog-client/issues/146)) ([7d27c06](https://github.com/ziobob94/fishlog-client/commit/7d27c06cab88b8ec86d82a5d337666af379f1374))
* **species:** la ricerca mostra l'alias trovato ([#148](https://github.com/ziobob94/fishlog-client/issues/148)) ([083ad3d](https://github.com/ziobob94/fishlog-client/commit/083ad3d2aa2fe1e0a770c8191c9dc96fa9c3c587))
* **storie:** gesti stile Instagram nel visualizzatore (tap, pausa, swipe tra utenti, swipe giù) ([afaa037](https://github.com/ziobob94/fishlog-client/commit/afaa037cbc3115d21131bb7cacb7c2521320af64))
* suggeritore attrezzatura dai dati reali (filtri su scheda specie) ([9d01d0f](https://github.com/ziobob94/fishlog-client/commit/9d01d0f1c19e69f745111dfed673d8116bad54bf))
* tab "Negozi" nel market e vetrina pubblica di un negozio ([6019aeb](https://github.com/ziobob94/fishlog-client/commit/6019aeb2a8cae883f2f601d6bb4c5c7abef85b67))
* tab eBay per prima nel market (provvisorio) ([f0cd08b](https://github.com/ziobob94/fishlog-client/commit/f0cd08b3d95dc036835bd4ade96f75204d1ae345))
* tasto «Aggiorna» nella scheda meteo della Home ([3318ea1](https://github.com/ziobob94/fishlog-client/commit/3318ea12c0c1979e6c914cf607e73e4e80936f97))
* tasto Installa app (PWA manifest, service worker, prompt Android e istruzioni iOS) ([#10](https://github.com/ziobob94/fishlog-client/issues/10)) ([018d366](https://github.com/ziobob94/fishlog-client/commit/018d366b156763b9632ec9f0678f4ab520b12c30))
* tutte le mappe su Google Maps (Home e dettaglio), controlli sotto la mappa, avviso se manca la chiave; rimosso MapLibre/Esri ([95a6757](https://github.com/ziobob94/fishlog-client/commit/95a6757963403de06e684a7ec518f4c100c60ad1))
* **uscite:** aggiungi e modifica catture su uscita conclusa, form a sezioni Principali/Altri dettagli ([2e9f0e1](https://github.com/ziobob94/fishlog-client/commit/2e9f0e18f028462c04ab450eb05b1c6a51f86991))
* UserAvatar con anello storia e tocco storia o profilo ([a96ba92](https://github.com/ziobob94/fishlog-client/commit/a96ba92b2a58200a3fce8bc305138c96afecf60f))
* visibilità annunci, privacy messaggi dal Market, azioni a icone, visualizzazioni uniche ([9f4bee5](https://github.com/ziobob94/fishlog-client/commit/9f4bee524107cc927a4aa2d9fcc0a64bd004a7a6))
* **weather:** aggiunge la rosa dei venti al blocco Adesso ([#190](https://github.com/ziobob94/fishlog-client/issues/190)) ([b3ade09](https://github.com/ziobob94/fishlog-client/commit/b3ade096c58fc9faa12ce6d9c1124a33375e0216))
* **weather:** mostra i nomi dei venti (Tramontana, Grecale, ...) sulla rosa ([#192](https://github.com/ziobob94/fishlog-client/issues/192)) ([748f14e](https://github.com/ziobob94/fishlog-client/commit/748f14e2ad6d167d49533413b45fa548b656bef9))
* **weather:** pulsante «Usa la mia posizione» nella scheda meteo della Home ([#191](https://github.com/ziobob94/fishlog-client/issues/191)) ([907c605](https://github.com/ziobob94/fishlog-client/commit/907c6056aa9856a8160e71e3d83bab82ee43fb21))
* **weather:** storia e dettagli dei venti sulla rosa ([#197](https://github.com/ziobob94/fishlog-client/issues/197)) ([3533dcf](https://github.com/ziobob94/fishlog-client/commit/3533dcf108a16e7da11323a20bea886d168fb3e5))
* widget "Oggi dove sei" in home (condizioni live) ([bb73e0a](https://github.com/ziobob94/fishlog-client/commit/bb73e0a199e71f919c1a39354e48ee089dd050bf))

# [1.2.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.1.0...client-v1.2.0) (2026-12-29)


### Bug Fixes

* **a11y:** bersagli di tocco ≥ 44 px su intestazione, Feed, reazioni, filtri, visore, foto, audio e chat ([47a2ea8](https://github.com/ziobob94/fishlog-client/commit/47a2ea8af5daa37d3eb48f456ce05eb872adab32))
* aggiorna la lista chat in realtime alla ricezione di un messaggio ([2604ac7](https://github.com/ziobob94/fishlog-client/commit/2604ac7b4e49bae861bfa1c4a63c29c6560565c2))
* Aggiungi filtri per data e posizione nella vista feed ([3a5021d](https://github.com/ziobob94/fishlog-client/commit/3a5021d4205ea5e5c61a8d88ad6192638f7e059f))
* aggiungi padding alla header della chat e migliora la gestione dei messaggi ([e4b7029](https://github.com/ziobob94/fishlog-client/commit/e4b7029fab6eac8d94a1273d22677e31e54558b0))
* allineamento messaggi, separatori di giornata, bolle più compatte ([42a6e17](https://github.com/ziobob94/fishlog-client/commit/42a6e174091af3f97c6682e1bd431230b1bee1aa))
* animazioni pagina visibili anche con Riduci movimento, transizione tra i tab del Market, visualizzazioni mostrate nel dettaglio annuncio ([192bb36](https://github.com/ziobob94/fishlog-client/commit/192bb36e85fbc81db40abe4bf2d29a1d367273aa))
* **assistant:** Fishy si usa con un tocco (tocca per parlare, tocca per inviare) ([#158](https://github.com/ziobob94/fishlog-client/issues/158)) ([0580e7a](https://github.com/ziobob94/fishlog-client/commit/0580e7afc51c8434f5c1bb6e2333aed01122fe70))
* azioni dell'annuncio compatte e allineate a destra, pill di stato senza freccia sovrapposta ([5d1f1bf](https://github.com/ziobob94/fishlog-client/commit/5d1f1bf7555747db45f09ef052c7fd02560d79bb))
* badge eBay poco leggibile sopra le foto chiare ([4f430b1](https://github.com/ziobob94/fishlog-client/commit/4f430b1e0c347a7920fd549af75540781a1a28df))
* badge stato richiesta va su due righe nella lista amici suggeriti ([4e96751](https://github.com/ziobob94/fishlog-client/commit/4e96751b4449ec5b0ac9eb242a1bd3c3c5d70d41))
* barra di navigazione inferiore più compatta (altezza e safe-area) ([daa14b6](https://github.com/ziobob94/fishlog-client/commit/daa14b6bcde68190a86715fc293278e1bbe353d3))
* bottone rimozione amico come icona con conferma, overflow righe liste ([1096d89](https://github.com/ziobob94/fishlog-client/commit/1096d89cf07b4de9c8587c4f4fb8e92650a19fd7))
* campo di testo di Fishy non più schiacciato da «Invia»; foglio entro il viewport con tastiera ([#179](https://github.com/ziobob94/fishlog-client/issues/179)) ([9a5e13e](https://github.com/ziobob94/fishlog-client/commit/9a5e13e11880ac0324db5867868bde6e07a355b7))
* chat a tutta altezza invece di calcolo vh approssimato ([41f9231](https://github.com/ziobob94/fishlog-client/commit/41f9231d1e9cb0caa9e263e78af3d88f3d1442db))
* **chat:** blocca lo scroll del documento nelle viste a scroll interno ([2f1209f](https://github.com/ziobob94/fishlog-client/commit/2f1209f3e9fed235251dc2ea2d8f5bb801955fb6))
* **chat:** il vocale parte al primo tocco (stato play legato agli eventi dell'audio) ([39fc6f7](https://github.com/ziobob94/fishlog-client/commit/39fc6f7ededaac16e539d0b35b1606428dd41712))
* **chat:** vincola l'altezza delle viste fullHeight così scorre solo la lista messaggi ([d695e08](https://github.com/ziobob94/fishlog-client/commit/d695e080248c14181e68c6de8329ab6e6ec4dc47))
* checkbox attrezzatura del sondaggio market rese illeggibili dallo stile globale label ([095a9d3](https://github.com/ziobob94/fishlog-client/commit/095a9d33402ce411ae50d4a7132bcd7ed3cd65a1))
* comment out new session link in sidebar ([11ecfa2](https://github.com/ziobob94/fishlog-client/commit/11ecfa2ff38e3f79a01feece9af867a1fb028d3e))
* conteggi della Classifica (media delle catture, uscite e catture nel podio) ([8543224](https://github.com/ziobob94/fishlog-client/commit/85432244d16c40d0d62bec15012ad7449317041f))
* conteggio visualizzazioni storie ([2f7b635](https://github.com/ziobob94/fishlog-client/commit/2f7b63510b6898ac78437741377aa383848fd532))
* correzioni dal report QA (contrasto, traduzioni, 429, banner cookie, Fishy, tono, testo grande) ([#199](https://github.com/ziobob94/fishlog-client/issues/199)) ([d0598d0](https://github.com/ziobob94/fishlog-client/commit/d0598d03fa92a637af568ee3e03e667128e251a5))
* **feed:** badge chat tagliato in cima all'intestazione ([ae03295](https://github.com/ziobob94/fishlog-client/commit/ae0329507184f329aea6929545cc7f04003051df))
* filtri e paginazione dei risultati eBay nel market ([14e6bd0](https://github.com/ziobob94/fishlog-client/commit/14e6bd01a4e9bf4d0cc81a5565943216cd1ca69e))
* **fishy:** evita testo ripetuto nel riconoscimento vocale su Android ([#180](https://github.com/ziobob94/fishlog-client/issues/180)) ([774ecbd](https://github.com/ziobob94/fishlog-client/commit/774ecbd8f6bb84ce11e889487c8fbb59fa4cc9d3))
* **fishy:** mascotte statica allineata al mockup (pesce a sinistra con esca ambra) ([#171](https://github.com/ziobob94/fishlog-client/issues/171)) ([9959686](https://github.com/ziobob94/fishlog-client/commit/99596862c619f8f4807b14799a22873e8c386087))
* **fishy:** nasconde «da completare» quando peso o misura sono stati inseriti ([#178](https://github.com/ziobob94/fishlog-client/issues/178)) ([aefa5b3](https://github.com/ziobob94/fishlog-client/commit/aefa5b310d9b6a63855472bf27e1d38d7646b404))
* **fishy:** non aprire il microfono all'apertura del foglio, solo dopo il primo ascolto ([#185](https://github.com/ziobob94/fishlog-client/issues/185)) ([b0ac002](https://github.com/ziobob94/fishlog-client/commit/b0ac002c8595c37820c9cf93537b71587b84beb9))
* **fishy:** un solo permesso microfono per foglio su iOS e timer dall'audio acceso ([#182](https://github.com/ziobob94/fishlog-client/issues/182)) ([0093c36](https://github.com/ziobob94/fishlog-client/commit/0093c3633e0423cbb8c42d8cf9438a88fa89a323))
* **forms:** collega etichette e campi, caselle e radio con dimensione propria, hover link accessibile ([705c06f](https://github.com/ziobob94/fishlog-client/commit/705c06f8526cfaee1d96c4725a08eb3e9e6b6343))
* **home:** il mappamondo torna visibile (larghezza a 0 nella griglia dell'accordion) ([1620b82](https://github.com/ziobob94/fishlog-client/commit/1620b82b8d1cf3491be77c5d5d4f963ade3bf6f8)), closes [#107](https://github.com/ziobob94/fishlog-client/issues/107)
* **home:** rimuove il pulsante «Espandi» dal mappamondo ([d6df6fe](https://github.com/ziobob94/fishlog-client/commit/d6df6fe25c1ace6a8fb6c3ca9953738fc8639fa7))
* **home:** rimuove la striscia «Stai guardando…» dal blocco meteo ([#194](https://github.com/ziobob94/fishlog-client/issues/194)) ([c5ad581](https://github.com/ziobob94/fishlog-client/commit/c5ad581583fe9ca42ff7d72718dc2edddd791a63))
* **home:** spazio uniforme tra i blocchi del meteo aperto ([f968610](https://github.com/ziobob94/fishlog-client/commit/f968610595a65fadb70a582a3d1e077d8f77ab28))
* **i18n:** «Social» al posto di «Community» in noGroupsNote ([25ab812](https://github.com/ziobob94/fishlog-client/commit/25ab8125791d91d44cffec650753b02118bcb7f5))
* icona chat a bolla ovunque (il Social usava l'aeroplanino) ([ebbc228](https://github.com/ziobob94/fishlog-client/commit/ebbc22893cbfdbdfaa30c3c8d6144f9f0b1bd904))
* la scheda attività dei pesci non compare senza dati mare ([#169](https://github.com/ziobob94/fishlog-client/issues/169)) ([17bf042](https://github.com/ziobob94/fishlog-client/commit/17bf04209496c2b9c2d0ae41479e39f516410152))
* la tab bar arriva al bordo nelle viste a scroll interno (Social, Chat) ([eecfbc9](https://github.com/ziobob94/fishlog-client/commit/eecfbc96ebf7c6001ffa01480ae790b00be3b64f))
* layout chat (input coperto dal menu) e link Market mancante in sidebar ([c1a5095](https://github.com/ziobob94/fishlog-client/commit/c1a5095fbd2a090f1b3705cdf9fe05bce3313298))
* **layout:** rispetta safe-area in alto e in basso nel menu laterale ([ffa16e3](https://github.com/ziobob94/fishlog-client/commit/ffa16e3ba9ac45b5b3adeb5e1a9c1e69d40f1bf6))
* le animazioni tornano su mobile con l'impostazione «Animazioni complete» ([ca7b97f](https://github.com/ziobob94/fishlog-client/commit/ca7b97f66eed2a4f28dc8d861c0b2627e635c9d9))
* le notifiche di like/commento aprono il post collegato ([#115](https://github.com/ziobob94/fishlog-client/issues/115)) ([221c1d3](https://github.com/ziobob94/fishlog-client/commit/221c1d3810ec7e0af70abe5ee858adafebcd504b))
* le pagine a tutta larghezza non vengono più tagliate ai bordi (contenitore delle transizioni) ([a38c5fa](https://github.com/ziobob94/fishlog-client/commit/a38c5fa5b58fde248ef8a0b80d15da7023628ecc))
* lista luoghi con tastiera aperta in alto, intera e scorrevole ([#172](https://github.com/ziobob94/fishlog-client/issues/172)) ([4b25125](https://github.com/ziobob94/fishlog-client/commit/4b25125ee41cbf620820b4af44c69916f6db428d))
* loader Google Maps non duplica i tag dopo un errore, pulsante Riprova senza ricaricare la pagina ([108f3f5](https://github.com/ziobob94/fishlog-client/commit/108f3f57931c427de2a2808cb31c3d583258be35))
* loader Google Maps singleton con callback, errore 'script vuoto' distinto dal blocco di rete (referrer), debug aggiornato ([db766f2](https://github.com/ziobob94/fishlog-client/commit/db766f28f27d82423e59f5a6c3549f32b69c3701))
* mappamondo della Home come prima dell'espansione (compatto, senza «Espandi») ([6140be0](https://github.com/ziobob94/fishlog-client/commit/6140be0b67743d583d0d92fa3c157bcc5676b726))
* **market:** annuncio mai più pagina vuota, stato di errore e venditore assente ([24911c3](https://github.com/ziobob94/fishlog-client/commit/24911c3419ef6d36659160ac80e22713d97706c4))
* **market:** errori specifici nella scheda «Vicino a te» (chiave, dominio, API, fatturazione) ([#203](https://github.com/ziobob94/fishlog-client/issues/203)) ([d3e4939](https://github.com/ziobob94/fishlog-client/commit/d3e4939230d792905c982a1b7b0aa724476eb341))
* **market:** top bar fissa durante lo scroll su mobile ([22e269b](https://github.com/ziobob94/fishlog-client/commit/22e269b87ad4a2a3e7e074c6870637541db2e0ee))
* **media:** metro graduato solo sui placeholder, non sulle foto reali ([b4e19e1](https://github.com/ziobob94/fishlog-client/commit/b4e19e1d0b38b7111d82bed25354e69ae8b67986))
* **menu:** chiudi i menu a comparsa con tap fuori ed Esc ([b120c78](https://github.com/ziobob94/fishlog-client/commit/b120c7892083cdae06abc92623e11bcc1f836a3b))
* **meteo:** allinea la pagina Meteo al mockup 56 (riquadri con icone, badge modello, colpo d'occhio a due colonne, confronto prima delle ore) ([4f1b7e4](https://github.com/ziobob94/fishlog-client/commit/4f1b7e46c052fc583f10df6c7631d700f4122c55))
* **meteo:** etichette dei giorni e valori massimo/minimo non si sovrappongono nei grafici scorrevoli ([7cc503c](https://github.com/ziobob94/fishlog-client/commit/7cc503cd60c916b21161c12f4b20aaec69ea8da9))
* **meteo:** icona e orario di alba/tramonto centrati sulla barretta gialla ([5e70995](https://github.com/ziobob94/fishlog-client/commit/5e709957607cab982fd24228d0bc0f50d968f358))
* **meteo:** il separatore di affidabilità sta tra due giorni, senza linea doppia ([8e39e42](https://github.com/ziobob94/fishlog-client/commit/8e39e420a498eee1e813ad38f05eff69f532e4e9))
* **meteo:** ore, giorni e maree come nel mockup 56 ([5901fed](https://github.com/ziobob94/fishlog-client/commit/5901fed5a381b832cf33a5d0933a16141611d3b5))
* **meteo:** ripristina parentesi persa nella risoluzione del merge ([01da7ec](https://github.com/ziobob94/fishlog-client/commit/01da7ec5c903b3d9aeaa15a0932a570d6d938f2c))
* **meteo:** suggerimenti luogo sempre verso il basso e visibili con la tastiera ([2fe683b](https://github.com/ziobob94/fishlog-client/commit/2fe683b7844063818c999b9b249402c5fcc31ca0))
* mostra agli admin il dettaglio errore della ricerca eBay del market ([06c545e](https://github.com/ziobob94/fishlog-client/commit/06c545e77d9080c95f2807f12b4d9646ce6bfd91))
* **motion:** animazioni più affidabili su iOS (comparsa liste, direzione pagina, swipe di sistema, diagnostica fps) ([bd390f7](https://github.com/ziobob94/fishlog-client/commit/bd390f725ae54075bc6bce386d48789f9fff36db))
* **motion:** cambio tab in sequenza, senza sovrapposizione delle pagine ([6d2fede](https://github.com/ziobob94/fishlog-client/commit/6d2fedea2433531d1920d9c6f6fe5058dda19ad3))
* **nav:** menu hamburger di nuovo disponibile su mobile (Home e intestazioni delle schermate principali) ([95f7901](https://github.com/ziobob94/fishlog-client/commit/95f79017762feaa8d3db573973231b92dd6df428))
* pannello notifiche fuori schermo su mobile ([d62b97a](https://github.com/ziobob94/fishlog-client/commit/d62b97a51fbaab95e050cabaad5ebb780abfde00))
* pesci probabili, con soli dati di stagione niente «Molto probabile» ([d6999f5](https://github.com/ziobob94/fishlog-client/commit/d6999f54f60c884891b122c8fa4a7bfbb00df6c9))
* posizione attivabile dalla Home e mappamondo espanso a tutto schermo ([8bffe6a](https://github.com/ziobob94/fishlog-client/commit/8bffe6a2745bb48f438a1168927ef959d1f307ec))
* **post:** rimuove il bordo ridondante sotto l'header nel dettaglio post ([fa25d4a](https://github.com/ziobob94/fishlog-client/commit/fa25d4a92040a62bc52fcc611fc413e4b9d0f531))
* **pwa:** icone di installazione dal nuovo logo (apple-touch-icon, manifest, maskable, favicon) con URL versionati ([4316b28](https://github.com/ziobob94/fishlog-client/commit/4316b28bf2a74d0680ef3fa8dd67994322217b57))
* riduce la fascia vuota sotto la tab bar inferiore ([56f29eb](https://github.com/ziobob94/fishlog-client/commit/56f29eb5b576c68866e316e0205d82cd013efba4))
* riduce lo spazio vuoto sotto la topbar su mobile ([8a0add3](https://github.com/ziobob94/fishlog-client/commit/8a0add3fb4bbbd71a08d0e740a4a9dbb16c29785))
* rimossa l'icona ridondante "nuovo gruppo" dalla lista chat ([5dd89c4](https://github.com/ziobob94/fishlog-client/commit/5dd89c49f463e3b43513d01483f23676c76ab2ff))
* **sessione:** avviso «uscire senza salvare» solo con modifiche reali ([#147](https://github.com/ziobob94/fishlog-client/issues/147)) ([a7c68fc](https://github.com/ziobob94/fishlog-client/commit/a7c68fcf135f8f2c80b5889a1d48292f4e426fa5))
* **session:** metro graduato solo sul placeholder senza foto ([3fd8cef](https://github.com/ziobob94/fishlog-client/commit/3fd8cefc66fe0e3d5d7b0d0a3fedea4d8f32cb4b))
* **session:** mostra le foto intere nel dettaglio uscita e nel feed senza tagliarle ([a75a2cb](https://github.com/ziobob94/fishlog-client/commit/a75a2cb64e435e65100939e985cb91e3872a6521))
* sincronizza il centro notifiche quando la chat viene letta altrove ([719af5c](https://github.com/ziobob94/fishlog-client/commit/719af5ca8b970f45b22db3dbb7a4a9ce201186be))
* **social:** apri i commenti sopra la barra in basso ([26a9ab2](https://github.com/ziobob94/fishlog-client/commit/26a9ab2d36a121abf50af047124c171e242306a6))
* **social:** avatar dei commenti tondo e non schiacciato ([#141](https://github.com/ziobob94/fishlog-client/issues/141)) ([6ea18be](https://github.com/ziobob94/fishlog-client/commit/6ea18be28eec501bfa101c2a4efa09a4907f1446))
* **social:** il feed scorre fino alla barra, senza fascia vuota sopra la bottom nav ([#145](https://github.com/ziobob94/fishlog-client/issues/145)) ([84ba4b5](https://github.com/ziobob94/fishlog-client/commit/84ba4b53a653fd7870985a4902c95ac4fa7d39bb))
* spazio in fondo alla pagina per bottom bar e safe-area, il contenuto non resta coperto ([96a6326](https://github.com/ziobob94/fishlog-client/commit/96a6326876ecc13e4542526d8d409a20808f6b10))
* **storie:** animazione tra utenti e niente schermo vuoto al cambio ([010d8ac](https://github.com/ziobob94/fishlog-client/commit/010d8ac55b32af0a230eceac4f3daf79c307f397))
* **stories:** rende leggibili le CTA su ogni sfondo e non taglia la foto ([677ab74](https://github.com/ziobob94/fishlog-client/commit/677ab740edc4aec3f61e837a34734f392d492a6e))
* string ([78e442d](https://github.com/ziobob94/fishlog-client/commit/78e442d42ffc6f920abef823475de5f545d180fb))
* switch delle tab del market a larghezza piena e segmenti uguali ([d19688a](https://github.com/ziobob94/fishlog-client/commit/d19688a1d527559e5fbe4faf8ecde557eabb1815))
* **ui:** etichette senza emoji in SessionForm, filtro acqua Specie e anteprima chat (icone Lucide) ([c2dbf52](https://github.com/ziobob94/fishlog-client/commit/c2dbf52f5526a0c3b59796111664e441b1b0d814))
* **uscite:** top bar fissa durante lo scroll su mobile ([2cc2592](https://github.com/ziobob94/fishlog-client/commit/2cc25928169f7535d34960f6dc33d832ff363a61))
* vocali illeggibili su alcuni dispositivi (durata 0 / errore) ([db0d006](https://github.com/ziobob94/fishlog-client/commit/db0d006adfbcfe98394c3d44495ad637751f5275))


### Features

* «Confronta con 3bmeteo» una sola volta, in fondo alla pagina Meteo ([7e2d606](https://github.com/ziobob94/fishlog-client/commit/7e2d60673408c8003f5cfb5ea42a4197d5fb51f8))
* «In stagione» e «Tutte» nella ricerca specie ([5d130a7](https://github.com/ziobob94/fishlog-client/commit/5d130a7634fbad7e9c0040d80b178acd5851a20c))
* Aggiungi componente PasswordInput e integra in diverse viste per migliorare la gestione delle password ([5846a71](https://github.com/ziobob94/fishlog-client/commit/5846a71667261b73459868ad6421107f68ef2671))
* Aggiungi funzionalità di auto-compilazione per meteo e condizioni acqua, con miglioramenti UI e messaggi di avviso ([1d8106f](https://github.com/ziobob94/fishlog-client/commit/1d8106ff10bb736c3a2f58fe507d1200c3920c12))
* Aggiungi funzionalità di ricerca e invio richieste di amicizia nella chat ([0ba4adc](https://github.com/ziobob94/fishlog-client/commit/0ba4adc3b18a9dda159d4528946a316f6f609786))
* Aggiungi funzionalità di ricerca per posizione nella vista eventi ([65f7d69](https://github.com/ziobob94/fishlog-client/commit/65f7d69daa6ae69625f2a6df6dd67b7c7e65f773))
* Aggiungi gestione degli errori di caricamento dei chunk e ricarica della pagina ([f2034ce](https://github.com/ziobob94/fishlog-client/commit/f2034ce6b4c2e78795af025bc43826ac34bee43c))
* Aggiungi gestione delle preferenze di notifica nel profilo utente ([9bbb7cc](https://github.com/ziobob94/fishlog-client/commit/9bbb7cc7f5bd1af71fee58edbc67f8e2897382c5))
* Aggiungi gestione delle richieste di amicizia e badge di notifica nel profilo ([f39e2b0](https://github.com/ziobob94/fishlog-client/commit/f39e2b0027cedf4bcf8940605f0ca91bc1e68942))
* Aggiungi margine per i pulsanti OAuth nelle viste di login e registrazione ([0aed136](https://github.com/ziobob94/fishlog-client/commit/0aed136edfe70b80b6603ecd7e0147f999d4a648))
* aggiungi market (annunci P2P, vetrine negozio, fallback eBay) ([cf25ac8](https://github.com/ziobob94/fishlog-client/commit/cf25ac887eb8e94430f2ca7ddae2779e45cf1505))
* Aggiungi messaggio per chat senza amici e stile per i pulsanti OAuth nella pagina di login ([29c11e1](https://github.com/ziobob94/fishlog-client/commit/29c11e186e6702b90bcc0fa6ab0be19f7dba77d8))
* allinea Storie, Post, Negozio, Annuncio, Pesci e FIPSAS al design ([#177](https://github.com/ziobob94/fishlog-client/issues/177)) ([efca596](https://github.com/ziobob94/fishlog-client/commit/efca596fe1ce02f7301e972f03e650d5da13ae92))
* **assistant:** Fishy, assistente vocale generico sempre visibile ([#157](https://github.com/ziobob94/fishlog-client/issues/157)) ([61a180e](https://github.com/ziobob94/fishlog-client/commit/61a180e0ea486b234973c36f1f598bc8e65b7326))
* **auth:** pagine profilo, recupero password e conferma email ([67fca7c](https://github.com/ziobob94/fishlog-client/commit/67fca7c1b29e5a453c3204e493a0c88ba5bfc7c1))
* azioni dell'annuncio come icone sotto la foto, a destra; barra in basso solo per Contatta ([7e97d4d](https://github.com/ziobob94/fishlog-client/commit/7e97d4dcfd68f585cb9398988e4b94759e7e9be2))
* bottom nav mobile con le sezioni principali, nascosta in chat ([9ca1182](https://github.com/ziobob94/fishlog-client/commit/9ca118236317d38f4a597df1e1ada8e5028b162c))
* **catture:** mostra le foto delle catture in dettaglio, riepilogo e uscita in corso ([ff64d52](https://github.com/ziobob94/fishlog-client/commit/ff64d5287a17e138c0e33c36f02b3de2dd9fb240))
* centro notifiche realtime e fix badge amicizie/chat ([a07343a](https://github.com/ziobob94/fishlog-client/commit/a07343a15859b15029e808882e6c88144ae41494))
* chat completa - orario, media, file, posizione, vocali ([f30f4c7](https://github.com/ziobob94/fishlog-client/commit/f30f4c7de64bfd173f231f0cdf05f6f63fdc26e6))
* chat di gruppo (client) ([957e017](https://github.com/ziobob94/fishlog-client/commit/957e01780c8ca179f138ff6a7b4e5dfe5584c985))
* **chat:** vocali con velocità x1,5/x2, seek sull'onda e download ([1ec5c02](https://github.com/ziobob94/fishlog-client/commit/1ec5c0242cf249d177c337576520f8d54a1642a6))
* classifica leggera su contenuto pubblico ([cddd0ce](https://github.com/ziobob94/fishlog-client/commit/cddd0ceff07d3e80735a5bd51cec6868daf6e347))
* collegamenti al meteo nella Home (accesso rapido e titolo della scheda) ([4eb445b](https://github.com/ziobob94/fishlog-client/commit/4eb445b2d5f9e9121282ab0c509e4d0214d660fe))
* **design:** classifica con podio e punteggi in mono ([a6c3c7e](https://github.com/ziobob94/fishlog-client/commit/a6c3c7e005a72a5e211ae2b0b966e197658e825c))
* **design:** Dettaglio uscita, Modifica uscita, Specie, Classifica, Accesso, Registrazione, Venditore allineati ai mockup; iniziali a due lettere ([9524222](https://github.com/ziobob94/fishlog-client/commit/9524222f8ef1dc9a248e6f675bbc8a6e39433592))
* **design:** filtri uscite a chip, sezioni numerate del form, chat e specie rifiniti ([aeab4fe](https://github.com/ziobob94/fishlog-client/commit/aeab4fe73277a637016fcb279a0a30af38db1645))
* **design:** fondamenta, guscio e componenti distintivi del restyling ([08696f2](https://github.com/ziobob94/fishlog-client/commit/08696f2c491e2ef756a7b1079a564ab70b51de26))
* **design:** intestazioni per schermata, Uscite, Chat, Amici, Nuovo gruppo, Nuovo annuncio, Home e Profilo allineati al design ([bf06e68](https://github.com/ziobob94/fishlog-client/commit/bf06e687dbfdeb63f0efe052b60a433330d677ce))
* **design:** Nuovo post con uscita collegata e cattura in evidenza, cornice a metro sui post ([ed30374](https://github.com/ziobob94/fishlog-client/commit/ed30374366b7549cad8cb5d635cb13cbb4e5ae23))
* **design:** pagina Notifiche con gruppi, azioni sulle richieste e nuovi tipi ([f32ffae](https://github.com/ziobob94/fishlog-client/commit/f32ffaed208b9bee66d6116a1cbb29f3a5e551d4))
* **design:** restyling Accesso e Registrazione con isobate e galleggiante ([1f88319](https://github.com/ziobob94/fishlog-client/commit/1f88319e1426d998f22b950c9a3e3b3aa4f46e1e))
* **design:** restyling Amici e Gruppi ([1063696](https://github.com/ziobob94/fishlog-client/commit/106369668a68867b74d30a5c601b9d0c662ed5aa))
* **design:** restyling Chat (lista, conversazione, allegati) e Market (testata, chip, filtri, card, dettaglio annuncio) ([9296367](https://github.com/ziobob94/fishlog-client/commit/929636768faca1da0249f68c0f7be5a4cc3c178d))
* **design:** restyling dettaglio uscita, card community/market, colori testo accessibili ([eebcd90](https://github.com/ziobob94/fishlog-client/commit/eebcd90178218e6f6636f00cbbaefbcb7de651cc))
* **design:** restyling Home, Uscite e card uscita; testo scuro sui riempimenti ocean ([af6eadf](https://github.com/ziobob94/fishlog-client/commit/af6eadfbe1fbe2fa4d713e112869d622f5c498f4))
* **design:** scelta tema a segmenti nel profilo ([cf254d3](https://github.com/ziobob94/fishlog-client/commit/cf254d39427f3d0f91941ba6fdfdc0e3cf9996cf))
* **design:** statistiche con grafico per mese e specie più catturate ([30a7153](https://github.com/ziobob94/fishlog-client/commit/30a7153cfc7ec233a761e6c1b8fecabc431f956b))
* **design:** tab e icone a 44 px, focus visibile, reduced-motion, tab Market riordinate ([470a91e](https://github.com/ziobob94/fishlog-client/commit/470a91e7df2a1ff8b473371b00dd147ba0090a54))
* diagnostica animazioni in Profilo (impostazioni, preferenza di sistema, prova di transizione CSS, build) ([54c5946](https://github.com/ziobob94/fishlog-client/commit/54c594690aa594a47e66016abd06f84dc5eeec84))
* elimina singola notifica o svuota il centro notifiche ([2e92340](https://github.com/ziobob94/fishlog-client/commit/2e92340f9a0da3df73b26096301681fe44b2bc3c))
* errori di Google Maps diagnosticabili (chiave, referrer, API, fatturazione, script bloccato, timeout) in UI e console ([3ba5e3c](https://github.com/ziobob94/fishlog-client/commit/3ba5e3c6e02b0231996345454bc8390efe80e414))
* **fishy:** foglio allineato alle board 73 e 74 (stato vuoto, pulsante, testata, luogo mancante, stati) ([#176](https://github.com/ziobob94/fishlog-client/issues/176)) ([79f6399](https://github.com/ziobob94/fishlog-client/commit/79f6399eaaa2476e6e16f0bbed9b5f1691615af8))
* **fishy:** restyling di Fishy: mascotte, pulsante a stati e foglio ([#160](https://github.com/ziobob94/fishlog-client/issues/160)) ([3702df9](https://github.com/ziobob94/fishlog-client/commit/3702df92d82f0b051c1362518571a4e2eb1c7e76))
* **foto:** converti le foto in WebP compresso prima dell'upload ([6947a97](https://github.com/ziobob94/fishlog-client/commit/6947a972429867c501e08b22a2a9f594f5dc052f))
* **gare:** formato FIPSAS surf casting: prova, iscritti, sorteggio, pesatura, classifiche, stampa ([#151](https://github.com/ziobob94/fishlog-client/issues/151)) ([d573b6f](https://github.com/ziobob94/fishlog-client/commit/d573b6f400b03ce842bb9cd1d941aacfbf575f18))
* **gare:** voce Gare nel menu laterale e negli accessi rapidi della Home ([#152](https://github.com/ziobob94/fishlog-client/issues/152)) ([6cfe7ee](https://github.com/ziobob94/fishlog-client/commit/6cfe7ee6c38f7eda013c65c3c015d2ca2d535302))
* grafico dell'altezza dell'onda (48 h) e messaggio quando le maree non sono disponibili ([15d4392](https://github.com/ziobob94/fishlog-client/commit/15d4392d3c5366a7c0e4d78900f4726a3dd2022a))
* home con meteo in evidenza, mappamondo espandibile e confronto con 3bmeteo ([20ddc84](https://github.com/ziobob94/fishlog-client/commit/20ddc840d918c6736433d15b1459feda1f1c9e99))
* Home riorganizzata (scheda Adesso unica, scorciatoie in una riga, due colonne su desktop) e saluto di Fishy ([#168](https://github.com/ziobob94/fishlog-client/issues/168)) ([55833e5](https://github.com/ziobob94/fishlog-client/commit/55833e562c2b99f5a802749f9686b3e1b1c90ea4))
* **home:** attività dei pesci in una scheda separata dal meteo ([#195](https://github.com/ziobob94/fishlog-client/issues/195)) ([caff84c](https://github.com/ziobob94/fishlog-client/commit/caff84cd37abf7d574def8b515b23aab11763605))
* **home:** attività dei pesci nella Home e nelle schede delle località ([#159](https://github.com/ziobob94/fishlog-client/issues/159)) ([bc3c229](https://github.com/ziobob94/fishlog-client/commit/bc3c229bad86fddb8da5b6a5280dbab63bbfd5f3))
* **home:** badge meteo compatto più leggibile ([e400550](https://github.com/ziobob94/fishlog-client/commit/e400550c9afd35d544ba763211ef5f62b1863e19))
* **home:** dettaglio meteo al tap su previsioni orarie, icona e temperatura; rimuove il link Apri meteo e mare ([#193](https://github.com/ziobob94/fishlog-client/issues/193)) ([6e86cf2](https://github.com/ziobob94/fishlog-client/commit/6e86cf2b1c5c3c7df253937a280022c5a7a2694e))
* **home:** dettaglio orario al tap sui riquadri meteo (vento, pressione, onda, pioggia) ([7d8c7fa](https://github.com/ziobob94/fishlog-client/commit/7d8c7fac406744f381ddad1d87c8d4b6a32dc223))
* **home:** hero condizioni live e hub raggruppato ([1f20f6e](https://github.com/ziobob94/fishlog-client/commit/1f20f6ee6e12250db1793555848ab6028d3afdf5))
* **home:** home con zone, Oggi in mare, sezioni con CTA e footer ricco ([ad2924c](https://github.com/ziobob94/fishlog-client/commit/ad2924ca3159a9e70e6b9ab768a6641230729a88))
* **home:** mappamondo con le tue pescate (d3-geo + world-atlas), logo che segue il tema ([8612c6e](https://github.com/ziobob94/fishlog-client/commit/8612c6ee671290a6e9827bdaa3935eedf130cb71))
* **home:** meteo e «Le tue pescate» ad accordion con stato ricordato ([6621905](https://github.com/ziobob94/fishlog-client/commit/6621905a14fdffbb8feb090a47508a151e42bc6c))
* **home:** riassetto di legenda, suggerimento ed elenco uscite sotto la mappa ([db553a2](https://github.com/ziobob94/fishlog-client/commit/db553a21b334da1cc08c33b8e433ee09af21bdfc))
* **home:** riga uscita in corso con durata e catture; «Amici» solo con richieste in attesa (mockup 78) ([4a430f5](https://github.com/ziobob94/fishlog-client/commit/4a430f5ec206bec999217e923e31c009ecd0bcb7))
* **home:** sezione «Le mie località» con preferite, gestione, aggiunta e stella nel Meteo ([#154](https://github.com/ziobob94/fishlog-client/issues/154)) ([d746dd3](https://github.com/ziobob94/fishlog-client/commit/d746dd3d3285c38beeed87b0ed80128270f37636))
* **home:** sezioni principali community, market, specie e footer compatto ([3c62f14](https://github.com/ziobob94/fishlog-client/commit/3c62f14d481dc4f24922cff5be37a024ea8fa098))
* **home:** striscia oraria meteo scorrevole fino a 7 giorni con separatore del giorno ([b632521](https://github.com/ziobob94/fishlog-client/commit/b63252157dfce0540622f214630283670aa19431))
* **i18n:** implement Italian localization for authentication and session views ([7ea5a03](https://github.com/ziobob94/fishlog-client/commit/7ea5a03675a9a2991ab16b28b83673997e9355be))
* input luogo unico con suggerimenti, posizione e scelta su mappa; nomi in italiano/latino ([1bdcf57](https://github.com/ziobob94/fishlog-client/commit/1bdcf57bda349f9c8ce1aa713633c891c6b3ab15))
* luoghi con Google (Places, Geocoding, Maps) in tutti i campi, regione e coordinate coerenti; fix foglio mappa che si chiudeva con due dita ([44a1151](https://github.com/ziobob94/fishlog-client/commit/44a1151f78c830da592437e65ce9e263f28e3e1d))
* market in 3 tab distinte (Annunci / Negozi / eBay) ([b7d683a](https://github.com/ziobob94/fishlog-client/commit/b7d683a1b648479152355481790b9955b0d36e1c))
* **market:** caricamento del documento di verifica nel percorso venditore e vista admin ([de6b9eb](https://github.com/ziobob94/fishlog-client/commit/de6b9eb4644b9e170daa06beeeed16c2ccd8b789))
* **market:** logo del negozio (carica, scheda negozio e vetrina), commenti rifiniti ([a254ddf](https://github.com/ziobob94/fishlog-client/commit/a254ddf7d1d0021aacdfbda38062141f488e5530))
* **market:** percorso venditore (richiesta, stato verifica, configura negozio) ([538dce7](https://github.com/ziobob94/fishlog-client/commit/538dce74f23a8b42a7fea05a73bfe793238c5a46))
* **market:** percorso venditore per privati senza P.IVA, documenti o verifica; i negozi restano verificati ([ed62a49](https://github.com/ziobob94/fishlog-client/commit/ed62a49b4545d9ec45b034a275783403dabb227a))
* **market:** scheda «Vicino a te» con negozi di pesca ed esche ([#202](https://github.com/ziobob94/fishlog-client/issues/202)) ([67dcd74](https://github.com/ziobob94/fishlog-client/commit/67dcd749160662ee064b9b5e0a3ca36ddf24aec5))
* **market:** senza verifica «Vendi» porta al percorso venditore ([45375ef](https://github.com/ziobob94/fishlog-client/commit/45375ef106a7e67ee0f2c36b330264d59bb93edb))
* meteo 7/15 giorni, dettaglio del giorno, icone WMO e attività dei pesci ([3bcae9e](https://github.com/ziobob94/fishlog-client/commit/3bcae9e7cea4275ac30ff3eba306f6ee7c58fd11))
* meteo di uscita e Home dal server (/api/weather) invece di Open-Meteo diretto ([2ca5cac](https://github.com/ziobob94/fishlog-client/commit/2ca5cac4d3febe04089a051660556ed6def399d0))
* meteo ora per ora continuo con alba e tramonto, fix dettaglio di oggi ([18cffe9](https://github.com/ziobob94/fishlog-client/commit/18cffe96a18cbd11ea5f549d00467d40190e5fb6))
* **meteo:** alba e tramonto in Ora per ora come barretta gialla con icona e orario ([b8f9255](https://github.com/ziobob94/fishlog-client/commit/b8f92551a8dd194d55b8d63af8d57741d97e5531))
* **meteo:** attribuzione e fonte ICON-2I nel pannello meteo ([5bb59db](https://github.com/ziobob94/fishlog-client/commit/5bb59dbf80695c738603422f396338005ab5166a))
* **meteo:** Confronta le previsioni in fondo alla pagina ([458bad9](https://github.com/ziobob94/fishlog-client/commit/458bad9fa2f3365aa0b5171fa2348f81972e6388))
* **meteo:** dato considerato fresco per 10 minuti invece di 15 ([5db8bbf](https://github.com/ziobob94/fishlog-client/commit/5db8bbf3502bee1c997f04fbdb8f4ce2334cc341))
* **meteo:** grafici onde e maree scorrevoli e nuovo grafico della pressione ([08575ec](https://github.com/ziobob94/fishlog-client/commit/08575ec22b4b4412d8d67bfbc118011ff723cbb7))
* **meteo:** icone di alba e tramonto al posto delle parole nel colpo d'occhio ([333fb3c](https://github.com/ziobob94/fishlog-client/commit/333fb3c2618bbf982823023a66b4696c40c513de))
* **meteo:** il tap su ore e riquadri apre la pagina di dettaglio meteo invece del modale ([#198](https://github.com/ziobob94/fishlog-client/issues/198)) ([6f2d0d5](https://github.com/ziobob94/fishlog-client/commit/6f2d0d57ddddccb8874584194bd4ca6aede902ea))
* modifica/eliminazione messaggi, larghezza minima bubble, chat senza riquadro ([095fd07](https://github.com/ziobob94/fishlog-client/commit/095fd07ba8baec267546dfcb49c856db3abaaf36))
* mostra stato verifica negozio in profilo, market e admin ([6140a2e](https://github.com/ziobob94/fishlog-client/commit/6140a2e9d659acdfcd8d52acdd5e241c982c8e12))
* **nav:** nuova home, bottom nav e sezioni market/chat/stats ([6edb34f](https://github.com/ziobob94/fishlog-client/commit/6edb34f37db2685af289b370596a61d185f07919))
* normativa con fonte citata + restyle scheda specie ([2b46995](https://github.com/ziobob94/fishlog-client/commit/2b4699581ee9b95f1825b610bd92059f23726a46))
* **notifiche:** il tap sull'avatar apre il profilo dell'utente ([#125](https://github.com/ziobob94/fishlog-client/issues/125)) ([aae810a](https://github.com/ziobob94/fishlog-client/commit/aae810abb1901e5b2540eec824da98fa8c84f539))
* numeri del profilo cliccabili e pagina classifica catture ([32177dc](https://github.com/ziobob94/fishlog-client/commit/32177dcd9cd0fadda04d6640c6bcb41408b43b29))
* **offline:** coda offline con IndexedDB e notifiche toast ([1882aec](https://github.com/ziobob94/fishlog-client/commit/1882aecbba8d3b2cb18b00776c2a7792198acaf7))
* ora per ora fino a 7 giorni (un giorno alla volta) e previsioni a 15 giorni con fonte dichiarata ([487c767](https://github.com/ziobob94/fishlog-client/commit/487c767969a806b5ef9f33bdfaf30fb9e92ddf3f))
* pannello Meteo e mare (pagina /meteo, scheda Home, cache offline, quota Google in Admin) ([ab64821](https://github.com/ziobob94/fishlog-client/commit/ab6482174f5167473e7351efd36dcac641cef5f9))
* **places:** suggerimenti Google con priorità ai luoghi vicini al punto scelto o al centro mappa ([#174](https://github.com/ziobob94/fishlog-client/issues/174)) ([b7b4cc0](https://github.com/ziobob94/fishlog-client/commit/b7b4cc040b197deb7ee4b0d05bdf6ed7dc83b608))
* **posts:** #hashtag cliccabili e feed filtrato per tag ([#144](https://github.com/ziobob94/fishlog-client/issues/144)) ([52786c4](https://github.com/ziobob94/fishlog-client/commit/52786c495927e9ace84dfc7c4a8a8aff9a566c2f)), closes [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag) [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag)
* **post:** sfondo sfocato per foto che non riempiono la larghezza ([#119](https://github.com/ziobob94/fishlog-client/issues/119)) ([8beeed9](https://github.com/ziobob94/fishlog-client/commit/8beeed9fa87c1e25f57cc7b37705458d024ced77))
* preferiti nella lista chat e divisori tra le righe ([76f8db1](https://github.com/ziobob94/fishlog-client/commit/76f8db14cd3afbcdf6c8a3b3e866d3326ca514dc))
* scheda meteo Home ad accordion, mappamondo come in origine ([849a3be](https://github.com/ziobob94/fishlog-client/commit/849a3bedaaa97537b0cad4b9e94d1df7bff3f85e))
* scheda meteo Home completa solo a mappamondo espanso, altrimenti compatta ([4588284](https://github.com/ziobob94/fishlog-client/commit/4588284859685a3cc10f517543be708ceb7130c4))
* scheda specie pubblica con calendario ed esche dai dati reali ([7f76645](https://github.com/ziobob94/fishlog-client/commit/7f766459c91457e85c6d616cebc8028ed7fd4902))
* **sessione:** salva dentro ogni sezione di «Dati dell'uscita», senza barra Annulla/Aggiorna ([#149](https://github.com/ziobob94/fishlog-client/issues/149)) ([76cb9bf](https://github.com/ziobob94/fishlog-client/commit/76cb9bfb9ebed7c1f976f53d687b8846be371c0b))
* **sessioni:** uscite di più giorni con giorno di fine, senza soglia di durata ([#173](https://github.com/ziobob94/fishlog-client/issues/173)) ([e361bf2](https://github.com/ziobob94/fishlog-client/commit/e361bf2e44a0c39c07b2f15d0598db3c876cd035))
* **sessions:** cattura a voce raggiungibile da ogni pagina ([#155](https://github.com/ziobob94/fishlog-client/issues/155)) ([05c0905](https://github.com/ziobob94/fishlog-client/commit/05c090577a5fbd4a0084b721a692d1ac99a08498))
* **sessions:** catture a voce in coda quando il servizio AI è al limite ([#156](https://github.com/ziobob94/fishlog-client/issues/156)) ([795f023](https://github.com/ziobob94/fishlog-client/commit/795f0238e37ded940675ecce28a0a90e923bff92))
* **sessions:** condividi un'uscita con un link pubblico ([#183](https://github.com/ziobob94/fishlog-client/issues/183)) ([489bca2](https://github.com/ziobob94/fishlog-client/commit/489bca221f907943bb098012730406ad29dca5fc))
* **sessions:** registra catture a voce nell'uscita in corso ([#153](https://github.com/ziobob94/fishlog-client/issues/153)) ([d3a7115](https://github.com/ziobob94/fishlog-client/commit/d3a7115ab46e25bd9eff739da1f82afbafdf0380))
* **session:** uscita in corso v2, pillole Modifica/Riepilogo e barra Fishy + Chiudi ([#181](https://github.com/ziobob94/fishlog-client/issues/181)) ([5d29c0f](https://github.com/ziobob94/fishlog-client/commit/5d29c0f85ed49b0aded1e91f04d0cd5f8caf61b3))
* **session:** uscita in corso, azioni sotto «Aggiungi cattura» e Fishy che ascolta subito ([#184](https://github.com/ziobob94/fishlog-client/issues/184)) ([56b9cfd](https://github.com/ziobob94/fishlog-client/commit/56b9cfdb8b693363a43e9d6d398c34b949b2bfaf))
* sistema di movimento (token, transizioni di pagina, toast, fogli, dialoghi, like, pull to refresh) ([8e9b9d1](https://github.com/ziobob94/fishlog-client/commit/8e9b9d1f2e655876fde19cf81c603d66e0baca95))
* **social:** «Nascondi commenti» quando i commenti sono aperti ([#143](https://github.com/ziobob94/fishlog-client/issues/143)) ([688287a](https://github.com/ziobob94/fishlog-client/commit/688287aac2e88f6fcedce80a93c9439c21b98ca1))
* **social:** contatori mi piace e commenti accanto alle azioni ([71f6285](https://github.com/ziobob94/fishlog-client/commit/71f6285f9418b005253faa77893d075f0b56f448))
* **social:** feed e bacheca personale basati sui post ([2204cf3](https://github.com/ziobob94/fishlog-client/commit/2204cf3bdac81725439206e59f159d91b7644632))
* **social:** like, risposte e reazioni ai commenti ([60bffac](https://github.com/ziobob94/fishlog-client/commit/60bffac22194a42bd1f0102cbc29917ef29b1007))
* sondaggio opzionale sulle preferenze market + sezione profilo ([dcc0978](https://github.com/ziobob94/fishlog-client/commit/dcc09782f2c35c3a6c7ad075c288104a09e2e3ed))
* **species:** crediti foto e fallback se l'immagine esterna non carica ([#146](https://github.com/ziobob94/fishlog-client/issues/146)) ([7d27c06](https://github.com/ziobob94/fishlog-client/commit/7d27c06cab88b8ec86d82a5d337666af379f1374))
* **species:** la ricerca mostra l'alias trovato ([#148](https://github.com/ziobob94/fishlog-client/issues/148)) ([083ad3d](https://github.com/ziobob94/fishlog-client/commit/083ad3d2aa2fe1e0a770c8191c9dc96fa9c3c587))
* **storie:** gesti stile Instagram nel visualizzatore (tap, pausa, swipe tra utenti, swipe giù) ([afaa037](https://github.com/ziobob94/fishlog-client/commit/afaa037cbc3115d21131bb7cacb7c2521320af64))
* suggeritore attrezzatura dai dati reali (filtri su scheda specie) ([9d01d0f](https://github.com/ziobob94/fishlog-client/commit/9d01d0f1c19e69f745111dfed673d8116bad54bf))
* tab "Negozi" nel market e vetrina pubblica di un negozio ([6019aeb](https://github.com/ziobob94/fishlog-client/commit/6019aeb2a8cae883f2f601d6bb4c5c7abef85b67))
* tab eBay per prima nel market (provvisorio) ([f0cd08b](https://github.com/ziobob94/fishlog-client/commit/f0cd08b3d95dc036835bd4ade96f75204d1ae345))
* tasto «Aggiorna» nella scheda meteo della Home ([3318ea1](https://github.com/ziobob94/fishlog-client/commit/3318ea12c0c1979e6c914cf607e73e4e80936f97))
* tasto Installa app (PWA manifest, service worker, prompt Android e istruzioni iOS) ([#10](https://github.com/ziobob94/fishlog-client/issues/10)) ([018d366](https://github.com/ziobob94/fishlog-client/commit/018d366b156763b9632ec9f0678f4ab520b12c30))
* tutte le mappe su Google Maps (Home e dettaglio), controlli sotto la mappa, avviso se manca la chiave; rimosso MapLibre/Esri ([95a6757](https://github.com/ziobob94/fishlog-client/commit/95a6757963403de06e684a7ec518f4c100c60ad1))
* **uscite:** aggiungi e modifica catture su uscita conclusa, form a sezioni Principali/Altri dettagli ([2e9f0e1](https://github.com/ziobob94/fishlog-client/commit/2e9f0e18f028462c04ab450eb05b1c6a51f86991))
* UserAvatar con anello storia e tocco storia o profilo ([a96ba92](https://github.com/ziobob94/fishlog-client/commit/a96ba92b2a58200a3fce8bc305138c96afecf60f))
* visibilità annunci, privacy messaggi dal Market, azioni a icone, visualizzazioni uniche ([9f4bee5](https://github.com/ziobob94/fishlog-client/commit/9f4bee524107cc927a4aa2d9fcc0a64bd004a7a6))
* **weather:** aggiunge la rosa dei venti al blocco Adesso ([#190](https://github.com/ziobob94/fishlog-client/issues/190)) ([b3ade09](https://github.com/ziobob94/fishlog-client/commit/b3ade096c58fc9faa12ce6d9c1124a33375e0216))
* **weather:** mostra i nomi dei venti (Tramontana, Grecale, ...) sulla rosa ([#192](https://github.com/ziobob94/fishlog-client/issues/192)) ([748f14e](https://github.com/ziobob94/fishlog-client/commit/748f14e2ad6d167d49533413b45fa548b656bef9))
* **weather:** pulsante «Usa la mia posizione» nella scheda meteo della Home ([#191](https://github.com/ziobob94/fishlog-client/issues/191)) ([907c605](https://github.com/ziobob94/fishlog-client/commit/907c6056aa9856a8160e71e3d83bab82ee43fb21))
* **weather:** storia e dettagli dei venti sulla rosa ([#197](https://github.com/ziobob94/fishlog-client/issues/197)) ([3533dcf](https://github.com/ziobob94/fishlog-client/commit/3533dcf108a16e7da11323a20bea886d168fb3e5))
* widget "Oggi dove sei" in home (condizioni live) ([bb73e0a](https://github.com/ziobob94/fishlog-client/commit/bb73e0a199e71f919c1a39354e48ee089dd050bf))

# [1.101.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.100.1...client-v1.101.0) (2026-12-29)


### Features

* **market:** scheda «Vicino a te» con negozi di pesca ed esche ([#202](https://github.com/ziobob94/fishlog-client/issues/202)) ([5a11278](https://github.com/ziobob94/fishlog-client/commit/5a11278767561974d014f35a17ac40ad7874edda))

## [1.100.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.100.0...client-v1.100.1) (2026-12-29)


### Bug Fixes

* correzioni dal report QA (contrasto, traduzioni, 429, banner cookie, Fishy, tono, testo grande) ([#199](https://github.com/ziobob94/fishlog-client/issues/199)) ([d6f04bf](https://github.com/ziobob94/fishlog-client/commit/d6f04bfb4fec7886d6641305bd8d480879713fd3))

# [1.100.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.99.0...client-v1.100.0) (2026-12-29)


### Features

* **meteo:** il tap su ore e riquadri apre la pagina di dettaglio meteo invece del modale ([#198](https://github.com/ziobob94/fishlog-client/issues/198)) ([57a40e1](https://github.com/ziobob94/fishlog-client/commit/57a40e183a85ecd30fd42c12acbee56411a7b5c1))

# [1.99.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.98.0...client-v1.99.0) (2026-12-29)


### Features

* **weather:** storia e dettagli dei venti sulla rosa ([#197](https://github.com/ziobob94/fishlog-client/issues/197)) ([53f39cb](https://github.com/ziobob94/fishlog-client/commit/53f39cb5cb6ded96aede710681642726d10c4a3c))

# [1.98.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.97.1...client-v1.98.0) (2026-12-11)


### Features

* **home:** attività dei pesci in una scheda separata dal meteo ([#195](https://github.com/ziobob94/fishlog-client/issues/195)) ([fa2373e](https://github.com/ziobob94/fishlog-client/commit/fa2373ed69c0572b5dc23d58e5bca5e54629472b))

## [1.97.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.97.0...client-v1.97.1) (2026-12-11)


### Bug Fixes

* **home:** rimuove la striscia «Stai guardando…» dal blocco meteo ([#194](https://github.com/ziobob94/fishlog-client/issues/194)) ([585ca14](https://github.com/ziobob94/fishlog-client/commit/585ca14851a6308a3b32df961d9500509e7cd57d))

# [1.97.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.96.0...client-v1.97.0) (2026-12-11)


### Features

* **home:** dettaglio meteo al tap su previsioni orarie, icona e temperatura; rimuove il link Apri meteo e mare ([#193](https://github.com/ziobob94/fishlog-client/issues/193)) ([df40607](https://github.com/ziobob94/fishlog-client/commit/df40607a8d639f9ec6e41abbf7d807c46bc5e3db))

# [1.96.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.95.0...client-v1.96.0) (2026-12-11)


### Features

* **weather:** mostra i nomi dei venti (Tramontana, Grecale, ...) sulla rosa ([#192](https://github.com/ziobob94/fishlog-client/issues/192)) ([1cc1515](https://github.com/ziobob94/fishlog-client/commit/1cc1515f01b3d39d40992f964194e4b7a15de486))
* **weather:** pulsante «Usa la mia posizione» nella scheda meteo della Home ([#191](https://github.com/ziobob94/fishlog-client/issues/191)) ([480d1a9](https://github.com/ziobob94/fishlog-client/commit/480d1a9562dc386bcdcde395ac936a249e0e52e9))

# [1.95.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.94.0...client-v1.95.0) (2026-12-11)


### Features

* **weather:** aggiunge la rosa dei venti al blocco Adesso ([#190](https://github.com/ziobob94/fishlog-client/issues/190)) ([ee50bd0](https://github.com/ziobob94/fishlog-client/commit/ee50bd00978ba1e1533193cc16bc29190f269d33))

# [1.94.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.93.0...client-v1.94.0) (2026-11-25)


### Features

* **home:** dettaglio orario al tap sui riquadri meteo (vento, pressione, onda, pioggia) ([c44c5af](https://github.com/ziobob94/fishlog-client/commit/c44c5af13b73fb04e9a7cc8562973c9e9d12ccbe))

# [1.93.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.92.0...client-v1.93.0) (2026-11-16)


### Features

* **foto:** converti le foto in WebP compresso prima dell'upload ([66677b8](https://github.com/ziobob94/fishlog-client/commit/66677b8ef7b28c1539b894d1dbf54f0852f794cc))
* **meteo:** dato considerato fresco per 10 minuti invece di 15 ([c39915d](https://github.com/ziobob94/fishlog-client/commit/c39915d0ac3b1e3a6b1dd30b83fec6fc05fc2b7d))

# [1.92.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.91.1...client-v1.92.0) (2026-11-16)


### Features

* **catture:** mostra le foto delle catture in dettaglio, riepilogo e uscita in corso ([59fdf4d](https://github.com/ziobob94/fishlog-client/commit/59fdf4ddba93440b8db86215623ef81d954fbbcb))

## [1.91.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.91.0...client-v1.91.1) (2026-11-16)


### Bug Fixes

* **fishy:** non aprire il microfono all'apertura del foglio, solo dopo il primo ascolto ([#185](https://github.com/ziobob94/fishlog-client/issues/185)) ([4c02167](https://github.com/ziobob94/fishlog-client/commit/4c02167ac3e76e26901061d1ef1c66dd35b11cbe))

# [1.91.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.90.0...client-v1.91.0) (2026-11-15)


### Features

* **session:** uscita in corso, azioni sotto «Aggiungi cattura» e Fishy che ascolta subito ([#184](https://github.com/ziobob94/fishlog-client/issues/184)) ([172feea](https://github.com/ziobob94/fishlog-client/commit/172feeae63d1bb7d39703d186cefb5722567da4b))

# [1.90.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.89.0...client-v1.90.0) (2026-11-15)


### Bug Fixes

* **fishy:** un solo permesso microfono per foglio su iOS e timer dall'audio acceso ([#182](https://github.com/ziobob94/fishlog-client/issues/182)) ([d86ac22](https://github.com/ziobob94/fishlog-client/commit/d86ac220444926f8d9610c3198fd11917f4549ec))


### Features

* **sessions:** condividi un'uscita con un link pubblico ([#183](https://github.com/ziobob94/fishlog-client/issues/183)) ([141229b](https://github.com/ziobob94/fishlog-client/commit/141229b6e25411aa0bc38f154e8671caa9500a5e))

# [1.89.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.88.2...client-v1.89.0) (2026-11-15)


### Features

* **session:** uscita in corso v2, pillole Modifica/Riepilogo e barra Fishy + Chiudi ([#181](https://github.com/ziobob94/fishlog-client/issues/181)) ([4ca07bd](https://github.com/ziobob94/fishlog-client/commit/4ca07bd5c3fee920ee95119ecd18afc496e241c2))

## [1.88.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.88.1...client-v1.88.2) (2026-11-15)


### Bug Fixes

* **fishy:** evita testo ripetuto nel riconoscimento vocale su Android ([#180](https://github.com/ziobob94/fishlog-client/issues/180)) ([e4dfec9](https://github.com/ziobob94/fishlog-client/commit/e4dfec9cca109b845aa7c4ce942d771c971e86ed))

## [1.88.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.88.0...client-v1.88.1) (2026-11-15)


### Bug Fixes

* campo di testo di Fishy non più schiacciato da «Invia»; foglio entro il viewport con tastiera ([#179](https://github.com/ziobob94/fishlog-client/issues/179)) ([bf48ab9](https://github.com/ziobob94/fishlog-client/commit/bf48ab95edf2f9488879d791822935eea9959e0a))
* **fishy:** nasconde «da completare» quando peso o misura sono stati inseriti ([#178](https://github.com/ziobob94/fishlog-client/issues/178)) ([650944c](https://github.com/ziobob94/fishlog-client/commit/650944c260f97b67a8fe0bff8853c49ee75864c8))

# [1.88.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.87.0...client-v1.88.0) (2026-11-15)


### Features

* allinea Storie, Post, Negozio, Annuncio, Pesci e FIPSAS al design ([#177](https://github.com/ziobob94/fishlog-client/issues/177)) ([aa0c043](https://github.com/ziobob94/fishlog-client/commit/aa0c043f0213f1a5b3b051452e594cf2dba3fa6d))

# [1.87.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.86.0...client-v1.87.0) (2026-11-15)


### Features

* **fishy:** foglio allineato alle board 73 e 74 (stato vuoto, pulsante, testata, luogo mancante, stati) ([#176](https://github.com/ziobob94/fishlog-client/issues/176)) ([00385c6](https://github.com/ziobob94/fishlog-client/commit/00385c68fa5174f7a74c09f2ea4e4373725a5d29))

# [1.86.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.85.0...client-v1.86.0) (2026-11-15)


### Bug Fixes

* **a11y:** bersagli di tocco ≥ 44 px su intestazione, Feed, reazioni, filtri, visore, foto, audio e chat ([75acb81](https://github.com/ziobob94/fishlog-client/commit/75acb81f6fc16060bfba121c1db3e42385046a7b))
* **i18n:** «Social» al posto di «Community» in noGroupsNote ([9ec5dc5](https://github.com/ziobob94/fishlog-client/commit/9ec5dc5ffa3cfa3fa748910e45ab24fd758dde71))
* **ui:** etichette senza emoji in SessionForm, filtro acqua Specie e anteprima chat (icone Lucide) ([f1c6075](https://github.com/ziobob94/fishlog-client/commit/f1c6075bfb610fb1408f133876ececcf617fe6e5))


### Features

* **home:** riga uscita in corso con durata e catture; «Amici» solo con richieste in attesa (mockup 78) ([37b495e](https://github.com/ziobob94/fishlog-client/commit/37b495ec4896221d364f6a1323a9257872dec7ce))

# [1.85.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.84.2...client-v1.85.0) (2026-11-15)


### Bug Fixes

* lista luoghi con tastiera aperta in alto, intera e scorrevole ([#172](https://github.com/ziobob94/fishlog-client/issues/172)) ([135ce73](https://github.com/ziobob94/fishlog-client/commit/135ce731779b09ac66bbd9274bf7efd43c85ebdb))


### Features

* **places:** suggerimenti Google con priorità ai luoghi vicini al punto scelto o al centro mappa ([#174](https://github.com/ziobob94/fishlog-client/issues/174)) ([8e13566](https://github.com/ziobob94/fishlog-client/commit/8e1356605d6d73a8d3fbb56a86e8f5c75cf34ce8))
* **sessioni:** uscite di più giorni con giorno di fine, senza soglia di durata ([#173](https://github.com/ziobob94/fishlog-client/issues/173)) ([9958787](https://github.com/ziobob94/fishlog-client/commit/9958787b5aab04771cd2d25c265a5e267e1953a1))

## [1.84.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.84.1...client-v1.84.2) (2026-11-15)


### Bug Fixes

* **fishy:** mascotte statica allineata al mockup (pesce a sinistra con esca ambra) ([#171](https://github.com/ziobob94/fishlog-client/issues/171)) ([eff5700](https://github.com/ziobob94/fishlog-client/commit/eff5700cb831d6e5be69df1e03f5e5d3738c9ba2))

## [1.84.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.84.0...client-v1.84.1) (2026-11-15)


### Bug Fixes

* la scheda attività dei pesci non compare senza dati mare ([#169](https://github.com/ziobob94/fishlog-client/issues/169)) ([be5b41d](https://github.com/ziobob94/fishlog-client/commit/be5b41df1dba7142a751cb7014b1e71a517538e7))

# [1.84.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.83.0...client-v1.84.0) (2026-11-15)


### Features

* Home riorganizzata (scheda Adesso unica, scorciatoie in una riga, due colonne su desktop) e saluto di Fishy ([#168](https://github.com/ziobob94/fishlog-client/issues/168)) ([42b20ce](https://github.com/ziobob94/fishlog-client/commit/42b20ce612d4140be5bb0775f7bcc146e749c0de))

# [1.83.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.82.0...client-v1.83.0) (2026-11-14)


### Features

* **fishy:** restyling di Fishy: mascotte, pulsante a stati e foglio ([#160](https://github.com/ziobob94/fishlog-client/issues/160)) ([2b819d9](https://github.com/ziobob94/fishlog-client/commit/2b819d97df9551a095e43051784150ce876fc4e0))

# [1.82.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.81.1...client-v1.82.0) (2026-11-14)


### Features

* **home:** attività dei pesci nella Home e nelle schede delle località ([#159](https://github.com/ziobob94/fishlog-client/issues/159)) ([d37e809](https://github.com/ziobob94/fishlog-client/commit/d37e809b4d31b3feae978558ae0166e791ad4790))

## [1.81.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.81.0...client-v1.81.1) (2026-11-14)


### Bug Fixes

* **assistant:** Fishy si usa con un tocco (tocca per parlare, tocca per inviare) ([#158](https://github.com/ziobob94/fishlog-client/issues/158)) ([3db56ac](https://github.com/ziobob94/fishlog-client/commit/3db56aca17a32338e3cbbdfae1071474e1c328a9))

# [1.81.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.80.0...client-v1.81.0) (2026-11-14)


### Features

* **assistant:** Fishy, assistente vocale generico sempre visibile ([#157](https://github.com/ziobob94/fishlog-client/issues/157)) ([1c4c930](https://github.com/ziobob94/fishlog-client/commit/1c4c93007307ce3c17433b3a747ff34e7a21f57f))

# [1.80.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.79.0...client-v1.80.0) (2026-11-14)


### Features

* **sessions:** catture a voce in coda quando il servizio AI è al limite ([#156](https://github.com/ziobob94/fishlog-client/issues/156)) ([cac154a](https://github.com/ziobob94/fishlog-client/commit/cac154a3f32568b7bac63ac7db2dfe15f7836728))

# [1.79.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.78.0...client-v1.79.0) (2026-11-14)


### Features

* **sessions:** cattura a voce raggiungibile da ogni pagina ([#155](https://github.com/ziobob94/fishlog-client/issues/155)) ([d036f43](https://github.com/ziobob94/fishlog-client/commit/d036f43204ea3dec0a63d118731e04e46ddd606a))

# [1.78.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.77.0...client-v1.78.0) (2026-11-14)


### Features

* **home:** sezione «Le mie località» con preferite, gestione, aggiunta e stella nel Meteo ([#154](https://github.com/ziobob94/fishlog-client/issues/154)) ([7538fc9](https://github.com/ziobob94/fishlog-client/commit/7538fc932d9ef3b47a6aaf1eca82026b6be94612))
* **sessions:** registra catture a voce nell'uscita in corso ([#153](https://github.com/ziobob94/fishlog-client/issues/153)) ([1ab780d](https://github.com/ziobob94/fishlog-client/commit/1ab780d0fbc54c7c393bea10dff52ba14f4d3ccf))

# [1.77.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.76.0...client-v1.77.0) (2026-11-13)


### Features

* **gare:** voce Gare nel menu laterale e negli accessi rapidi della Home ([#152](https://github.com/ziobob94/fishlog-client/issues/152)) ([5623ec9](https://github.com/ziobob94/fishlog-client/commit/5623ec907cc518c991e16d21091f2895f59d44d3))

# [1.76.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.75.0...client-v1.76.0) (2026-11-13)


### Features

* **species:** la ricerca mostra l'alias trovato ([#148](https://github.com/ziobob94/fishlog-client/issues/148)) ([5ff9c10](https://github.com/ziobob94/fishlog-client/commit/5ff9c104af560e702be6695666cbf3119ec36f67))

# [1.75.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.74.0...client-v1.75.0) (2026-11-13)


### Features

* **sessione:** salva dentro ogni sezione di «Dati dell'uscita», senza barra Annulla/Aggiorna ([#149](https://github.com/ziobob94/fishlog-client/issues/149)) ([5ddcfd9](https://github.com/ziobob94/fishlog-client/commit/5ddcfd9a0be4180e9fd34c586a830a108dcbbf32))

# [1.74.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.73.1...client-v1.74.0) (2026-11-13)


### Bug Fixes

* **meteo:** suggerimenti luogo sempre verso il basso e visibili con la tastiera ([c200798](https://github.com/ziobob94/fishlog-client/commit/c2007988d2f6b7e4b6afaae950573269db099afb))


### Features

* **gare:** formato FIPSAS surf casting: prova, iscritti, sorteggio, pesatura, classifiche, stampa ([#151](https://github.com/ziobob94/fishlog-client/issues/151)) ([b7c2067](https://github.com/ziobob94/fishlog-client/commit/b7c2067ab23a3fc476af130cec0b2513990a3cf5))

## [1.73.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.73.0...client-v1.73.1) (2026-11-12)


### Bug Fixes

* **sessione:** avviso «uscire senza salvare» solo con modifiche reali ([#147](https://github.com/ziobob94/fishlog-client/issues/147)) ([37cebdb](https://github.com/ziobob94/fishlog-client/commit/37cebdb6d36fd057ee2d82c55842905b4cdca72d))

# [1.73.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.72.0...client-v1.73.0) (2026-11-12)


### Features

* **species:** crediti foto e fallback se l'immagine esterna non carica ([#146](https://github.com/ziobob94/fishlog-client/issues/146)) ([610f27f](https://github.com/ziobob94/fishlog-client/commit/610f27ff4ad46c376e8e52b8f5cc157d33e20e16))

# [1.72.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.71.0...client-v1.72.0) (2026-11-12)


### Bug Fixes

* **social:** il feed scorre fino alla barra, senza fascia vuota sopra la bottom nav ([#145](https://github.com/ziobob94/fishlog-client/issues/145)) ([8f1aee4](https://github.com/ziobob94/fishlog-client/commit/8f1aee433a86d70874a88bfaa3261b3abe9f718b))


### Features

* **posts:** #hashtag cliccabili e feed filtrato per tag ([#144](https://github.com/ziobob94/fishlog-client/issues/144)) ([558f273](https://github.com/ziobob94/fishlog-client/commit/558f2734c13e7a1eae8fdd0fddac9418806a915b)), closes [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag) [#hashtag](https://github.com/ziobob94/fishlog-client/issues/hashtag)

# [1.71.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.70.1...client-v1.71.0) (2026-11-12)


### Features

* **social:** «Nascondi commenti» quando i commenti sono aperti ([#143](https://github.com/ziobob94/fishlog-client/issues/143)) ([5781484](https://github.com/ziobob94/fishlog-client/commit/5781484241aac9e2cb4e34b7540c9010d688fb09))

## [1.70.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.70.0...client-v1.70.1) (2026-11-12)


### Bug Fixes

* **social:** avatar dei commenti tondo e non schiacciato ([#141](https://github.com/ziobob94/fishlog-client/issues/141)) ([8b0c2e4](https://github.com/ziobob94/fishlog-client/commit/8b0c2e479496970ce37ae4f769e5caed20f4212e))

# [1.70.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.69.2...client-v1.70.0) (2026-11-12)


### Features

* **social:** contatori mi piace e commenti accanto alle azioni ([20622ed](https://github.com/ziobob94/fishlog-client/commit/20622eda833a11692b6cd81ccaacf2171a214231))

## [1.69.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.69.1...client-v1.69.2) (2026-11-12)


### Bug Fixes

* **social:** apri i commenti sopra la barra in basso ([b7d4151](https://github.com/ziobob94/fishlog-client/commit/b7d415183e4c4df90ceeb71dac61c24eeadc1bfe))

## [1.69.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.69.0...client-v1.69.1) (2026-11-12)


### Bug Fixes

* **market:** annuncio mai più pagina vuota, stato di errore e venditore assente ([008fc29](https://github.com/ziobob94/fishlog-client/commit/008fc29be015dd27feb15a1a3c4cb8140ba065cc))

# [1.69.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.68.2...client-v1.69.0) (2026-11-12)


### Bug Fixes

* **layout:** rispetta safe-area in alto e in basso nel menu laterale ([3d95185](https://github.com/ziobob94/fishlog-client/commit/3d951859eb75f921057fc8110a136c810e20b06d))
* **meteo:** etichette dei giorni e valori massimo/minimo non si sovrappongono nei grafici scorrevoli ([f39be6a](https://github.com/ziobob94/fishlog-client/commit/f39be6a58c433b0d709ffe63491b77d7bf4d83ac))


### Features

* **social:** like, risposte e reazioni ai commenti ([be624f4](https://github.com/ziobob94/fishlog-client/commit/be624f4a07f3a37c2a10e6d561e302e8e2ce85b1))

## [1.68.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.68.1...client-v1.68.2) (2026-11-12)


### Bug Fixes

* **storie:** animazione tra utenti e niente schermo vuoto al cambio ([0de0991](https://github.com/ziobob94/fishlog-client/commit/0de0991a7603d722c6f0b88b0267f24188ddc63c))

## [1.68.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.68.0...client-v1.68.1) (2026-11-12)


### Bug Fixes

* **menu:** chiudi i menu a comparsa con tap fuori ed Esc ([b5261ac](https://github.com/ziobob94/fishlog-client/commit/b5261ac55d78e8968e31fabf1ed3402e0910fd6c))

# [1.68.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.67.1...client-v1.68.0) (2026-11-12)


### Bug Fixes

* **meteo:** ripristina parentesi persa nella risoluzione del merge ([cb5f4b0](https://github.com/ziobob94/fishlog-client/commit/cb5f4b08876dde963cf9f00da13ba0f4d2ae4b71))


### Features

* **meteo:** grafici onde e maree scorrevoli e nuovo grafico della pressione ([37dbf80](https://github.com/ziobob94/fishlog-client/commit/37dbf80b928ca4a58a803acb9fee7d815ddc8c45))

## [1.67.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.67.0...client-v1.67.1) (2026-11-12)


### Bug Fixes

* **motion:** cambio tab in sequenza, senza sovrapposizione delle pagine ([be54310](https://github.com/ziobob94/fishlog-client/commit/be54310f12806fec04a3b57d70129f5b0150d0eb))

# [1.67.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.66.0...client-v1.67.0) (2026-11-12)


### Features

* **home:** striscia oraria meteo scorrevole fino a 7 giorni con separatore del giorno ([4e3b649](https://github.com/ziobob94/fishlog-client/commit/4e3b64935046bd8a3b078d54c3527ac01fe582be))

# [1.66.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.65.0...client-v1.66.0) (2026-11-12)


### Features

* **storie:** gesti stile Instagram nel visualizzatore (tap, pausa, swipe tra utenti, swipe giù) ([018de26](https://github.com/ziobob94/fishlog-client/commit/018de2619c4ec5caa3f1ed5c3d9eccceba936b6a))

# [1.65.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.64.0...client-v1.65.0) (2026-11-12)


### Bug Fixes

* **meteo:** icona e orario di alba/tramonto centrati sulla barretta gialla ([5af888c](https://github.com/ziobob94/fishlog-client/commit/5af888c80ac8ae3bc4aafca304e75c3388fe90ce))


### Features

* **meteo:** attribuzione e fonte ICON-2I nel pannello meteo ([3df8323](https://github.com/ziobob94/fishlog-client/commit/3df8323738e4bad4c5fe9aaa7b8363c9eb53f6f8))
* **notifiche:** il tap sull'avatar apre il profilo dell'utente ([#125](https://github.com/ziobob94/fishlog-client/issues/125)) ([01c336a](https://github.com/ziobob94/fishlog-client/commit/01c336a836758a24be0131fe06c09dbe7fc2e7cc))

# [1.64.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.63.0...client-v1.64.0) (2026-11-12)


### Features

* **chat:** vocali con velocità x1,5/x2, seek sull'onda e download ([c26c8c4](https://github.com/ziobob94/fishlog-client/commit/c26c8c4b7aa53e9dd7ca0f42bf112e2bd94cc4b3))
* **post:** sfondo sfocato per foto che non riempiono la larghezza ([#119](https://github.com/ziobob94/fishlog-client/issues/119)) ([ff5289a](https://github.com/ziobob94/fishlog-client/commit/ff5289a95fa3ed50a3067f82d60c96aeeb9f154f))

# [1.63.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.62.5...client-v1.63.0) (2026-11-12)


### Bug Fixes

* **meteo:** il separatore di affidabilità sta tra due giorni, senza linea doppia ([b1a9663](https://github.com/ziobob94/fishlog-client/commit/b1a9663fcb12910a37f47b634c3407c1244d17c3))


### Features

* **meteo:** alba e tramonto in Ora per ora come barretta gialla con icona e orario ([cc5404e](https://github.com/ziobob94/fishlog-client/commit/cc5404e17316fd138c779a313c9f578b350d7fae))
* **meteo:** Confronta le previsioni in fondo alla pagina ([d5016b0](https://github.com/ziobob94/fishlog-client/commit/d5016b0edde780027d5aac217b1374100a0d74f9))
* **meteo:** icone di alba e tramonto al posto delle parole nel colpo d'occhio ([8cf4ab8](https://github.com/ziobob94/fishlog-client/commit/8cf4ab8ffa0c61d2cbe2ab65873ed0d4ad616c9b))

## [1.62.5](https://github.com/ziobob94/fishlog-client/compare/client-v1.62.4...client-v1.62.5) (2026-11-12)


### Bug Fixes

* la tab bar arriva al bordo nelle viste a scroll interno (Social, Chat) ([9915f44](https://github.com/ziobob94/fishlog-client/commit/9915f448a9862383d65cf1ef687225739e82e242))

## [1.62.4](https://github.com/ziobob94/fishlog-client/compare/client-v1.62.3...client-v1.62.4) (2026-11-12)


### Bug Fixes

* riduce la fascia vuota sotto la tab bar inferiore ([0874564](https://github.com/ziobob94/fishlog-client/commit/0874564958c8ec735e9180d381123ff96aef4480))

## [1.62.3](https://github.com/ziobob94/fishlog-client/compare/client-v1.62.2...client-v1.62.3) (2026-11-12)


### Bug Fixes

* **meteo:** allinea la pagina Meteo al mockup 56 (riquadri con icone, badge modello, colpo d'occhio a due colonne, confronto prima delle ore) ([a540b79](https://github.com/ziobob94/fishlog-client/commit/a540b791e97a1c60894e576893edc6df251b2b6e))
* **meteo:** ore, giorni e maree come nel mockup 56 ([92f405e](https://github.com/ziobob94/fishlog-client/commit/92f405e813118868193bbc4b166daeaf3fea3253))
* **post:** rimuove il bordo ridondante sotto l'header nel dettaglio post ([e2cd467](https://github.com/ziobob94/fishlog-client/commit/e2cd4677b92f9fada356329ca27ca7aeb559d427))

## [1.62.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.62.1...client-v1.62.2) (2026-11-12)


### Bug Fixes

* **chat:** il vocale parte al primo tocco (stato play legato agli eventi dell'audio) ([4eb536e](https://github.com/ziobob94/fishlog-client/commit/4eb536e0122cbe7466351aaaee94d313ca668bee))

## [1.62.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.62.0...client-v1.62.1) (2026-11-12)


### Bug Fixes

* le notifiche di like/commento aprono il post collegato ([#115](https://github.com/ziobob94/fishlog-client/issues/115)) ([d2c9024](https://github.com/ziobob94/fishlog-client/commit/d2c902495a9e8227ad6afc797bb561a6b3c908f8))

# [1.62.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.61.1...client-v1.62.0) (2026-11-12)


### Features

* «In stagione» e «Tutte» nella ricerca specie ([ff01aa6](https://github.com/ziobob94/fishlog-client/commit/ff01aa6d213a8b4c225b6ffaddb771ef71bfaf35))

## [1.61.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.61.0...client-v1.61.1) (2026-11-12)


### Bug Fixes

* **media:** metro graduato solo sui placeholder, non sulle foto reali ([967f11a](https://github.com/ziobob94/fishlog-client/commit/967f11a963a8bfbcd9a8b33e0b6e117ac7d4349a))

# [1.61.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.60.2...client-v1.61.0) (2026-11-12)


### Bug Fixes

* **stories:** rende leggibili le CTA su ogni sfondo e non taglia la foto ([ae3c772](https://github.com/ziobob94/fishlog-client/commit/ae3c772bc5309334f3feba4cb8c769471318f697))


### Features

* **uscite:** aggiungi e modifica catture su uscita conclusa, form a sezioni Principali/Altri dettagli ([4b75e7d](https://github.com/ziobob94/fishlog-client/commit/4b75e7d67ec85e3207d25cf5bfe658af021b6878))

## [1.60.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.60.1...client-v1.60.2) (2026-11-12)


### Bug Fixes

* **home:** il mappamondo torna visibile (larghezza a 0 nella griglia dell'accordion) ([ea95632](https://github.com/ziobob94/fishlog-client/commit/ea95632302009bec2e97355075f2d6267808b0c2)), closes [#107](https://github.com/ziobob94/fishlog-client/issues/107)

## [1.60.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.60.0...client-v1.60.1) (2026-11-12)


### Bug Fixes

* **session:** metro graduato solo sul placeholder senza foto ([7bad53a](https://github.com/ziobob94/fishlog-client/commit/7bad53a9af76a6dde648fa1846d94c0332da3675))
* **session:** mostra le foto intere nel dettaglio uscita e nel feed senza tagliarle ([3a2c3c1](https://github.com/ziobob94/fishlog-client/commit/3a2c3c1dc8dbad5ac5b8a06b15596538385dd52d))

# [1.60.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.59.2...client-v1.60.0) (2026-11-12)


### Features

* **home:** riassetto di legenda, suggerimento ed elenco uscite sotto la mappa ([0e0e18c](https://github.com/ziobob94/fishlog-client/commit/0e0e18ca10c64d75b41afe1bc0d7afb86ee8094b))

## [1.59.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.59.1...client-v1.59.2) (2026-11-12)


### Bug Fixes

* **home:** spazio uniforme tra i blocchi del meteo aperto ([cad51a6](https://github.com/ziobob94/fishlog-client/commit/cad51a6925940f95d6497636d1df18083e5927d4))

## [1.59.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.59.0...client-v1.59.1) (2026-11-12)


### Bug Fixes

* **home:** rimuove il pulsante «Espandi» dal mappamondo ([2188717](https://github.com/ziobob94/fishlog-client/commit/218871728e490d764dac0ef79a08b5878cb158fb))

# [1.59.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.58.1...client-v1.59.0) (2026-11-12)


### Bug Fixes

* conteggi della Classifica (media delle catture, uscite e catture nel podio) ([f5f1b14](https://github.com/ziobob94/fishlog-client/commit/f5f1b14c823a256df0ac2243a074189e041b8c1a))


### Features

* **home:** meteo e «Le tue pescate» ad accordion con stato ricordato ([2facc6d](https://github.com/ziobob94/fishlog-client/commit/2facc6d271fa8280a60e0f96c112125b78af3641))

## [1.58.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.58.0...client-v1.58.1) (2026-11-11)


### Bug Fixes

* spazio in fondo alla pagina per bottom bar e safe-area, il contenuto non resta coperto ([62ad811](https://github.com/ziobob94/fishlog-client/commit/62ad8110f9c2b331cad029e8d3da3b2bddf0d0ad))

# [1.58.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.57.0...client-v1.58.0) (2026-11-11)


### Bug Fixes

* mappamondo della Home come prima dell'espansione (compatto, senza «Espandi») ([8568605](https://github.com/ziobob94/fishlog-client/commit/85686059a3de9c11c5d0453077cf064824345c93))
* **motion:** animazioni più affidabili su iOS (comparsa liste, direzione pagina, swipe di sistema, diagnostica fps) ([0579bfa](https://github.com/ziobob94/fishlog-client/commit/0579bfa05cfbdc5b37ed805af409de1246542347))


### Features

* **home:** badge meteo compatto più leggibile ([ec3a7f9](https://github.com/ziobob94/fishlog-client/commit/ec3a7f9efb61642e804f376ec6f3007aeb1c5b5b))

# [1.57.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.56.0...client-v1.57.0) (2026-11-11)


### Features

* scheda meteo Home ad accordion, mappamondo come in origine ([25213cc](https://github.com/ziobob94/fishlog-client/commit/25213cce48a8612e9aae8e2e94966480479984c9))
* scheda meteo Home completa solo a mappamondo espanso, altrimenti compatta ([a2f38b0](https://github.com/ziobob94/fishlog-client/commit/a2f38b0afdfe5da85367b514700b930de2a75b5e))
* tasto «Aggiorna» nella scheda meteo della Home ([bfa1bc0](https://github.com/ziobob94/fishlog-client/commit/bfa1bc0632b7821f9842c5b81089c63464de23ff))

# [1.56.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.55.1...client-v1.56.0) (2026-11-11)


### Bug Fixes

* pesci probabili, con soli dati di stagione niente «Molto probabile» ([55b897b](https://github.com/ziobob94/fishlog-client/commit/55b897bf2f47d13ca71c261eb9141194d95ee194))


### Features

* «Confronta con 3bmeteo» una sola volta, in fondo alla pagina Meteo ([541aa73](https://github.com/ziobob94/fishlog-client/commit/541aa730e3fa58ef2fddc8b3db79670bb4781cfe))
* meteo ora per ora continuo con alba e tramonto, fix dettaglio di oggi ([d8866cc](https://github.com/ziobob94/fishlog-client/commit/d8866ccfd410c5594846509e4822dbeb833de652))

## [1.55.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.55.0...client-v1.55.1) (2026-11-11)


### Bug Fixes

* posizione attivabile dalla Home e mappamondo espanso a tutto schermo ([ddbb0ba](https://github.com/ziobob94/fishlog-client/commit/ddbb0ba879ef2d149c045228d13b8b749309ffa2))

# [1.55.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.54.4...client-v1.55.0) (2026-11-11)


### Features

* home con meteo in evidenza, mappamondo espandibile e confronto con 3bmeteo ([1326ed7](https://github.com/ziobob94/fishlog-client/commit/1326ed7f6c7e210ebc27a18b81b489b0cfe501b4))

## [1.54.4](https://github.com/ziobob94/fishlog-client/compare/client-v1.54.3...client-v1.54.4) (2026-11-11)


### Bug Fixes

* **market:** top bar fissa durante lo scroll su mobile ([a047242](https://github.com/ziobob94/fishlog-client/commit/a047242decaf31e63f1eb1f797f3fd69f4d14395))

## [1.54.3](https://github.com/ziobob94/fishlog-client/compare/client-v1.54.2...client-v1.54.3) (2026-11-11)


### Bug Fixes

* **uscite:** top bar fissa durante lo scroll su mobile ([881ca18](https://github.com/ziobob94/fishlog-client/commit/881ca187f22dc67c0ee67ceba480c04053b0fac4))

## [1.54.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.54.1...client-v1.54.2) (2026-11-11)


### Bug Fixes

* **chat:** blocca lo scroll del documento nelle viste a scroll interno ([3b4e5de](https://github.com/ziobob94/fishlog-client/commit/3b4e5de7f19e1b16b01804c5b960a2af87fc018a))
* **chat:** vincola l'altezza delle viste fullHeight così scorre solo la lista messaggi ([4f3225b](https://github.com/ziobob94/fishlog-client/commit/4f3225b7c99f308dff4acf580f12fe6f586cef73))

## [1.54.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.54.0...client-v1.54.1) (2026-11-11)


### Bug Fixes

* barra di navigazione inferiore più compatta (altezza e safe-area) ([f8ddd92](https://github.com/ziobob94/fishlog-client/commit/f8ddd92eac2fb647f3733a903ca8546c7b008ac0))
* riduce lo spazio vuoto sotto la topbar su mobile ([6438494](https://github.com/ziobob94/fishlog-client/commit/643849499eca7705c7a0a098387fce09a97591cd))

# [1.54.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.53.0...client-v1.54.0) (2026-11-11)


### Bug Fixes

* **feed:** badge chat tagliato in cima all'intestazione ([b003cc9](https://github.com/ziobob94/fishlog-client/commit/b003cc94456adb6095ad6a170c34c78115870c0c))


### Features

* meteo 7/15 giorni, dettaglio del giorno, icone WMO e attività dei pesci ([a1621d6](https://github.com/ziobob94/fishlog-client/commit/a1621d62ec1fcd9cae0e81eebe8bb2c335bd0841))

# [1.53.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.52.0...client-v1.53.0) (2026-11-11)


### Features

* diagnostica animazioni in Profilo (impostazioni, preferenza di sistema, prova di transizione CSS, build) ([a76ca99](https://github.com/ziobob94/fishlog-client/commit/a76ca995ec592ea0f4373b931a183141e8d92bf4))

# [1.52.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.51.1...client-v1.52.0) (2026-11-11)


### Features

* numeri del profilo cliccabili e pagina classifica catture ([e537631](https://github.com/ziobob94/fishlog-client/commit/e537631061787c46eca6d5f85ef9a1724271cc95))

## [1.51.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.51.0...client-v1.51.1) (2026-11-11)


### Bug Fixes

* le animazioni tornano su mobile con l'impostazione «Animazioni complete» ([30e999a](https://github.com/ziobob94/fishlog-client/commit/30e999ac7b1d89cc00a764cc004db2345a03ebe4))

# [1.51.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.50.0...client-v1.51.0) (2026-11-11)


### Bug Fixes

* conteggio visualizzazioni storie ([3b48012](https://github.com/ziobob94/fishlog-client/commit/3b480124ef4e3447dcae3566237bf10539f8fb95))


### Features

* ora per ora fino a 7 giorni (un giorno alla volta) e previsioni a 15 giorni con fonte dichiarata ([f9362d5](https://github.com/ziobob94/fishlog-client/commit/f9362d5b5e8a404615a60920a528c8117ba376df))

# [1.50.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.49.0...client-v1.50.0) (2026-11-11)


### Features

* grafico dell'altezza dell'onda (48 h) e messaggio quando le maree non sono disponibili ([1a094be](https://github.com/ziobob94/fishlog-client/commit/1a094be1a4c896c89ef80ae57290d73187384c9d))

# [1.49.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.48.0...client-v1.49.0) (2026-11-11)


### Features

* collegamenti al meteo nella Home (accesso rapido e titolo della scheda) ([4426ea8](https://github.com/ziobob94/fishlog-client/commit/4426ea8eee4b2c212cc31075844a4c3537bd39bf))
* pannello Meteo e mare (pagina /meteo, scheda Home, cache offline, quota Google in Admin) ([2eb44ae](https://github.com/ziobob94/fishlog-client/commit/2eb44aec083cd38cda33180334ee63662305f24c))

# [1.48.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.47.2...client-v1.48.0) (2026-11-11)


### Features

* meteo di uscita e Home dal server (/api/weather) invece di Open-Meteo diretto ([4cddd44](https://github.com/ziobob94/fishlog-client/commit/4cddd4418c03f4a5d71b2e724fd829abcb7e9123))

## [1.47.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.47.1...client-v1.47.2) (2026-11-11)


### Bug Fixes

* loader Google Maps non duplica i tag dopo un errore, pulsante Riprova senza ricaricare la pagina ([1d0826b](https://github.com/ziobob94/fishlog-client/commit/1d0826b81d805da1d709e9a63bd3f97df8fb2932))

## [1.47.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.47.0...client-v1.47.1) (2026-11-11)


### Bug Fixes

* loader Google Maps singleton con callback, errore 'script vuoto' distinto dal blocco di rete (referrer), debug aggiornato ([7878e02](https://github.com/ziobob94/fishlog-client/commit/7878e02b51ac4e58a29b3f24d36cc3920f0eaee5))

# [1.47.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.46.1...client-v1.47.0) (2026-11-11)


### Features

* errori di Google Maps diagnosticabili (chiave, referrer, API, fatturazione, script bloccato, timeout) in UI e console ([26f94f7](https://github.com/ziobob94/fishlog-client/commit/26f94f706405dade638941da78765becf31638fb))

## [1.46.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.46.0...client-v1.46.1) (2026-11-11)


### Bug Fixes

* azioni dell'annuncio compatte e allineate a destra, pill di stato senza freccia sovrapposta ([e397dd9](https://github.com/ziobob94/fishlog-client/commit/e397dd9a17060583d40ec7d1cceb24a27fd4f787))

# [1.46.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.45.0...client-v1.46.0) (2026-11-11)


### Features

* tutte le mappe su Google Maps (Home e dettaglio), controlli sotto la mappa, avviso se manca la chiave; rimosso MapLibre/Esri ([23998b6](https://github.com/ziobob94/fishlog-client/commit/23998b6419b6c77ff51ac9943b1b40aa69747d25))

# [1.45.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.44.1...client-v1.45.0) (2026-11-11)


### Features

* luoghi con Google (Places, Geocoding, Maps) in tutti i campi, regione e coordinate coerenti; fix foglio mappa che si chiudeva con due dita ([360cd66](https://github.com/ziobob94/fishlog-client/commit/360cd66828ca452b2bd5dad772cb2d7ad860a336))

## [1.44.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.44.0...client-v1.44.1) (2026-11-11)


### Bug Fixes

* animazioni pagina visibili anche con Riduci movimento, transizione tra i tab del Market, visualizzazioni mostrate nel dettaglio annuncio ([6883ff1](https://github.com/ziobob94/fishlog-client/commit/6883ff1d73fb35c386ae563014f12ca82cf789f9))

# [1.44.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.43.0...client-v1.44.0) (2026-11-11)


### Features

* azioni dell'annuncio come icone sotto la foto, a destra; barra in basso solo per Contatta ([32df799](https://github.com/ziobob94/fishlog-client/commit/32df7996ad3606b8f807b84601fb87e4d27b6fde))

# [1.43.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.42.1...client-v1.43.0) (2026-11-11)


### Features

* input luogo unico con suggerimenti, posizione e scelta su mappa; nomi in italiano/latino ([f0edccf](https://github.com/ziobob94/fishlog-client/commit/f0edccfc02f5e2316b326d0c34f358494c98b263))

## [1.42.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.42.0...client-v1.42.1) (2026-11-11)


### Bug Fixes

* le pagine a tutta larghezza non vengono più tagliate ai bordi (contenitore delle transizioni) ([a2189fe](https://github.com/ziobob94/fishlog-client/commit/a2189fe7cc10c9b1c48302d9dfa3d0c6ffb9ec82))

# [1.42.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.41.1...client-v1.42.0) (2026-11-11)


### Features

* visibilità annunci, privacy messaggi dal Market, azioni a icone, visualizzazioni uniche ([2e3854c](https://github.com/ziobob94/fishlog-client/commit/2e3854c7e5570277ca3dca1a9dd08349abcb48c1))

## [1.41.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.41.0...client-v1.41.1) (2026-11-11)


### Bug Fixes

* icona chat a bolla ovunque (il Social usava l'aeroplanino) ([ea7d141](https://github.com/ziobob94/fishlog-client/commit/ea7d1413bed7eb4effaed03f94d518698721f576))

# [1.41.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.40.0...client-v1.41.0) (2026-11-11)


### Features

* sistema di movimento (token, transizioni di pagina, toast, fogli, dialoghi, like, pull to refresh) ([478a3de](https://github.com/ziobob94/fishlog-client/commit/478a3de9189541b2124fa7f16dd421f208557625))

# [1.40.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.39.1...client-v1.40.0) (2026-11-11)


### Features

* UserAvatar con anello storia e tocco storia o profilo ([f6bd44c](https://github.com/ziobob94/fishlog-client/commit/f6bd44cdb62ae5821bef5099ceeac7d56dbae4ec))

## [1.39.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.39.0...client-v1.39.1) (2026-11-10)


### Bug Fixes

* **pwa:** icone di installazione dal nuovo logo (apple-touch-icon, manifest, maskable, favicon) con URL versionati ([18d7726](https://github.com/ziobob94/fishlog-client/commit/18d7726e12268b17d0d8cfe07ecea5bcecd25cac))

# [1.39.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.38.1...client-v1.39.0) (2026-11-10)


### Features

* **market:** percorso venditore per privati senza P.IVA, documenti o verifica; i negozi restano verificati ([2dbf01e](https://github.com/ziobob94/fishlog-client/commit/2dbf01e601c31808857a64a87bbd05b18d6cad2c))

## [1.38.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.38.0...client-v1.38.1) (2026-11-10)


### Bug Fixes

* **nav:** menu hamburger di nuovo disponibile su mobile (Home e intestazioni delle schermate principali) ([1e1cc83](https://github.com/ziobob94/fishlog-client/commit/1e1cc832166a24e35a90d5f9e79e45629eea2177))

# [1.38.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.37.0...client-v1.38.0) (2026-11-10)


### Features

* **design:** Dettaglio uscita, Modifica uscita, Specie, Classifica, Accesso, Registrazione, Venditore allineati ai mockup; iniziali a due lettere ([2e1d358](https://github.com/ziobob94/fishlog-client/commit/2e1d3582395c50492c1da5d6df2d09b3070bccc9))

# [1.37.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.36.0...client-v1.37.0) (2026-11-10)


### Features

* **design:** intestazioni per schermata, Uscite, Chat, Amici, Nuovo gruppo, Nuovo annuncio, Home e Profilo allineati al design ([ecd95e0](https://github.com/ziobob94/fishlog-client/commit/ecd95e0c0e8f88932b23e08ae67fb1d9ebc1a2cd))

# [1.36.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.35.0...client-v1.36.0) (2026-11-10)


### Features

* **design:** restyling Chat (lista, conversazione, allegati) e Market (testata, chip, filtri, card, dettaglio annuncio) ([719cd50](https://github.com/ziobob94/fishlog-client/commit/719cd503a82e424a0e12ff5460c1cbb3df577fac))

# [1.35.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.34.0...client-v1.35.0) (2026-11-10)


### Features

* **design:** Nuovo post con uscita collegata e cattura in evidenza, cornice a metro sui post ([6ca8e5e](https://github.com/ziobob94/fishlog-client/commit/6ca8e5e0d5b3bf109666a72bd91ed843a748f247))
* **design:** pagina Notifiche con gruppi, azioni sulle richieste e nuovi tipi ([9351b51](https://github.com/ziobob94/fishlog-client/commit/9351b51a938eae17ff6af031e2a40e1da560d033))
* **design:** restyling Amici e Gruppi ([7fc88d4](https://github.com/ziobob94/fishlog-client/commit/7fc88d445f5e3b7d9e63cc7761eeb5ad273f64df))
* **market:** logo del negozio (carica, scheda negozio e vetrina), commenti rifiniti ([1b11e5d](https://github.com/ziobob94/fishlog-client/commit/1b11e5daf73dcfb5becebda06579f84435d52841))

# [1.34.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.33.0...client-v1.34.0) (2026-11-10)


### Bug Fixes

* **forms:** collega etichette e campi, caselle e radio con dimensione propria, hover link accessibile ([11fda94](https://github.com/ziobob94/fishlog-client/commit/11fda94f4062b750d73dfddbd48ff4194a27f9de))


### Features

* **design:** classifica con podio e punteggi in mono ([cc476bf](https://github.com/ziobob94/fishlog-client/commit/cc476bf2b96f10d4b4fecbda9754063a51d43ef7))
* **design:** scelta tema a segmenti nel profilo ([cdce764](https://github.com/ziobob94/fishlog-client/commit/cdce7648a8cd234a5fa41b4ecb747c0b0cab1706))
* **market:** caricamento del documento di verifica nel percorso venditore e vista admin ([69c7c43](https://github.com/ziobob94/fishlog-client/commit/69c7c43500cb205edddc9c63476945dbe18dcffd))

# [1.33.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.32.0...client-v1.33.0) (2026-11-09)


### Features

* **design:** filtri uscite a chip, sezioni numerate del form, chat e specie rifiniti ([9800568](https://github.com/ziobob94/fishlog-client/commit/9800568b3f7afa73f83dca3b10382829cf7e65e8))
* **design:** fondamenta, guscio e componenti distintivi del restyling ([c349449](https://github.com/ziobob94/fishlog-client/commit/c349449e39fd4858112acd7e0ae401e09d46b4dc))
* **design:** restyling Accesso e Registrazione con isobate e galleggiante ([4e4517c](https://github.com/ziobob94/fishlog-client/commit/4e4517c3d5fdb33dc14aaaf44c6f00d83dd879d2))
* **design:** restyling dettaglio uscita, card community/market, colori testo accessibili ([81de015](https://github.com/ziobob94/fishlog-client/commit/81de0154fed860d8699fc169616ac036df9948ae))
* **design:** restyling Home, Uscite e card uscita; testo scuro sui riempimenti ocean ([df12a2d](https://github.com/ziobob94/fishlog-client/commit/df12a2d25188a4dc52390b2e4fb70427c0071f93))
* **design:** statistiche con grafico per mese e specie più catturate ([514de68](https://github.com/ziobob94/fishlog-client/commit/514de688826b0f88d8ce556d27b02768eb738f44))
* **design:** tab e icone a 44 px, focus visibile, reduced-motion, tab Market riordinate ([d965041](https://github.com/ziobob94/fishlog-client/commit/d9650418342874ad2f4b993695ed48dd37aeca6c))
* **home:** mappamondo con le tue pescate (d3-geo + world-atlas), logo che segue il tema ([79582d4](https://github.com/ziobob94/fishlog-client/commit/79582d47b509fe0f2bca2332f734701ffae52c9c))
* **market:** percorso venditore (richiesta, stato verifica, configura negozio) ([9854b1f](https://github.com/ziobob94/fishlog-client/commit/9854b1f5245a8fd178d485b4f0c4d225144b981d))
* **market:** senza verifica «Vendi» porta al percorso venditore ([4dcfd7b](https://github.com/ziobob94/fishlog-client/commit/4dcfd7b164cc67dced410583b626bc19b928a32b))

# [1.32.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.31.0...client-v1.32.0) (2026-11-09)


### Features

* tasto Installa app (PWA manifest, service worker, prompt Android e istruzioni iOS) ([#10](https://github.com/ziobob94/fishlog-client/issues/10)) ([0175d0a](https://github.com/ziobob94/fishlog-client/commit/0175d0af9b0c27182aec18d7d4b46f2f56447155))

# [1.31.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.30.0...client-v1.31.0) (2026-10-07)


### Features

* **home:** sezioni principali community, market, specie e footer compatto ([cd0df8b](https://github.com/ziobob94/fishlog-client/commit/cd0df8b095692187b03196ef36d1ed685b5903f1))

# [1.30.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.29.0...client-v1.30.0) (2026-10-07)


### Features

* **home:** home con zone, Oggi in mare, sezioni con CTA e footer ricco ([10f8a8a](https://github.com/ziobob94/fishlog-client/commit/10f8a8a379475e309764710861a97c1c517e691c))

# [1.29.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.28.0...client-v1.29.0) (2026-10-07)


### Features

* **home:** hero condizioni live e hub raggruppato ([7e5e29a](https://github.com/ziobob94/fishlog-client/commit/7e5e29a062b37bbe295907ca8514c118dd026d15))

# [1.28.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.27.0...client-v1.28.0) (2026-10-07)


### Features

* classifica leggera su contenuto pubblico ([ace3753](https://github.com/ziobob94/fishlog-client/commit/ace37530ef99aec073b4b315eb27bedb0267c083))

# [1.27.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.26.0...client-v1.27.0) (2026-10-07)


### Features

* widget "Oggi dove sei" in home (condizioni live) ([ff2de03](https://github.com/ziobob94/fishlog-client/commit/ff2de039e984d2077597a87212480b0b93886896))

# [1.26.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.25.0...client-v1.26.0) (2026-10-07)


### Features

* normativa con fonte citata + restyle scheda specie ([5519ea5](https://github.com/ziobob94/fishlog-client/commit/5519ea5b3a2882cb3fa3279a363f4c6cb8428c18))

# [1.25.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.24.0...client-v1.25.0) (2026-10-07)


### Features

* suggeritore attrezzatura dai dati reali (filtri su scheda specie) ([bf6ef9d](https://github.com/ziobob94/fishlog-client/commit/bf6ef9d71c153a606218ce3e8aa3f86057616827))

# [1.24.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.23.0...client-v1.24.0) (2026-10-07)


### Features

* scheda specie pubblica con calendario ed esche dai dati reali ([c8769ca](https://github.com/ziobob94/fishlog-client/commit/c8769ca9d7572beb03d7b9720920c4e8d535af7a))

# [1.23.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.22.2...client-v1.23.0) (2026-09-10)


### Features

* tab eBay per prima nel market (provvisorio) ([a17f97e](https://github.com/ziobob94/fishlog-client/commit/a17f97e7fba21a28166b9b351a7c8c757f5b071a))

## [1.22.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.22.1...client-v1.22.2) (2026-09-10)


### Bug Fixes

* badge eBay poco leggibile sopra le foto chiare ([8ea8049](https://github.com/ziobob94/fishlog-client/commit/8ea80496c72ffce23861ce98dcf1cd9fe076466d))

## [1.22.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.22.0...client-v1.22.1) (2026-09-10)


### Bug Fixes

* switch delle tab del market a larghezza piena e segmenti uguali ([2559a0b](https://github.com/ziobob94/fishlog-client/commit/2559a0bb42f7f54f5728a6316feabfecb640537f))

# [1.22.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.21.3...client-v1.22.0) (2026-09-10)


### Features

* market in 3 tab distinte (Annunci / Negozi / eBay) ([3409174](https://github.com/ziobob94/fishlog-client/commit/3409174622513a2de64e85131e7b3906de02e838))

## [1.21.3](https://github.com/ziobob94/fishlog-client/compare/client-v1.21.2...client-v1.21.3) (2026-09-09)


### Bug Fixes

* rimossa l'icona ridondante "nuovo gruppo" dalla lista chat ([0791127](https://github.com/ziobob94/fishlog-client/commit/0791127a0a482ffab8814e26339b9fa9d27896a9))

## [1.21.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.21.1...client-v1.21.2) (2026-09-09)


### Bug Fixes

* filtri e paginazione dei risultati eBay nel market ([256f842](https://github.com/ziobob94/fishlog-client/commit/256f8422d1cd4b11983eae5b2da27111f798393c))

## [1.21.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.21.0...client-v1.21.1) (2026-09-09)


### Bug Fixes

* allineamento messaggi, separatori di giornata, bolle più compatte ([0075437](https://github.com/ziobob94/fishlog-client/commit/0075437053a5cdd03f3bacf848e27f2aa5fe8954))

# [1.21.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.20.0...client-v1.21.0) (2026-09-09)


### Features

* chat di gruppo (client) ([ed3da46](https://github.com/ziobob94/fishlog-client/commit/ed3da46c93000a73516ee17d669407d101ae6abb))

# [1.20.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.19.0...client-v1.20.0) (2026-09-09)


### Features

* preferiti nella lista chat e divisori tra le righe ([f9f435d](https://github.com/ziobob94/fishlog-client/commit/f9f435d91fc841b446222418db6d9050667cd8f6))

# [1.19.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.18.0...client-v1.19.0) (2026-09-09)


### Features

* tab "Negozi" nel market e vetrina pubblica di un negozio ([84582c4](https://github.com/ziobob94/fishlog-client/commit/84582c49b238be1da60e5347bd396258a425f1a8))

# [1.18.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.17.2...client-v1.18.0) (2026-09-09)


### Features

* bottom nav mobile con le sezioni principali, nascosta in chat ([8b58890](https://github.com/ziobob94/fishlog-client/commit/8b58890d2a4e4b88472b67e91c019bfb34585b39))

## [1.17.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.17.1...client-v1.17.2) (2026-09-09)


### Bug Fixes

* mostra agli admin il dettaglio errore della ricerca eBay del market ([3eb4c89](https://github.com/ziobob94/fishlog-client/commit/3eb4c89032b8fd9210e486dc4a67226aa37eb524))

## [1.17.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.17.0...client-v1.17.1) (2026-09-08)


### Bug Fixes

* checkbox attrezzatura del sondaggio market rese illeggibili dallo stile globale label ([70dd9bd](https://github.com/ziobob94/fishlog-client/commit/70dd9bde000d9c26fd82a2f2dabb9649025d6d82))

# [1.17.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.16.0...client-v1.17.0) (2026-09-08)


### Features

* sondaggio opzionale sulle preferenze market + sezione profilo ([8efd574](https://github.com/ziobob94/fishlog-client/commit/8efd57461e39e751713cc2bc11672eb9ff18e484))

# [1.16.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.15.0...client-v1.16.0) (2026-09-07)


### Features

* mostra stato verifica negozio in profilo, market e admin ([bed2f31](https://github.com/ziobob94/fishlog-client/commit/bed2f31b0add047ab4dff22741d05ee3c2f59bba))

# [1.15.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.14.6...client-v1.15.0) (2026-09-07)


### Features

* aggiungi market (annunci P2P, vetrine negozio, fallback eBay) ([3c946da](https://github.com/ziobob94/fishlog-client/commit/3c946daf3345466e9912918576376617fcaf278c))

## [1.14.6](https://github.com/ziobob94/fishlog-client/compare/client-v1.14.5...client-v1.14.6) (2026-09-06)


### Bug Fixes

* badge stato richiesta va su due righe nella lista amici suggeriti ([d787e8f](https://github.com/ziobob94/fishlog-client/commit/d787e8f14f57f1a0e42e9ee2987dfde1209b7fbc))

## [1.14.5](https://github.com/ziobob94/fishlog-client/compare/client-v1.14.4...client-v1.14.5) (2026-09-06)


### Bug Fixes

* pannello notifiche fuori schermo su mobile ([11c4559](https://github.com/ziobob94/fishlog-client/commit/11c455961311c3402767419d4cd1b5a9400b33a1))

## [1.14.4](https://github.com/ziobob94/fishlog-client/compare/client-v1.14.3...client-v1.14.4) (2026-09-06)


### Bug Fixes

* bottone rimozione amico come icona con conferma, overflow righe liste ([c32ffd8](https://github.com/ziobob94/fishlog-client/commit/c32ffd8f62e334b3a67cf6620e45e60fe78f8a9b))

## [1.14.3](https://github.com/ziobob94/fishlog-client/compare/client-v1.14.2...client-v1.14.3) (2026-09-06)


### Bug Fixes

* aggiungi padding alla header della chat e migliora la gestione dei messaggi ([846dd4d](https://github.com/ziobob94/fishlog-client/commit/846dd4de2ae3be44de91646cc8f8b86b2e2f26bd))

## [1.14.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.14.1...client-v1.14.2) (2026-09-06)


### Bug Fixes

* chat a tutta altezza invece di calcolo vh approssimato ([94402c6](https://github.com/ziobob94/fishlog-client/commit/94402c6945857738780c4597662d039efeb5f3a7))

## [1.14.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.14.0...client-v1.14.1) (2026-09-06)


### Bug Fixes

* layout chat (input coperto dal menu) e link Market mancante in sidebar ([b09495a](https://github.com/ziobob94/fishlog-client/commit/b09495a335b451e70f607bdbf2f1afe7f7e148b9))

# [1.14.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.13.1...client-v1.14.0) (2026-09-06)


### Features

* modifica/eliminazione messaggi, larghezza minima bubble, chat senza riquadro ([7e44d2a](https://github.com/ziobob94/fishlog-client/commit/7e44d2a25af6dd013ad5a560e630c22eea1a9fd6))

## [1.13.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.13.0...client-v1.13.1) (2026-09-06)


### Bug Fixes

* vocali illeggibili su alcuni dispositivi (durata 0 / errore) ([855a55d](https://github.com/ziobob94/fishlog-client/commit/855a55d580e515d3868a4bf023600b510dcf1bda))

# [1.13.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.12.0...client-v1.13.0) (2026-09-06)


### Features

* chat completa - orario, media, file, posizione, vocali ([13536bc](https://github.com/ziobob94/fishlog-client/commit/13536bc51b9835c6e7c456e817d0018cb9e4f9b3))

# [1.12.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.11.2...client-v1.12.0) (2026-09-06)


### Features

* elimina singola notifica o svuota il centro notifiche ([7c4fafc](https://github.com/ziobob94/fishlog-client/commit/7c4fafc60b9fd698000bec266078c0c162e671f6))

## [1.11.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.11.1...client-v1.11.2) (2026-09-06)


### Bug Fixes

* sincronizza il centro notifiche quando la chat viene letta altrove ([93b7d61](https://github.com/ziobob94/fishlog-client/commit/93b7d61e975a22b011965bb487efb94856d19c09))

## [1.11.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.11.0...client-v1.11.1) (2026-09-06)


### Bug Fixes

* aggiorna la lista chat in realtime alla ricezione di un messaggio ([9cc2a9c](https://github.com/ziobob94/fishlog-client/commit/9cc2a9c53ba257b2e500f6ba41988c4656ae4fb7))

# [1.11.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.10.0...client-v1.11.0) (2026-09-06)


### Features

* centro notifiche realtime e fix badge amicizie/chat ([206536c](https://github.com/ziobob94/fishlog-client/commit/206536c50a1ffa2a145d580e5862ff4a72cfa008))

# [1.10.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.9.0...client-v1.10.0) (2026-09-06)


### Features

* Aggiungi margine per i pulsanti OAuth nelle viste di login e registrazione ([d2ca57e](https://github.com/ziobob94/fishlog-client/commit/d2ca57e32b8f2cf8b8f1051c7d8e57bc13ce1f42))

# [1.9.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.8.0...client-v1.9.0) (2026-09-06)


### Features

* Aggiungi componente PasswordInput e integra in diverse viste per migliorare la gestione delle password ([8cab9c5](https://github.com/ziobob94/fishlog-client/commit/8cab9c56d3a791f63402ddbcbeca469c585f6e0d))

# [1.8.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.7.0...client-v1.8.0) (2026-09-06)


### Features

* Aggiungi funzionalità di auto-compilazione per meteo e condizioni acqua, con miglioramenti UI e messaggi di avviso ([86e6511](https://github.com/ziobob94/fishlog-client/commit/86e651121be2a98675b2cbde7f2e7a631e974445))

# [1.7.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.6.0...client-v1.7.0) (2026-09-06)


### Features

* Aggiungi messaggio per chat senza amici e stile per i pulsanti OAuth nella pagina di login ([4d60e48](https://github.com/ziobob94/fishlog-client/commit/4d60e48918bb0eb6f7e92af31934d15a8ea0aee9))

# [1.6.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.5.0...client-v1.6.0) (2026-09-06)


### Features

* Aggiungi gestione degli errori di caricamento dei chunk e ricarica della pagina ([d4c7fa2](https://github.com/ziobob94/fishlog-client/commit/d4c7fa2447bbf0e1f0495c61127a95b88a85ea1d))

# [1.5.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.4.0...client-v1.5.0) (2026-09-06)


### Features

* Aggiungi funzionalità di ricerca e invio richieste di amicizia nella chat ([825b1e6](https://github.com/ziobob94/fishlog-client/commit/825b1e601f56f9fa83c69addb5a58571b9b223bb))

# [1.4.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.3.0...client-v1.4.0) (2026-09-06)


### Features

* Aggiungi gestione delle preferenze di notifica nel profilo utente ([f10fd16](https://github.com/ziobob94/fishlog-client/commit/f10fd168f703f03a52481335594bc735eadc9182))
* Aggiungi gestione delle richieste di amicizia e badge di notifica nel profilo ([a8f0bd8](https://github.com/ziobob94/fishlog-client/commit/a8f0bd8af8a1e0ebecdac73b4008432a923bf206))

# [1.3.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.2.3...client-v1.3.0) (2026-09-06)


### Features

* Aggiungi funzionalità di ricerca per posizione nella vista eventi ([04a6baa](https://github.com/ziobob94/fishlog-client/commit/04a6baa55306e52d52bd8689b8c4156108114e3f))

## [1.2.3](https://github.com/ziobob94/fishlog-client/compare/client-v1.2.2...client-v1.2.3) (2026-09-06)


### Bug Fixes

* Aggiungi filtri per data e posizione nella vista feed ([9e93047](https://github.com/ziobob94/fishlog-client/commit/9e93047af3896a441cb62f1feb1ab0478e7590cf))

## [1.2.2](https://github.com/ziobob94/fishlog-client/compare/client-v1.2.1...client-v1.2.2) (2026-09-05)


### Bug Fixes

* comment out new session link in sidebar ([f819fc8](https://github.com/ziobob94/fishlog-client/commit/f819fc846a371620b17f02f468f6225a1594dfb1))

## [1.2.1](https://github.com/ziobob94/fishlog-client/compare/client-v1.2.0...client-v1.2.1) (2026-09-05)


### Bug Fixes

* string ([bd95ddb](https://github.com/ziobob94/fishlog-client/commit/bd95ddb78eb49b23dbba789c18cc77b3cff3a9c2))

# [1.2.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.1.0...client-v1.2.0) (2026-09-05)


### Features

* **auth:** pagine profilo, recupero password e conferma email ([7c524c3](https://github.com/ziobob94/fishlog-client/commit/7c524c34a19d2b131b85a7c1084bdd8cae1158e0))
* **i18n:** implement Italian localization for authentication and session views ([f28a4e4](https://github.com/ziobob94/fishlog-client/commit/f28a4e40f9850021171bcfe9fcfe97ee555e623a))
* **nav:** nuova home, bottom nav e sezioni market/chat/stats ([d27af80](https://github.com/ziobob94/fishlog-client/commit/d27af8029badab45de9774dd7823845aefd99897))
* **offline:** coda offline con IndexedDB e notifiche toast ([645748d](https://github.com/ziobob94/fishlog-client/commit/645748dc93c0a1e5aeed8d84ab45a91632c11d07))
* **social:** feed e bacheca personale basati sui post ([be6e7b4](https://github.com/ziobob94/fishlog-client/commit/be6e7b4453f4d71736c957308157ed56d377d7ea))

# [1.1.0](https://github.com/ziobob94/fishlog-client/compare/client-v1.0.0...client-v1.1.0) (2026-04-17)


### Features

* locations ([4cf005a](https://github.com/ziobob94/fishlog-client/commit/4cf005a401525552c5fd9fd45756aee3edfed11a))

# 1.0.0 (2026-04-16)


### Features

* add all files ([b37f05d](https://github.com/ziobob94/fishlog-client/commit/b37f05da48609af46a4055854b8a6b8191d4fca4))
* add semantic release ([2e8372c](https://github.com/ziobob94/fishlog-client/commit/2e8372c733f6cac6b96470d0fe7f9e8d7e95c945))
