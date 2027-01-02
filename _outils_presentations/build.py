"""python build.py CASI fr|en : écrit les présentations dans ../fr ou ../en (ou SORTIE)."""
import sys, os
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
sigle, lang = sys.argv[1], sys.argv[2]
if lang == 'en':
    import en_moteur; en_moteur.installer(sigle)
import run
c = run.ALL[sigle]
c['dossier'] = os.environ.get('SORTIE') or os.path.normpath(os.path.join(ICI, '..', lang, 'presentations'))
os.makedirs(c['dossier'], exist_ok=True)
for j in (sys.argv[3:] or [str(i) for i in range(0, c['n_jours'] + 1)]):
    run.build_global(sigle) if int(j) == 0 else run.build_day(sigle, int(j))
