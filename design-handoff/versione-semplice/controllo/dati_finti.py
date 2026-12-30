import datetime as D, json, math
T='2026-12-29'; me={'_id':'u1','displayName':'Mauro','username':'mauro','email':'nome@esempio.it','role':'admin','bio':"Pesco dalla spiaggia.",'location':{'name':'Senigallia'},'marketMessages':True,'defaultVisibility':'private','notificationPrefs':{},'sellerStatus':'none','shop':{'canPublish':True},'providers':[],'hasPassword':True,'marketPreferences':{'surveyCompleted':True,'technique':'spinning','categories':[]}}
def me_for(sc):
    m=dict(me)
    sh={2:{'enabled':True,'sellerType':'negozio','verificationStatus':'none','canPublish':False},
        3:{'enabled':True,'sellerType':'negozio','verificationStatus':'pending','canPublish':False,'legalName':'Pesca Rossi Srl','documentUploaded':True},
        4:{'enabled':True,'sellerType':'negozio','verificationStatus':'rejected','canPublish':False,'legalName':'Pesca Rossi Srl','vatNumber':'01234567890','city':'Senigallia','phone':'+39 333 1234567','documentUploaded':True,'rejectionReason':'il documento non si legge bene'},
        5:{'enabled':True,'sellerType':'negozio','verificationStatus':'verified','canPublish':True,'name':'Pesca Rossi','legalName':'Pesca Rossi Srl','vatNumber':'01234567890','city':'Senigallia','address':'','delivery':['ritiro'],'showPhone':False,'description':''}}.get(sc)
    if sh is not None: m['shop']=sh
    if sc==6: m['role']='user'
    return m
def u(i,n): return {'_id':i,'displayName':n,'username':n.lower(),'location':{'name':'Senigallia'}}
G,L,S=u('u2','Giulia'),u('u3','Luca'),u('u4','Sergio')
SVG='data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="%2389c7cf"/><rect y="170" width="400" height="130" fill="%23efd3a2"/><ellipse cx="200" cy="190" rx="110" ry="40" fill="%23627b8f"/></svg>'
def c(i,sp,l,w,h): return {'_id':i,'species':sp,'lengthCm':l,'weightKg':w,'time':h,'released':False,'media':[],'bait':'gambero','baitType':'naturale'}
C=[c('c1','Spigola',58,2.1,'10:42'),c('c2','Orata',36,.9,'09:15'),c('c3','Sarago',28,.4,'08:20')]
C[0]['media']=[{'_id':'m1','url':SVG,'thumbUrl':SVG,'type':'image'}]
def s(i,name,date,cs,status='closed',r=4): return {'_id':i,'title':'','date':date+'T07:30:00.000Z','startTime':'07:30','endTime':None if status=='ongoing' else '12:30','location':{'name':name,'region':'Marche','coords':{'lat':43.7196,'lng':13.2189}},'technique':'spinning','waterType':'mare','catches':cs,'totalCatches':len(cs),'bestCatch':f"{cs[0]['species']} ({cs[0]['weightKg']}kg)" if cs else None,'rating':r,'status':status,'visibility':'private','author':me,'user':'u1','media':[],'sea':{'state':'poco mosso','waveHeight':'0.3 m','waterTemp':12,'tide':'crescente'},'weather':{'condition':'sole','windSpeed':8,'windDirection':'NO','tempAir':9,'pressure':1018},'notes':'Il gambero funzionava, mare calmo.','createdAt':date+'T07:30:00.000Z','allowedGroups':[]}
SS=[s('s1','Bagno Corallo',T,C),s('s2','Porto di Fano','2026-11-22',C[1:]),s('s3','Foce del Metauro','2026-10-31',C[2:],r=3)]
ONG=s('s9','Bagno Corallo',T,C,'ongoing',None)
ONG0=s('s9','Bagno Corallo',T,[],'ongoing',None)   # giornata appena iniziata (corso=2)
def hh(k): return (D.datetime(2026,12,29,0)+D.timedelta(hours=k))
hourly=[{'time':hh(k).strftime('%Y-%m-%dT%H:00'),'date':hh(k).strftime('%Y-%m-%d'),'hour':hh(k).hour,'source':'google' if k<48 else 'open-meteo','condition':'sole','wmo':0,'temp':8+3*math.sin((k-8)/24*6.28),'precipProbability':5,'precipMm':0,'windSpeed':8+k%9,'windGust':14+k%9,'windDeg':315,'pressure':1018-k*.05} for k in range(12,180)]
W={'location':{'name':'Senigallia'},'updatedAt':T+'T12:20:00.000Z','current':{'condition':'sole','wmo':0,'description':'Soleggiato','isDay':True,'temp':9,'feelsLike':7,'humidity':64,'pressure':1018,'windSpeed':8,'windGust':14,'windDeg':315,'cloudCover':12,'uvIndex':1,'precipProbability':5,'precipMm':0},'hourly':hourly,
 'daily':[{'date':(D.date(2026,12,29)+D.timedelta(days=k)).isoformat(),'source':'google' if k<7 else 'open-meteo','condition':'sole','wmo':[0,63,2][k%3],'tempMax':9+k%3,'tempMin':4,'precipProbability':[5,60,10][k%3],'precipSum':[0,4,0][k%3],'windSpeed':12+k,'windGust':20+k,'sunrise':T+'T07:40','sunset':T+'T16:37','moonPhase':'gibbosa_calante','activity':{'level':3,'label':'media','score':55}} for k in range(15)],
 'marine':{'available':True,'waveHeight':.3,'wavePeriod':4,'waveDeg':315,'swellHeight':.2,'swellPeriod':6,'swellDeg':320,'seaTemp':12,'currentSpeed':.4,'currentDeg':135,'tides':{'series':[{'time':hh(k).strftime('%Y-%m-%dT%H:00'),'height':.2*math.sin((k-12)/12.4*6.28)} for k in range(48)],'extremes':[{'time':T+'T15:20','type':'alta','height':.2},{'time':T+'T21:40','type':'bassa','height':-.18}]},'dailyWaveMax':[{'date':(D.date(2026,12,29)+D.timedelta(days=k)).isoformat(),'waveHeightMax':.5+k*.1} for k in range(7)],'waves':[{'time':hh(k).strftime('%Y-%m-%dT%H:00'),'height':.3+k*.01,'period':4,'seaTemp':12} for k in range(12,132)]},
 'fishing':{'moon':{'phase':'gibbosa_calante','illumination':.7,'age':20},'sunrise':T+'T07:40','sunset':T+'T16:37','pressure':{'value':1018,'trend':'stabile','delta3h':.3,'history6h':[1017,1017.5,1018,1018,1018,1018]}},'sources':{'weather':'google'}}
