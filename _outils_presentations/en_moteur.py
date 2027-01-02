"""Version anglaise des présentations : les textes des specs sont remplacés par ceux de en/<sigle>/*.txt
(« numéro|traduction », \\n pour un saut de ligne ; numéros donnés par i18n.py), le moteur et les notes
par les chaînes de en_chaines.py."""
import os, glob
ICI = os.path.dirname(os.path.abspath(__file__))
SAUTE = {'k', 'tone', 'fill', 'color', 'badge', 'size', 'cols', 'widths', 'bold_first'}
manques = set()

def chaines(o, f):
    if isinstance(o, str): return f(o)
    if isinstance(o, list): return [chaines(x, f) for x in o]
    if isinstance(o, tuple): return tuple(chaines(x, f) for x in o)
    if isinstance(o, dict): return {k: (v if k in SAUTE else chaines(v, f)) for k, v in o.items()}
    return o

def a_traduire(s):
    import re
    return bool(re.search(r'[a-zàâéèêëîïôûùç]{2}', s))

def dico(sigle):
    D = {}
    ref = os.path.join(ICI, 'en', sigle)
    for f in sorted(glob.glob(os.path.join(ref, '*.fr'))):
        F = dict(l.split('|', 1) for l in open(f, encoding='utf-8').read().split('\n') if l)
        E = f[:-3] + '.txt'
        if not os.path.exists(E): continue
        T = dict(l.split('|', 1) for l in open(E, encoding='utf-8').read().split('\n') if l)
        for n, t in T.items():
            D[F[n].replace('\\n', '\n')] = t.replace('\\n', '\n')
    return D

def installer(sigle):
    D = dict(COMMUNS, OUI='YES', NON='NO')
    D.update(dico(sigle))
    def tr(s):
        import re
        if s in D: t = D[s]
        else:
            if a_traduire(s): manques.add(s)
            t = re.sub(r'(?<=\d),(?=\d{1,2}(?!\d))', '.', s)
        t = re.sub(r'(?<=\d) ?à ?(?=\d)|(?<=\d) à (?=[CJ]\d)', ' to ', t)
        return re.sub(r'\bNON\b', 'NO', re.sub(r'\bOUI\b', 'YES', t))
    import en_chaines
    en_chaines.appliquer(sigle)
    import run
    brut = run.load
    run.load = lambda sg, name: chaines(brut(sg, name), tr)
    import atexit
    def bilan():
        if manques:
            print('NON TRADUIT (%d) :' % len(manques)); [print('  ', repr(x)[:150]) for x in sorted(manques)[:40]]
    atexit.register(bilan)

# chaînes sans minuscules ou courtes, que la liste numérotée ne recueille pas
COMMUNS = {
    'PARTIE I · FONDEMENTS': 'PART I · FOUNDATIONS',
    'PARTIE II · MÉTHODE DE LA MISSION': 'PART II · ENGAGEMENT METHOD',
    'PARTIE III · CADRE NORMATIF, JURIDIQUE ET DÉONTOLOGIQUE': 'PART III · STANDARDS, LEGAL AND ETHICAL FRAMEWORK',
    "PARTIE IV · PRATIQUE DE L'AUDIT DES SI": 'PART IV · IS AUDIT PRACTICE',
    'PARTIE V · DÉFIS AVANCÉS': 'PART V · ADVANCED CHALLENGES',
    "PARTIE VI · RECHERCHE : L'AUDITOLOGIE": 'PART VI · RESEARCH: AUDITOLOGY',
    'DOMAINES': 'DOMAINS', 'PARAMÈTRES': 'SETTINGS', 'PREMIÈRE SÉANCE': 'FIRST SESSION',
    'RÉPONDANTS': 'RESPONDENTS', 'OUI / NON / NEK': 'YES / NO / NEK', 'µ = p(OUI).': 'µ = p(YES).',
    'PARTIE I · FONDEMENTS ET CONTRÔLE INTERNE': 'PART I · FOUNDATIONS AND INTERNAL CONTROL',
    'PARTIE II · CADRE INSTITUTIONNEL ET NORMATIF': 'PART II · INSTITUTIONAL AND NORMATIVE FRAMEWORK',
    'PARTIE III · DÉMARCHE DE MISSION': 'PART III · ENGAGEMENT APPROACH',
    "PARTIE IV · DOMAINES D'AUDIT": 'PART IV · AUDIT DOMAINS',
    'PARTIE V · SYNTHÈSE': 'PART V · SYNTHESIS',
    'PARTIE VI · OUVERTURE SUR LA RECHERCHE': 'PART VI · OPENING ON RESEARCH',
    'PROLOGUE OPÉRATIONNEL': 'OPERATIONAL PROLOGUE', 'PREMIÈRE JOURNÉE': 'FIRST DAY',
    'CLÔTURE DU COURS': 'END OF THE COURSE', 'Le QCI': 'The questionnaire', 'Au MINÉQUIR': 'At MINÉQUIR',
    'C01 à C03': 'C01 to C03', 'C06 à C08': 'C06 to C08', 'C09 à C13': 'C09 to C13',
    'J05 à J07': 'J05 to J07', 'P00 à C11': 'P00 to C11',
}
