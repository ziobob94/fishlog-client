import os,glob,shutil,json,sys
sys.path.insert(0,'.')
from PIL import Image
import lib
from copertura import COP
H='/home/claude/work/handoff/design-handoff/versione-semplice/'
c=json.load(open('pub/project/canvas.json'))
for d in ('schermate','sorgenti'):
    for f in glob.glob(H+d+'/*'):
        if f.endswith(('.png','.dc.html')): os.remove(f)
ids={'Main':'0a','Colori-e-pezzi':'0b','Parole-e-regole':'0c','Niente-e-perso':'0d'}
n=0
for f in glob.glob('pub/project/*.dc.html'):
    b=os.path.basename(f)[:-8]; shutil.copy(f,H+'sorgenti/')
    i=ids.get(b) or b.split('-')[0]
    Image.open(f'shots/{i}.png').convert('RGB').quantize(128).save(H+f'schermate/{b}.png',optimize=True); n+=1
json.dump({k:v for k,v in lib.IC.items()},open(H+'componenti/icone-24px.json','w'),ensure_ascii=False,indent=1)
print(n,len(lib.IC))
s=open(H+'LEGGIMI.md').read()
a=s.index('## Schermate e file di oggi'); e=s.index('## Da sapere')
tab='''## Niente si perde

Regola che vale più delle altre: **ogni funzione di oggi resta**. La tabella dice dove va. Se una funzione dell'app non è in questa tabella, non toglierla: lasciala dov'è con colori e scritte nuovi, e segnalala.

'''
for t,rows in COP:
    tab+=f'**{t}**\n\n| Funzione di oggi | Schermata |\n|---|---|\n'+''.join(f'| {x} | {y} |\n' for x,y in rows)+'\n'
