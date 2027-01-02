"""python i18n.py CASI : écrit en/CASI/Jxx.fr, la liste numérotée des textes à traduire (sans doublons)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run, en_moteur
sigle = sys.argv[1]; vus = set(); d = os.path.join(en_moteur.ICI, 'en', sigle); os.makedirs(d, exist_ok=True)
for j in range(run.ALL[sigle]['n_jours'] + 1):
    L = []
    def note(s):
        if s not in vus and en_moteur.a_traduire(s):
            vus.add(s); L.append('%d|%s' % (len(L) + 1, s.replace('\n', '\\n')))
        return s
    en_moteur.chaines(run.load(sigle, 'J%02d' % j), note)
    open(os.path.join(d, 'J%02d.fr' % j), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(j, len(L), sum(map(len, L)))
