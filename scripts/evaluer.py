"""Validation du decodeur appris: on retire un build, on le relit avec les tables des autres builds de la meme arme."""
import json, sys, collections
sys.path.insert(0, 'scripts')
from b34 import champs
F = {'apex':(0,3),'canon':(3,7),'crosse':(7,11),'chargeur':(11,15),'garde':(15,17),'appui_joue':(17,21),'bouche':(21,27),'poignee':(27,31),'sous_canon':(31,37),'laser':(37,42),'optique':(42,49),'munitions':(55,61)}
from decoder import chemin_builds
d = json.load(open(chemin_builds()))
val = lambda b, s: (b >> F[s][0]) & ((1 << (F[s][1]-F[s][0])) - 1)
tot = collections.Counter()
for c, v in d.items():
    t = collections.defaultdict(dict)
    for c2, v2 in d.items():
        if c2 == c or v2['a'] != v['a']: continue
        b2 = champs(c2)[1]
        for s, n in v2['s'].items():
            if s in F and val(b2, s): t[s][val(b2, s)] = n
    b = champs(c)[1]
    for s, n in v['s'].items():
        if s not in F: continue
        x = val(b, s)
        if not x: tot['champ_vide'] += 1
        elif x not in t[s]: tot['inconnu'] += 1
        elif t[s][x] == n: tot['juste'] += 1
        else: tot['faux'] += 1
print(dict(tot), 'total', sum(tot.values()))