P=[{'_id':'p1','type':'post','author':L,'title':'','body':"Prima orata dell'inverno! Il gambero non sbaglia mai.",'media':[{'_id':'m','url':SVG,'type':'image'}],'likes':['u1','u2'],'comments':[{'_id':'k1','author':G,'body':'Bellissima!','likes':[],'reactions':[],'createdAt':T+'T11:00:00.000Z'}],'visibility':'public','allowedGroups':[],'createdAt':T+'T10:20:00.000Z'},
 {'_id':'p2','type':'event','author':G,'title':'Alba al molo','body':'Chi viene?','media':[],'likes':[],'comments':[],'event':{'date':'2027-01-03T05:30:00.000Z','location':{'name':'Molo di Senigallia'},'attendees':[],'responses':[],'status':'open'},'status':'open','visibility':'public','allowedGroups':[],'createdAt':'2026-12-28T10:20:00.000Z'}]
def li(i,t,p,co,loc,cat): return {'_id':i,'title':t,'price':p,'currency':'EUR','condition':co,'location':{'name':loc},'category':cat,'seller':S,'sellerType':'private','status':'active','views':14,'media':[],'description':'Tenuta bene.','visibility':'public','createdAt':T+'T08:00:00.000Z'}
S2=dict(S,shop={'enabled':True,'sellerType':'privato'})
def ph(c): return [{'_id':'m'+str(k),'url':SVG,'thumbUrl':SVG,'type':'image'} for k in range(c)]
LI=[li('l1','Canna da spiaggia',45,'usato','Senigallia','canne'),li('l2','Mulinello 4000',60,'usato','Fano','mulinelli'),li('l3','Finte da spigola',12,'nuovo','Ancona','esche'),li('l4','Stivali misura 43',20,'usato','Pesaro','abbigliamento')]
LI[0].update(seller=S2,description='Lunga 4 metri, in tre pezzi. Usata due estati, tenuta bene. Si ritira a Senigallia.',views=32)
L5=(dict(li('l5','Mulinello 4000',60,'usato','Senigallia','mulinelli'),seller={**me,'_id':'u1'},views=14))
MINE=[L5,dict(li('l6','Stivali misura 43',20,'usato','Pesaro','abbigliamento'),seller=me,status='reserved'),dict(li('l7','Finte da spigola',12,'nuovo','Ancona','esche'),seller=me,status='sold')]
SHOPS=[{'_id':'u%d'%(10+k),'displayName':n,'shop':{'name':n,'description':'','logo':None},'activeListings':c} for k,(n,c) in enumerate((('Pesca Rossi',12),('Esche del Porto',8),('Il Surfcaster',3)))]
EBAY=[{'title':t,'price':pr,'currency':'EUR','url':'https://www.ebay.it/itm/'+str(k),'source':'ebay','image':None,'category':cat} for k,(t,pr,cat) in enumerate((('Canna da spinning 2,70 m',52,'canne'),('Mulinello 4000 Shimano',70,'mulinelli'),('Set di 10 finte da spigola',9,'esche')))]
CV=[{'_id':'v1','type':'direct','user':L,'otherUser':L,'participants':[me,L],'lastMessage':{'body':'Domani alle 7 al porto?','createdAt':T+'T11:04:00.000Z','sender':L},'unreadCount':2,'updatedAt':T+'T11:04:00.000Z'},{'_id':'v2','type':'direct','user':G,'otherUser':G,'participants':[me,G],'lastMessage':{'body':'Ti ho mandato la foto','createdAt':T+'T10:20:00.000Z','sender':G},'unreadCount':0,'updatedAt':T+'T10:20:00.000Z'}]
NO=[{'_id':'n1','type':'friend_request','actor':u('u5','Nino'),'read':False,'createdAt':T+'T11:00:00.000Z','data':{'requestId':'r1'}},{'_id':'n2','type':'chat_message','actor':L,'read':False,'createdAt':T+'T09:00:00.000Z','data':{'conversationType':'direct'}},{'_id':'n3','type':'post_like','actor':G,'read':True,'createdAt':'2026-12-28T09:00:00.000Z','data':{'postId':'p1'}},{'_id':'n4','type':'post_comment','actor':S,'read':True,'createdAt':'2026-12-27T09:00:00.000Z','data':{'postId':'p1','preview':'Bella!'}}]
pg={'page':1,'limit':20,'total':3,'pages':1}
FISH={'date':T,'level':3,'label':'media','score':55,'hours':[{'hour':h,'time':f'{T}T{h:02d}:00','level':4 if h in(16,17) else 2,'score':70 if h in(16,17) else 40} for h in range(24)],'windows':[{'from':'16:00','to':'18:00','level':4}],'factors':[],'species':[]}
FAV=[{'id':f'f{k+1}','name':n,'lat':a,'lon':o,'order':k} for k,(n,a,o) in enumerate((('Bagno Corallo',43.7196,13.2189),('Porto di Fano',43.85,13.02),('Foce Metauro',43.83,13.05)))]
FAT=[{'key':'light','effect':'up','verdict':'favorevole','text':'Verso il tramonto i pesci si muovono di più.'},{'key':'tide','effect':'up','verdict':'favorevole','text':'La marea sale.'},{'key':'pressure','effect':'flat','verdict':'neutro','text':'Pressione stabile.'},{'key':'wind','effect':'flat','verdict':'neutro','text':'Vento leggero.'},{'key':'waterTemp','effect':'down','verdict':'sfavorevole','text':'Acqua fredda.'}]
ACT={'results':[{'id':k,'ok':True,'level':3,'factors':FAT,'nextWindow':{'from':'16:00','to':'18:00','now':False},'date':T,'hour':12} for k in ('sel','here','home','f1','f2','f3')]}
FISH={'date':T,'activity':{'level':3,'label':'Media','score':55,'hours':FISH['hours'],'windows':FISH['windows'],'factors':FAT},'species':{'basis':'stagione','items':[{'name':n,'dots':d,'label':l,'reason':r,'userCatches':u} for n,d,l,r,u in (('Spigola',3,'Alta','In piena stagione.',6),('Cefalo',2,'Media','Stagione discreta.',0),('Mormora',1,'Bassa','Fuori stagione.',0))]}}
def carta(k,wv,wd): return {'id':k,'ok':True,'temp':9,'wmo':0,'isDay':True,'condition':'sole','windSpeed':wd,'windDeg':315,'hasSea':True,'waveHeight':wv}
BATCH={'results':[carta('here',.3,8),carta('f1',.3,9),carta('f2',.5,14),carta('f3',.6,15)]}
ADESSO=T+'T12:20:00+01:00'  # l'ora dei disegni: controllo.py ferma qui l'orologio
def burrasca():  # scena di mare agitato: vento 55, raffiche 75, onde 3 metri
    W['current'].update(windSpeed=55,windGust=75,condition='vento forte',description='Vento forte'); W['marine']['waveHeight']=3
    for x in W['hourly']: x.update(windSpeed=55,windGust=75)
    for x in W['daily']: x.update(windSpeed=55,windGust=75)
    for x in W['marine']['dailyWaveMax']: x['waveHeightMax']=3
    for x in W['marine']['waves']: x['height']=3
    BATCH['results'][:]=[carta(k,3,55) for k in ('here','f1','f2','f3')]

