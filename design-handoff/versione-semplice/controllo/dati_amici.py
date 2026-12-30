"""Dati finti per le pagine di Amici (F1-F21, profilo). Si usano da dati_finti.reply: risponde solo ai percorsi di Amici, per gli altri restituisce None."""
import re
T = '2026-12-29'
def U(i, n, loc='Senigallia'): return {'_id': i, 'displayName': n, 'username': n.lower(), 'location': {'name': loc}}
ME = {'_id': 'u1', 'displayName': 'Mauro', 'username': 'mauro', 'email': 'nome@esempio.it', 'role': 'admin', 'bio': 'Pesco dalla spiaggia, meglio se all\'alba.', 'location': {'name': 'Senigallia'}}
G, L, S, PA, NI, PL = U('u2', 'Giulia'), U('u3', 'Luca', 'Fano'), U('u4', 'Sergio'), U('u5', 'Paola', 'Ancona'), U('u6', 'Nino'), U('u7', 'Paolo')
SVG = 'data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="%2389c7cf"/><rect y="170" width="400" height="130" fill="%23efd3a2"/><ellipse cx="200" cy="190" rx="110" ry="40" fill="%23627b8f"/></svg>'
FRIENDS = [G, L, PA, S]
RICEVUTE = [{'_id': 'r1', 'requester': NI, 'from': NI, 'user': NI}]
INVIATE = [{'_id': 'r2', 'recipient': PL, 'to': PL}]
def cm(i, user, msg, parent=None, ago='11:00', likes=(), reactions=()):
    return {'_id': i, 'user': user, 'message': msg, 'parent': parent, 'replyTo': None, 'likes': list(likes), 'reactions': list(reactions), 'createdAt': T + f'T{ago}:00.000Z'}
COMM = [cm('k1', G, 'Bellissima! Quanto pesava?', None, '10:20'), cm('k2', L, 'Un chilo e due, e che forza!', 'k1', '10:25'), cm('k3', S, 'Complimenti Luca. Domani provo anch\'io.', None, '10:40', reactions=[{'emoji': '👍', 'users': ['u2']}])]
P1 = {'_id': 'p1', 'type': 'post', 'author': L, 'title': '', 'body': "Prima orata dell'inverno! Il gambero non sbaglia mai.", 'media': [{'_id': 'm', 'url': SVG, 'type': 'image', 'mimetype': 'image/svg+xml'}], 'likes': ['u1', 'u2', 'u3'] + [f'x{k}' for k in range(9)], 'comments': COMM, 'saved': False, 'visibility': 'public', 'allowedGroups': [], 'createdAt': T + 'T10:20:00.000Z', 'session': {'_id': 's1', 'title': '', 'date': T + 'T07:30:00.000Z', 'location': {'name': 'Porto di Fano'}, 'totalCatches': 3}}
P2 = {'_id': 'p2', 'type': 'event', 'author': G, 'title': 'Alba al molo', 'body': 'Portate una torcia. Caffè offerto!', 'media': [], 'likes': ['u3'], 'comments': [], 'saved': False,
      'event': {'date': '2027-01-03T05:30:00.000Z', 'location': {'name': 'Molo di Senigallia', 'lat': 43.72, 'lng': 13.22}, 'status': 'open',
                'attendees': [{'_id': 'a1', 'user': L, 'status': 'going', 'guests': 0}, {'_id': 'a2', 'user': S, 'status': 'going', 'guests': 1}, {'_id': 'a3', 'user': PA, 'status': 'maybe', 'guests': 0}],
                'responses': [{'_id': 'e1', 'user': L, 'message': 'Porto io le esche.', 'createdAt': T + 'T12:00:00.000Z'}]},
      'responses': [{'_id': 'e1', 'user': L, 'message': 'Porto io le esche.', 'createdAt': T + 'T12:00:00.000Z'}], 'visibility': 'public', 'allowedGroups': [], 'createdAt': '2026-12-28T10:20:00.000Z'}
P3 = {'_id': 'p3', 'type': 'post', 'author': ME, 'title': '', 'body': 'Che mattina! Spigola di 58 cm al Bagno Corallo. #spigola', 'media': [], 'likes': ['u2', 'u3', 'u4', 'u5'], 'comments': COMM[:2], 'saved': True, 'visibility': 'public', 'allowedGroups': [], 'createdAt': T + 'T11:50:00.000Z'}
POSTS = [P1, P2, P3]
def msg(i, sender, body, hh, mm, typ='text', **kw):
    return {'_id': i, 'sender': sender, 'body': body, 'type': typ, 'createdAt': f'{T}T{hh:02d}:{mm:02d}:00', 'readBy': ['u3'] if sender['_id'] == 'u1' else [], 'deleted': False, **kw}
MSGS = [msg('m1', L, 'Ciao Mauro, hai preso qualcosa?', 11, 58), msg('m2', ME, 'Una spigola di 58 cm!', 12, 1), msg('m3', L, 'Grande! Domani alle 7 al porto?', 12, 4),
        msg('m4', L, '', 12, 5, 'location', location={'lat': 43.85, 'lng': 13.02, 'name': 'Porto di Fano'}), msg('m5', L, '', 12, 6, 'audio', media={'url': 'data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAESsAACJWAAACABAAZGF0YQAAAAA='})]
