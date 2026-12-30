"""Voci che nel master avevano un nome e nella versione semplice no: dove sono finite.
parita.py le divide così (vedi RAPPORTO.md, «Niente si perde»):
  1. FALLBACK    nomi di riserva di campi senza etichetta nel master (il nome era il tipo del campo): ora hanno un'etichetta vera
  2. TOPBAR      la barra in alto del master (menu, chat, notifiche, profilo) è diventata l'intestazione di pagina e il menu
  3. DATI        testo composto con i dati della pagina (una scheda, una riga, una iniziale + nome): stesso contenuto, scheda diversa
  4. it.json     il nome vecchio esiste come scritta dell'app (cambiato di posto o di tasto); parita.py lo cerca in it.json
  5. SPIEGAZIONI nomi spiegati uno a uno a mano
Quello che non sta in nessuna di queste cose resta in «NON TROVATO» e va guardato."""
import re
FALLBACK = {'submit', 'button', 'checkbox', 'time', 'number', 'text', 'post'}
TOPBAR = {'apri il menu': 'Menu / Indietro nell\'intestazione e menu a sinistra sul computer',
          'menu': 'Menu nell\'intestazione', 'chat': 'Messaggi (menu Amici e pagina Amici)',
          'notifiche': 'Avvisi nell\'intestazione', 'il mio profilo': 'Io nell\'intestazione e nel menu',
          'crea nuovo': 'Pesca e «Racconta qualcosa» nelle loro pagine', 'home': 'Casa', 'market': 'Mercatino', 'social': 'Amici', 'uscite': 'Giornate'}
DATI = [re.compile(p) for p in (r'#', r' · ', r'^[a-z]{2} [a-z]+( owner| privato)?$', r': (sereno|poco)', r'\b(ti ho mandato|ha messo mi piace|ha commentato|ti ha inviato|porto io le esche|alle sette|grazie mille|domani alle)\b',
        r'^(bagno corallo|foce del metauro|porto di fano|alba al molo|spigola|orata|sarago|cefalo|mormora)\b', r'^(oggi|lun|mar|mer|gio|ven|sab|dom) ', r'^(in corso|uscita in corso)', r'^(mese:|nessuna uscita|nessuna preferenza)',
        r'^(privata|qualsiasi|user moderator|\-\- )', r'^dettagli del vento ', r'^(la mappa non è disponibile|note il gambero|visibilità|acqua e meteo|generale|luogo luogo|note cosa|voto )', r'^(trofeo d|pescatori del molo|uscite al porto|gruppi|da leggere|negozi)')]
SPIEGAZIONI = {
    'abbigliamento': 'Mercatino, categorie: ora «Vestiti»', 'ami e terminali': 'Mercatino, categorie: ora «Ami e fili»', 'imbarcazioni': 'Mercatino, categorie: ora «Barche»',
    'cerca annunci...': 'Mercatino: «Cerca» nella colonna delle scelte e nei filtri', 'ebay': 'Mercatino: «Cerca anche su eBay» e la scelta eBay',
    'vicino a te': 'Mercatino: «Negozi vicini»', 'vedi tutti gli annunci': 'Scheda annuncio: «Vedi tutti gli annunci» (compare se il venditore ne ha altri) e sempre da «Negozi»',
    'stato, accessori inclusi, modalità di ritiro': 'Nuovo annuncio: la descrizione ha un\'altra frase d\'aiuto',
    'vendi come privato o negozio': 'Io → Vendi: «Vendi» con la scelta privato o negozio',
    'altri dettagli ora, esca, montatura, distanza, note': 'Pesce: «Aggiungi esca, ora e note»', 'modifica cattura: orata': 'Giornata: la riga del pesce (si tocca per aprirlo)',
    'modifica cattura: sarago': 'Giornata: la riga del pesce', 'modifica cattura: spigola': 'Giornata: la riga del pesce',
    'ricalcola dal gps, in un tocco': 'Cambia giornata: «Riempi da solo posto e tempo»',
    'cerca un luogo, un porto, una spiaggia…': 'Meteo → posto: «Cerca un luogo»', 'salva senigallia tra le preferite': 'Meteo: interruttore «Sì: salva Senigallia tra le preferite» / «No»',
    'esporta i miei dati': 'Io → I miei dati: «Scarica i miei dati»', 'informativa privacy': 'Link «Privacy» in fondo a ogni pagina e «Come usiamo i tuoi dati» in Io → I miei dati',
    'media condizioni nella media: spesso c\'è margine per qualche': 'Casa: «I pesci? Così così» (stessa scheda dell\'attività dei pesci)',
    'nuova prova': 'Gare: «Prepara una gara»', 'riproduci': 'Chat: «Ascolta»', 'scarica vocale': 'Chat: «Scaricalo»', 'velocità di riproduzione': 'Chat: «Cambia la velocità»',
}