tab+='''## Schermate e file di oggi

| Codice | Schermata | File attuale |
|---|---|---|
| A1, A2, A15 | Casa, anche con mare agitato | `HomeView.vue`, `HomeNowCard.vue`, `weather/HomeWeatherCard.vue` |
| A3, A7, A8, A9 | Che tempo fa, mare, vento, altri numeri | `WeatherPage.vue`, `weather/WeatherSea.vue`, `WindRoseSheet.vue`, `WeatherPressure.vue`, `CompareForecast.vue` |
| A4, A10, A11 | Un giorno, prossimi giorni, ora per ora | `WeatherDayPage.vue`, `weather/WeatherDaily.vue`, `WeatherHourly.vue` |
| A6 | Quale posto? | `weather/WeatherPlaceBar.vue`, `form/PlaceInput.vue` |
| A12 | I pesci oggi | `components/fishing/` |
| A5, A13 | I miei posti, ordine | `components/favorites/` |
| A14 | La storia dei venti | `weather/WindRoseSheet.vue` |
| B1 | Dove peschi? | `NewSessionView.vue` |
| B2, B3 | Giornata in corso | `form/OngoingCatchForm.vue` |
| B4–B8, B11, B12 | Ho preso un pesce, particolari, montatura, ora fuori dalla giornata | `CatchFormView.vue`, `form/SpeciesQuickAdd.vue`, `form/CatchesSection.vue` |
| B13 | Manca un pesce? | `form/SpeciesQuickAdd.vue`, `SpeciesView.vue` |
| B9, B10 | Com'è andata, Bella giornata | `CloseSessionView.vue`, `form/StarRating.vue` |
| C1–C11 | Fishy a schermo intero | `FishySheet.vue`, `form/FishyPanel.vue` |
| D1, D10 | Le mie giornate, scelte | `SessionsView.vue`, `SessionFilters.vue` |
| D2, D3, D11, D19 | Una giornata, un pesce, tutti i numeri, foto grande | `SessionView.vue`, `CatchGallery.vue`, `InfoItem.vue` |
| D4–D7, D9, D12–D15, D17, D18 | Cambia i dati e le sue parti | `EditSessionView.vue`, `form/SessionForm.vue`, `MediaUploader.vue` |
| D8, D16 | Manda la giornata, pagina pubblica | `ShareSessionSheet.vue`, `SessionPublicView.vue` |
| E1, E7 | I miei pesci, dal più grande | `CatchesRankingPage.vue` |
| E2, E6 | I miei numeri, dove ho pescato | `StatsView.vue`, `GlobeCard.vue` |
| E3, E4, E8, E9 | Pesci del mare, scheda, mese, protetto | `SpeciesSearchView.vue`, `SpeciesView.vue` |
| E5 | Classifica | `LeaderboardView.vue` |
| F1, F13, F14 | Amici, cerca, altro | `FeedView.vue`, `MyBoardView.vue`, `post/PostCard.vue` |
| F2–F4 | Racconto e risposte | `CreateSheet.vue`, `PostComposeView.vue`, `PostDetailView.vue`, `post/CommentItem.vue` |
| F5, F6, F16 | Storie | `StoryViewerView.vue`, `StoryComposerView.vue` |
| F7, F8, F17 | Messaggi | `ChatView.vue`, `chat/ChatThread.vue`, `chat/AudioMessage.vue` |
| F20, F21 | Chat di gruppo | `NewGroupView.vue`, `GroupChatView.vue` |
| F9, F12 | Amici, profilo di un altro | `FriendsView.vue`, `UserProfileView.vue` |
| F10, F18, F19 | Gruppi di pesca | `GroupsView.vue` |
| F11, F15 | Uscita insieme, chi viene | evento in `PostComposeView.vue`, `post/PostCard.vue` |
| G1, G10, G12, G13, G17 | Mercatino, filtri, negozi, eBay, gusti | `MarketView.vue`, `market/ListingFilters.vue`, `ExternalListingCard.vue`, `MarketSurveyModal.vue` |
| G2, G4 | Annuncio, vetrina | `ListingView.vue`, `ShopView.vue` |
| G3 | Negozi vicini | `market/NearbyShops.vue` |
| G5–G7, G8, G11 | Vendi, quello che vendo | `NewListingView.vue`, `EditListingView.vue`, `market/ListingForm.vue`, `MyListingsView.vue` |
| G9, G14–G16 | Vendere come negozio | `SellerView.vue` |
| H1–H14 | Gare | `fipsas/FipsasListView.vue`, `FipsasProvaView.vue`, `components/fipsas/` |
| H15 | Pagina pubblica della gara | `fipsas/FipsasPublicView.vue` |
| I1, I8, I16 | Io, il mio profilo, vedi tutto | `ProfileView.vue`, `profile/ProfileMenu.vue`, menu in `App.vue` |
| I2, I4, I5, I9–I12 | Impostazioni | `ProfileSettingsView.vue`, `views/legal/` |
| I3 | Avvisi | `NotificationsView.vue` |
| I6, I7, I13, I14 | Entra, crea, recupera | `LoginView.vue`, `RegisterView.vue`, `ForgotPasswordView.vue`, `ResetPasswordView.vue`, `ConfirmEmailView.vue` |
| I15 | Sul telefono | «Installa app» nel menu |
| M1–M7 | Imprevisti | `weather/LocationHelp.vue`, `LocalStorageNotice.vue`, stati di errore e vuoti di ogni pagina |
| N1–N7 | Per chi gestisce | `AdminView.vue` |
| P1–P4 | Sul computer | stesse pagine da 1024 px in su, menu laterale |
| L1–L13 | Sera e scritte grandi | verifica dei temi |

'''
s=s[:a]+tab+s[e:]
import re
def sub(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b)
i=s.index('- `B9` chiede 4 risposte'); j=s.index('\n',i)
s=s[:i]+'- `B9` usa le 5 stelle e le parole di oggi, con «giornata» al posto di «uscita» (Da dimenticare, Così così, Buona, Bella giornata, Indimenticabile). Toccare di nuovo la stessa stella toglie il voto.'+s[j:]
i=s.index('- Le schermate per il computer, l\'amministrazione'); j=s.index('\n',i)
s=s[:i]+'''- Le schermate mostrano uno stato alla volta. Gli altri stati di oggi (caricamento, errore, vuoto, senza rete, invio in corso) restano tutti: seguire `M1`–`M6`.
- Le scorciatoie di oggi restano come aggiunta, mai come unico modo: tenere premuto o scorrere per annullare con Fishy, tirare giù per aggiornare, trascinare per ordinare i posti, scorrere le storie.
- Le spiegazioni dei campi (`FieldInfo.vue`) restano: in `B11` sono raccolte in «Che cosa vogliono dire?».
- Nei particolari del pesce restano anche «Quanto ha lottato?» (`fightMinutes`) e la direzione del lancio.
- Il testo legale, i nomi delle leggi e le regole FIPSAS non si riscrivono: si mostra il testo di oggi. Tra parentesi quadre nei disegni c'è solo il posto dove va.
- «Tenuti» sono i racconti salvati. Il «Mi piace» diventa un cuore, le reazioni alle risposte sono le 5 di oggi con la parola accanto.
- Il codice QR in `H14` è un disegno di esempio.'''+s[j:]
open(H+'LEGGIMI.md','w').write(s)
