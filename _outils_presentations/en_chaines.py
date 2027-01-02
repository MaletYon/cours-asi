"""Chaînes anglaises du moteur (slides.py), des métadonnées du cours et du travail à la maison."""
import sys, os, types
ICI = os.path.dirname(os.path.abspath(__file__))

MOTEUR = [
    ('f"jour {self.day}/{self.nj}" if self.day else "vue d\'ensemble"', 'f"day {self.day}/{self.nj}" if self.day else "overview"'),
    ('· Jour {self.day}/{self.nj}', '· Day {self.day}/{self.nj}'),
    ('== "Université de Yaoundé I"', '== "University of Yaounde I"'),
    ('haut, grand = "Université de Yaoundé I", "École Nationale Supérieure Polytechnique"', 'haut, grand = "University of Yaounde I", "National Advanced School of Engineering"'),
    ('"Enseignant-chercheur · LIMSI · ENSPY  ·  "', '"Lecturer and researcher · LIMSI · ENSPY  ·  "'),
    ('"Déroulé de la séance"', '"Plan of the session"'), ('"2 heures")', '"2 hours")'),
    ('"Objectifs de la séance"', '"Session objectives"'),
    ('"À l\'issue de la séance, vous saurez"', '"By the end of the session, you will be able to"'),
    ('"QUESTION DIRECTRICE"', '"GUIDING QUESTION"'),
    ('"Définition"', '"Definition"'), ('"Scénario"', '"Scenario"'), ('"Fil rouge"', '"Running case"'),
    ('"À vous de jouer"', '"Your turn"'), ('"Exercice en séance"', '"In-class exercise"'),
    ('("Exercice" +', '("Exercise" +'),
    ('"Ce qu\'il faut retenir"', '"Key points"'),
    ('"Travail à la maison"', '"Homework"'), ('"Hors présentiel · indicatif"', '"Outside class · indicative"'),
    ('"Ateliers questions-réponses"', '"Q&A workshops"'), ('"Labs de NDAP SUKULU"', '"NDAP SUKULU labs"'),
    ('"Pas de lab associé à cette séance"', '"No lab for this session"'),
    ('"Lecture préparatoire"', '"Preparatory reading"'), ('"LIRE"', '"READ"'), ('"Q/R"', '"Q&A"'),
    ('"Fiches et labs sur **NDAP SUKULU**, code "', '"Worksheets and labs on **NDAP SUKULU**, code "'),
    ('". Ce travail personnel ne fait pas partie des "', '". This personal work is not part of the "'),
    ('" heures de présentiel ; la répartition est indicative."', '" contact hours; the split is indicative."'),
    ('"PROCHAINE SÉANCE"', '"NEXT SESSION"'),
    ('"Merci de votre attention · questions ?"', '"Thank you for your attention · questions?"'),
    ('from notes import compose', 'from notes_en import compose'),
]
META = {
    "titre": "Information Systems Audit",
    "sous_titre": "Internal control, risks, security and compliance: from the profession to auditology",
    "master": "Computer Engineering Department · HN3",
    "bandeau": "University of Yaounde I",
}
LABS = ["Building the LiZbiZ risk map", "Analysing the LiZbiZ access rights matrix",
        "Rating requested documents, sizing samples", "Checking a decomposition of domain D",
        "Measuring, positioning and comparing LiZbiZ's domains", "Compliance audit of ANPP's payments",
        "Substantive tests on LiZbiZ data", "Infrastructure audit of LiZbiZ's four centres",
        "Auditing the continuity of BANQUE SANAGA's core system", "Synthesis of the three cases"]


def appliquer(sigle):
    src = open(os.path.join(ICI, 'slides.py'), encoding='utf-8').read()
    for a, b in MOTEUR:
        if a not in src:
            print('CHAINE MOTEUR ABSENTE :', a)
        src = src.replace(a, b)
    m = types.ModuleType('slides'); m.__file__ = os.path.join(ICI, 'slides.py')
    sys.modules['slides'] = m
    exec(compile(src, 'slides_en', 'exec'), m.__dict__)
    import run
    run.ALL[sigle].update(META)
    run.LABS[sigle] = {f'LAB-{i + 1:02d}': t for i, t in enumerate(LABS)}

    def complete(sg, day, spec):
        theme, contenu, ateliers, labs = run.ALL[sg]['jours'][day]
        for d in spec:
            if d['k'] == 'maison':
                d.setdefault('ateliers', [f"**Workshop {a}**: worksheet ASI-FICHE-J{day:02d}, part {'Prologue' if a == 'P00' else 'Chapter ' + str(int(a[1:]))}" for a in ateliers])
                d.setdefault('labs', [f"**{sg}-{l}**: {run.LABS[sg][l]}" for l in labs])
        return spec
    run.complete = complete