GM = [G, L, S, PA, ME, PL]
CONV = [
 {'_id': 'v1', 'type': 'direct', 'user': L, 'otherUser': L, 'participants': [ME, L], 'lastMessage': {'body': 'Domani alle 7 al porto?', 'type': 'text', 'createdAt': T + 'T12:04:00', 'sender': L, 'readBy': []}, 'lastMessageAt': T + 'T12:04:00', 'unreadCount': 2, 'favorite': False},
 {'_id': 'v2', 'type': 'direct', 'user': G, 'otherUser': G, 'participants': [ME, G], 'lastMessage': {'body': 'Ti ho mandato la foto', 'type': 'text', 'createdAt': T + 'T11:20:00', 'sender': G, 'readBy': []}, 'lastMessageAt': T + 'T11:20:00', 'unreadCount': 1, 'favorite': False},
 {'_id': 'v3', 'type': 'group', 'name': 'Pescatori del molo', 'members': GM, 'owner': 'u1', 'isOwner': True, 'lastMessage': {'body': 'Porto io le esche', 'type': 'text', 'createdAt': '2026-12-28T20:00:00', 'sender': S, 'readBy': []}, 'lastMessageAt': '2026-12-28T20:00:00', 'unreadCount': 0, 'favorite': False},
 {'_id': 'v4', 'type': 'direct', 'user': PA, 'otherUser': PA, 'participants': [ME, PA], 'lastMessage': {'body': 'Grazie mille!', 'type': 'text', 'createdAt': '2026-12-27T18:00:00', 'sender': PA, 'readBy': []}, 'lastMessageAt': '2026-12-27T18:00:00', 'unreadCount': 0, 'favorite': False},
 {'_id': 'v5', 'type': 'group', 'name': 'Uscite al porto', 'members': [ME, L, S], 'owner': 'u1', 'isOwner': True, 'lastMessage': {'body': 'Alle sette', 'type': 'text', 'createdAt': '2026-12-26T18:00:00', 'sender': L, 'readBy': []}, 'lastMessageAt': '2026-12-26T18:00:00', 'unreadCount': 0, 'favorite': False}]
GROUPS = [
 {'_id': 'g1', 'name': 'Pescatori del molo', 'description': 'Quelli delle mattine presto.', 'owner': ME, 'members': GM},
 {'_id': 'g2', 'name': 'Famiglia', 'description': '', 'owner': G, 'members': [ME, G, L, S]},
 {'_id': 'g3', 'name': 'Surf casting Marche', 'description': '', 'owner': L, 'members': [ME, L] + [U(f'z{k}', f'Amico {k}') for k in range(16)]}]
STORIE = [{'author': ME, 'own': True, 'seen': False, 'stories': [{'_id': 'st0'}]}, {'author': L, 'seen': False, 'stories': [{'_id': 'st1'}]}, {'author': G, 'seen': False, 'stories': [{'_id': 'st2'}]}, {'author': S, 'seen': True, 'stories': [{'_id': 'st3'}]}]
def storia(i, uid, caption, label, own=False):
    return {'_id': i, 'createdAt': T + 'T09:00:00.000Z', 'seen': False, 'liked': False, 'viewCount': 14, 'audience': 'friends', 'media': {'type': 'photo', 'url': SVG},
            'stickers': [{'_id': i + 's', 'kind': 'catch', 'label': label, 'subtitle': '', 'session': 's1'}, {'_id': i + 'p', 'kind': 'place', 'label': 'Bagno Corallo'}]}
def reply_amici(m, p):
    """Restituisce il corpo della risposta, o None se il percorso non è di Amici."""
    if p == '/users/me/stats': return {'sessionsCount': 12, 'catchesCount': 48, 'friendsCount': 4}
    if p == '/friends': return {'data': FRIENDS}
    if p == '/friends/requests': return {'received': RICEVUTE, 'sent': INVIATE}
    if p == '/groups': return GROUPS
    if p == '/stories': return {'data': STORIE}
    if p == '/posts': return {'data': POSTS, 'pagination': {'page': 1, 'limit': 20, 'total': 3, 'pages': 1}}
    if re.match(r'^/posts/p\d$', p): return next(x for x in POSTS if x['_id'] == p[-2:])
    if p == '/chat/conversations': return {'data': CONV}
    if p == '/chat/unread-count': return {'count': 3}
    m_ = re.match(r'^/chat/with/(u\d)$', p)
    if m_: return {'_id': {'u3': 'v1', 'u2': 'v2', 'u5': 'v4'}.get(m_.group(1), 'v1')}
    if p == '/chat/v1/messages' or p == '/chat/v2/messages' or p == '/chat/v4/messages': return {'data': MSGS}
    if p == '/chat/v3/messages' or p == '/chat/v5/messages': return {'data': [msg('g1', S, 'Porto io le esche', 20, 0), msg('g2', ME, 'Perfetto, grazie', 20, 3)]}
    m_ = re.match(r'^/chat/(v\d)$', p)
    if m_: return next(c for c in CONV if c['_id'] == m_.group(1))
    m_ = re.match(r'^/stories/user/(u\d)$', p)
    if m_:
        uid = m_.group(1); a = {'u1': ME, 'u2': G, 'u3': L, 'u4': S}.get(uid, G)
        return {'data': {'author': a, 'stories': [storia('s_' + uid, uid, '', 'Triglia di scoglio · 22 cm')]}}
    return None