# ── Gare (H1–H15): Trofeo d'Inverno, prova 2, 24 persone, 8 squadre, 3 settori da 8, 11 pesati (8 in A, 3 in B) ──
_NOMI=['Giulia','Paola','Anna','Marco','Elena','Piero','Sara','Dino','Luca','Rita','Tino','Sergio','Gina','Omar','Nino','Vera','Ugo','Lia','Carlo','Mara','Teo','Ada','Beppe','Cinzia']
_SOC=['Pescatori del Molo','Lenza d\'Oro','Amici del Mare','Surf Senigallia']
_COG=['Rossi','Bianchi','Verdi','Neri','Gallo','Conti','Greco','Fabbri']
def _fipsas():
    conc=[]
    for k in range(24):
        sq=k//3; soc=_SOC[sq%4]
        conc.append({'_id':f'c{k+1}','cognome':_COG[(k*3)%8],'nome':_NOMI[k],'societa':soc,'squadra':'ABC'[sq%3] if k<23 else '*','stato':'assente' if k==1 else 'presente','numeroGara':k+1,'settore':'ABC'[k//8],'chiave':f'k{k}'})
    righe={}
    gr=[1120,980,760,610,540,210,430,350, 410,0,180]
    ca=[4,3,3,3,2,1,2,2, 2,0,1]
    for k,c in enumerate(conc[:11]):
        g=gr[k]; n=ca[k]
        righe[c['_id']]=dict(pesato=True,catture=n,catturaValide=n,grammi=g,conversione=g,bonus=50*n,punteggio=g+50*n)
    sett=[]
    for L in 'ABC':
        mem=[c for c in conc if c['settore']==L]
        rr=[]
        for c in mem:
            x=righe.get(c['_id'],dict(pesato=False,catture=0,catturaValide=0,grammi=0,conversione=0,bonus=0,punteggio=0))
            rr.append({'id':c['_id'],'gara':c['numeroGara'],'cognome':c['cognome'],'nome':c['nome'],'societa':c['societa'],'squadra':c['squadra'],'stato':c['stato'],**x,'penalita':None,'cappotto':x['pesato'] and x['catture']==0})
        pes=sorted([r for r in rr if r['pesato'] or r['stato']!='presente'],key=lambda r:-r['punteggio'])
        for i,r in enumerate(pes): r['penalita']=9 if r['stato']=='assente' else i+1
        rr.sort(key=lambda r:(r['penalita'] if r['penalita'] is not None else 1e9, r['gara']))
        sett.append({'lettera':L,'capacita':8,'chiuso':False,'pesati':sum(1 for r in rr if r['pesato']),'totale':8,'righe':rr})
    giornata=[]
    for st in sett:
        for r in st['righe']:
            if r['penalita'] is not None and r['stato']=='presente' and r['pesato']: giornata.append({**r,'settore':st['lettera']})
    giornata.sort(key=lambda r:(r['penalita'],-r['punteggio']))
    giornata=[{'classe':i+1,**r} for i,r in enumerate(giornata)]
    prog=[{'classe':i+1,'cognome':r['cognome'],'nome':r['nome'],'societa':r['societa'],'piazzTot':r['penalita'],'piazzProve':[r['penalita']],'punteggioTot':r['punteggio'],'catture':r['catture']} for i,r in enumerate(giornata[:8])]
    squadre=[{'classe':i+1,'societa':_SOC[i%4],'squadra':'ABC'[i%3],'penalita':3*(i+1),'penaliteProve':[3*(i+1)],'peso':3000-300*i,'componenti':3,'incompleta':i==7} for i in range(8)]
    cl={'settori':sett,'giornata':giornata,'progressiva':prog,'squadre':squadre,'settoriPieni':[{'lettera':L,'capacita':8,'totale':8,'pieno':True} for L in 'ABC'],'avvisi':[],'regoleDaConfermare':[]}
    return conc,cl
FCONC,FCL=_fipsas()
FPROVA={'_id':'f1','manifestazione':"Trofeo d'Inverno",'provaNumero':2,'data':T+'T00:00:00.000Z','campoDiGara':'Senigallia, lungomare','organizzazione':'','societaOrganizzatrice':'','direttoreDiGara':'','giudiceDiGara':'','ruolo':'organizer','isJudge':True,'isPublic':True,'slug':'trofeo-inverno','serie':'s','titoli':{},
 'regole':{'concorrentiPerSettore':8,'componentiPerSquadra':3,'grammiPerPunto':1,'bonusPerCattura':50},'sorteggio':{'confirmedAt':T+'T08:10:00.000Z'},'giudici':1,'giudiciElenco':[{'_id':'u3','displayName':'Paola'}]}
FPROVA2={**FPROVA,'_id':'f2','sorteggio':{}}
FLISTA=[{**FPROVA,'giudiciElenco':None},{**FPROVA,'_id':'f0','provaNumero':1,'data':'2026-12-15T00:00:00.000Z','ruolo':'judge','slug':None},{**FPROVA,'_id':'f3','provaNumero':3,'data':'2027-01-17T00:00:00.000Z','ruolo':'organizer'}]
def fipsas(m,p):
    import re
    if p=='/fipsas': return FLISTA
    if p=='/public/fipsas/trofeo-inverno': return {**FCL,'prova':{**FPROVA,'organizzazione':'FIPSAS Marche','societaOrganizzatrice':'Surf Senigallia','direttoreDiGara':'Mario Rossi','giudiceDiGara':'Paola Bianchi'}}
    if p=='/fipsas/f2': return FPROVA2
    if re.match(r'^/fipsas/f\d$',p): return FPROVA
    if re.match(r'^/fipsas/f\d/concorrenti$',p):
        sq={}
        for c in FCONC:
            if c['squadra']!='*': sq[(c['societa'],c['squadra'])]=sq.get((c['societa'],c['squadra']),0)+1
        return {'concorrenti':FCONC,'squadreCompleteN':sum(1 for v in sq.values() if v>=3),'societa':4,'senzaSquadra':1,'squadreIncomplete':[{'societa':a,'squadra':b,'componenti':v,'richiesti':3} for (a,b),v in sq.items() if v<3]}
    if re.match(r'^/fipsas/f\d/classifiche$',p): return FCL
    if re.match(r'^/fipsas/f\d',p): return {}
    return None
SCENA_API = ''
SCENA_FISHY=''   # cosa risponde Fishy: fatto, quale, dove, non_capito, annuncio (vedi controllo.py)
def assistente():
    S='s9'
    ris={
     'fatto':[{'status':'saved','action':'catch','sessionId':S,'catch':{'_id':'c9','species':'Spigola','weightKg':2,'toComplete':True}},{'status':'saved','action':'change_bait','sessionId':S,'bait':'gambero','previous':''}],
     'annullato':[{'status':'saved','action':'catch','sessionId':S,'catch':{'_id':'c9','species':'Spigola','weightKg':2,'lengthCm':55}}],
     'quale':[{'status':'needs_info','reason':'species_unknown','asked':'Branza','candidates':['Spigola','Orata','Occhiata'],'question':'Quale pesce?'}],
     'dove':[{'status':'needs_info','reason':'place_missing','question':'Dove peschi?'}],
     'non_capito':[{'status':'needs_info','reason':'not_understood','question':''}],
     'annuncio':[{'status':'needs_confirmation','action':'create_listing','draft':{'title':'Mulinello 4000','price':60,'currency':'EUR','category':'mulinelli','condition':'usato','description':''}}],
    }
    return {'results':ris.get(SCENA_FISHY,[])}
def reply(m,p,ong):
    import re
    import dati_amici
    _a = dati_amici.reply_amici(m,p)
    if _a is not None: return _a
    if p=='/assistant': return assistente()
    fx=fipsas(m,p)
    if fx is not None: return fx
    if p=='/sessions/ongoing': return {'data':(ONG0 if ong==2 else ONG) if ong else None}
    R={'/auth/me':me_for(ong),'/auth/features':{'passwordAuthEnabled':True},'/users/me/stats':{'sessionsCount':12,'catchesCount':48,'friendsCount':4},'/legal':{},'/sessions':{'data':SS,'pagination':pg},'/sessions/stats':{'totalSessions':12,'totalCatches':48,'avgRating':4.1,'catchesByMonth':[{'month':f'2026-{k+1:02d}','catches':n} for k,n in enumerate([2,1,3,4,6,5,3,2,7,8,4,3])],'topSpecies':[{'species':'Spigola','count':14},{'species':'Orata','count':11}]},'/sessions/leaderboard':{'data':[{'userId':x['_id'],'displayName':x['displayName'],'username':x['username'],'score':a,'sessions':b,'catches':c} for x,a,b,c in ((G,96,4,18),(L,74,4,9),(me,24,1,3))]},
     '/posts':{'data':P,'pagination':pg},'/posts/unread-count':{'feed':1,'board':0},'/stories':{'data':[{'user':L,'stories':[{'_id':'st1'}],'hasUnseen':True},{'user':G,'stories':[{'_id':'st2'}],'hasUnseen':True}]},'/listings':{'data':LI,'pagination':pg},'/listings/categories':{'data':['canne','mulinelli','esche','ami_terminali','abbigliamento','accessori','imbarcazioni','altro']},'/listings/mine':{'data':MINE,'pagination':pg},'/listings/shops':{'data':SHOPS,'pagination':pg},'/chat/conversations':{'data':CV},'/chat/unread-count':{'count':2},'/notifications':{'data':NO,'pagination':pg},'/notifications/unread-count':{'count':2},'/friends':{'data':[G,L,S]},'/friends/requests':{'received':[{'_id':'r1','from':u('u5','Nino'),'requester':u('u5','Nino'),'user':u('u5','Nino')}],'sent':[]},'/groups':[{'_id':'g1','name':'Pescatori del molo','description':'Mattine presto','members':[me,G,L],'owner':me}],'/me/favorite-places':{'places':FAV},
     '/weather':W,'/weather/fishing':FISH,'/species/all':[{'name':n} for n in('Spigola','Orata','Sarago')],'/species/seasonal':{'month':12,'species':[{'name':n,'minSizeCm':k} for n,k in(('Spigola',25),('Orata',20),('Sarago',23))]},'/species/suggestions':[{'name':n,'count':k} for n,k in(('Spigola',14),('Orata',11))],'/regulations':[],'/users':{'data':[],'pagination':pg},'/admin/users':{'data':[{**G,'email':'giulia@esempio.it','role':'user','createdAt':'2025-03-10T00:00:00.000Z'},{**L,'email':'luca@esempio.it','role':'user','createdAt':'2025-03-11T00:00:00.000Z'},{**S,'email':'sergio@esempio.it','role':'moderator','createdAt':'2025-04-11T00:00:00.000Z'}],'pagination':{'page':1,'pages':4,'total':12}},'/admin/sessions':{'data':SS},'/admin/shops/pending':{'data':[{'_id':'u7','displayName':'Franco Rossi','email':'f@esempio.it','shop':{'name':'Pesca Rossi','description':'Canne e mulinelli a Senigallia.','verificationRequestedAt':'2026-12-27T10:00:00.000Z','sellerType':'ditta','legalName':'Rossi snc','vatNumber':'01234567890','city':'Senigallia','phone':'071 123456','document':{'filename':'doc.pdf'}}},{'_id':'u8','displayName':'Anna Verdi','email':'a@esempio.it','shop':{'name':'Esche Verdi','description':'Esche vive.','verificationRequestedAt':'2026-12-28T10:00:00.000Z'}}]},'/admin/config':[{'key':'GOOGLE_API_KEY','group':'Servizi Google','label':'Chiave Google','type':'string','secret':True,'hasValue':True,'value':''},{'key':'EBAY_APP_ID','group':'Servizi Google','label':'Chiave eBay','type':'string','secret':True,'hasValue':False,'value':''},{'key':'SMTP_HOST','group':'Email','label':'Server email','type':'string','secret':False,'value':'smtp.esempio.it'},{'key':'PWD_AUTH','group':'Email','label':'Accesso con password','type':'boolean','secret':False,'value':True}],'/regulations/admin':{'data':[{'_id':'g1','scope':'species','speciesName':'Spigola','region':'Italia','title':'Misura minima','minSizeCm':25,'protected':False,'sourceTitle':'Reg. CE 1967/2006','sourceUrl':'https://eur-lex.europa.eu'},{'_id':'g2','scope':'general','region':'AMP Portofino','title':'Regola generale','protected':False,'sourceTitle':'D.M. 2001'}]},'/admin/weather-usage':{'count':1200,'quota':10000,'percent':12,'warnAt':[70,90],'stopPct':95,'remaining':8800,'blocked':False}}
    if p=='/weather/batch': return BATCH
    if p=='/weather/activity': return ACT
    if p in R: return R[p]
    if p=='/listings/external': return {'data':EBAY,'pagination':pg,'configured':True,'total':3}
    if p.startswith('/listings/shop/'): return {'shop':{'_id':'u10','displayName':'Marco Rossi','name':'Pesca Rossi','description':'Canne, mulinelli ed esche dal 1985.','logo':None,'city':'Senigallia','address':'Via del Porto 12','website':'www.pescarossi.it','delivery':['ritiro','spedizione'],'showPhone':True,'phone':'071 123456'},'listings':LI[:4]+LI[:1]*2}
    if p=='/listings/l1': return {**LI[0],'media':ph(3)}
    if re.match(r'^/listings/l\d$',p): return next((x for x in LI+[L5] if x['_id']==p[-2:]),LI[0])
    if re.match(r'^/posts/p\d$',p): return next((x for x in P if x['_id']==p[-2:]),P[0])
    if re.match(r'^/sessions/s\d$',p): return next((x for x in SS+[ONG0 if ong==2 else ONG] if x['_id']==p[-2:]),SS[0])
    if re.match(r'^/users/(u\d|me)/catches',p):
        rec=[{'catchId':x['_id'],'sessionId':'s1','species':x['species'],'weightKg':x['weightKg'],'lengthCm':x['lengthCm'],'location':'Bagno Corallo','date':T+'T07:30:00.000Z','photo':None,'media':[]} for x in C]
        return {'user':G if '/u2/' in p else me,'data':rec,'record':rec[0],'totals':{'catches':3,'species':3,'maxWeightKg':2.1},'species':[{'species':x['species'],'count':1} for x in C],'total':3,'page':1,'hasMore':False}
    if p.startswith('/friends/') and 'status' in p: return {'status':'friends','requestId':None}
    if p.startswith('/friends/') and 'group' in p: return {'data':[{'_id':'g1','name':'Pescatori del molo'}]}
    if re.match(r'^/users/u\d$',p): return {**(me if p.endswith('u1') else next((x for x in (G,L,S) if x['_id']==p[-2:]),G)),'createdAt':'2025-03-10T00:00:00.000Z','isFriend':True,'friendship':{'status':'accepted'},'friendStatus':'friends','commonGroups':[{'_id':'g1','name':'Pescatori del molo'}],'stats':{'sessionsCount':12,'catchesCount':48,'friendsCount':3,'sessions':12,'catches':48,'friends':3,'topSpecies':[{'species':'Orata','count':6}]},'sessions':SS,'recentSessions':SS,'posts':[]}
    return {}
