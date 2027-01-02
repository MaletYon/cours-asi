# Audit des Systèmes d'Information (ASI)

[← Tous les cours de MaletYon](https://github.com/maletyon) · [Livre (PDF)](fr/main_fr.pdf) · [Book in English](en/main_en.pdf) · [Présentations](fr/presentations/) · [Fiches par journée](fr/fiches/) · [Corrigés](correction/README.md)

**UE INF3226** · École Nationale Supérieure Polytechnique de l'Université de Yaoundé I · Département de Génie Informatique · 60 heures
Auteur : MINKA MI NGUIDJOÏ Thierry Emmanuel, enseignant-chercheur (LIMSI, ENSPY) · contact : maletyon@proton.me · année académique 2026-2027

> *Ce que l'organisation ignore de ses propres systèmes conditionne la qualité des décisions qu'elle peut prendre à leur sujet.*

Pour la plupart des élèves ingénieurs, ce cours est le seul consacré à l'audit, au contrôle interne, à la gestion des risques, à l'audit de sécurité et à l'audit de conformité. Il est autoportant. Il va du cas concret vers la méthode, de la méthode vers la pratique, et de la pratique vers la recherche. Il admet, à côté de OUI et de NON, une troisième réponse : NEK, « connaissance insuffisante », et lit chaque domaine avec trois mesures (conformité µ, incertitude U, entropie H). Trois missions fictives servent de fil rouge : LiZbiZ (logistique, cabinet AUDIX CONSEIL), la BANQUE SANAGA et l'ANPP (Chambre des comptes). Les noms et les montants sont fictifs ; les normes et les textes de loi sont cités d'après leur version officielle.

## Fiches d'évaluation journalières

Après chaque journée de cours, vous composez sur votre ordinateur puis vous remettez vos réponses à l'enseignant. Lisez le mode d'emploi, [en français](application/README.md) ou [in English](application/README_EN.md).

## Structure du dépôt

Le dépôt est rangé par langue. Chaque dossier de langue a son propre descriptif.

```
LISEZ-MOI (README.md)      cette page
fr/                        tout le cours en français (voir fr/README.md)
en/                        the whole course in English (see en/README.md)
ndap-sukulu/               plateforme compagnon NDAP SUKULU (bilingue)
correction/                réservé à l'enseignant, non publié (livrets dans correction/fr/)
verification/              page de vérification des attestations
_outils_presentations/     générateurs des présentations
LICENSE.md
```

Dans `fr/` et `en/`, les sous-dossiers portent les mêmes noms.

| Sous-dossier | Contenu |
|---|---|
| `main_fr.pdf` ou `main_en.pdf` | le livre et son fichier `.tex` |
| `front/`, `partie0/` à `partie6/`, `annexes/` | sources du livre |
| `bibliographie/`, `figures/`, fichier de style | éléments de compilation |
| `presentations/` | présentations PowerPoint, avec leurs PDF dans `pdf/` |
| `fiches/` | fiches d'exercices par journée |
| `cas_pratiques/` | cas pratiques guidés |
| `au_sujet_du_cours/` | CV de l'enseignant et syllabus, quand ils sont rédigés |

Les livres se compilent depuis leur dossier de langue. Le dossier `Logos`, placé à côté des cours sur le poste de l'enseignant, fournit la signature de l'avant-propos.

## Ce que contient ce dépôt

| Élément | Où | Description |
|---|---|---|
| Le livre du cours | [`fr/main_fr.pdf`](fr/main_fr.pdf), [`en/main_en.pdf`](en/main_en.pdf) | Traité complet (prologue, six parties, 31 chapitres, annexes), compilé depuis [`fr/main_fr.tex`](fr/main_fr.tex) |
| Les présentations | [`fr/presentations/`](fr/presentations/), [`en/presentations/`](en/presentations/) | 31 présentations PowerPoint : vision d'ensemble et 30 séances de 2 heures, avec notes du présentateur |
| Les fiches d'exercices | [`fr/fiches/`](fr/fiches/) | 30 fiches au format texte, une par journée de cours, avec 40 questions par chapitre (prologue compris) |
| Le livret de correction | [`correction/`](correction/) | Accès réservé : voir la page du dossier |
| Les sources LaTeX | dans [`fr/`](fr/README.md) et [`en/`](en/README.md) | Sources des deux livres |

## Organisation du cours (60 heures, 30 séances de 2 heures)

| Partie | Chapitres | Séances | Fichiers |
|---|---|---|---|
| **Prologue** | Quarante-cinq questions et aucune réponse fiable | J01 | [`fr/partie0/`](fr/partie0/) |
| **I. Fondements** | 1. Auditer, contrôler, donner une assurance · 2. Grandes défaillances · 3. Contrôle interne · 4. Le risque · 5. Gérer les risques · 6. La fraude | J02 – J07 | [`fr/partie1/`](fr/partie1/) |
| **II. Méthode de la mission** | 7. La mission · 8. Préparer et planifier · 9. Décomposer · 10. Collecter la preuve · 11. Conclure et rédiger · 12. Suivre | J08 – J13 | [`fr/partie2/`](fr/partie2/) |
| **III. Cadre normatif, juridique et déontologique** | 13. Normes professionnelles · 14. Référentiels · 15. Cadre juridique · 16. Déontologie | J14 – J17 | [`fr/partie3/`](fr/partie3/) |
| **IV. Pratique de l'audit des SI** | 17. Gouvernance · 18. Applications · 19. Projets · 20. SMSI · 21. Sécurité technique · 22. Tests d'intrusion et code · 23. Production et continuité · 24. Tiers et nuage · 25. Conformité · 26. Cas intégrateurs | J18 – J27 | [`fr/partie4/`](fr/partie4/) |
| **V. Défis avancés** | 27. Audit continu · 28. Intelligence artificielle · 29. De l'audit à la preuve judiciaire | J28 – J29 | [`fr/partie5/`](fr/partie5/) |
| **VI. Recherche : l'auditologie** | 30. Objet, axiomes et piliers · 31. Mesurer l'incertitude et la stratégie | J30 | [`fr/partie6/`](fr/partie6/) |
| **Annexes** | A. Glossaire · B. Outils · C. Modèles · D. Textes juridiques et normatifs · E. Bibliographie commentée · F. Contacts | | [`fr/annexes/`](fr/annexes/) |

Chaque chapitre compte dix exercices gradués. Le livret de correction couvre les fiches et les cas pratiques. Les fiches et les labs se font hors des 60 heures.

## NDAP SUKULU, la salle de classe compagnon

*Ndap sukulu* signifie « la salle de classe » en bassa, et *Malet Yon* « ton enseignant ». NDAP SUKULU est l'environnement d'évaluation du cours : une fiche de 20 questions tirées d'une banque de 100 par chapitre, et dix laboratoires pratiques, minutés et en nombre de tentatives limité. Le code de cours est **INF3226**. La présentation complète figure au début du livre.

| Utilisation | Où |
|---|---|
| En ligne | `https://maletyon.github.io/cours-asi/ndap-sukulu/` |
| Sur un ordinateur, sans Internet | archive téléchargeable dans [`ndap-sukulu/`](ndap-sukulu/) |
| Sur un téléphone (fiches seulement) | `https://maletyon.github.io/cours-asi/ndap-sukulu/telephone/` |
| Si votre réseau bloque `github.io` | adresse de secours `https://raw.githack.com/MaletYon/cours-asi/main/ndap-sukulu/`, ou [archive à télécharger](https://github.com/MaletYon/cours-asi/raw/main/ndap-sukulu/NDAP_SUKULU_ASI_ordinateur.zip) pour travailler hors ligne |

La connexion se fait avec le matricule et le mot de passe remis par l'enseignant. Les copies sont remises à l'enseignant sous forme d'un fichier chiffré ; il les corrige et publie les résultats, que chacun consulte dans l'application. Le mode d'emploi complet, pour l'étudiant et pour l'enseignant, est dans [`ndap-sukulu/README.md`](ndap-sukulu/README.md). Les fiches au format texte, une par journée, restent disponibles dans [`fr/fiches/`](fr/fiches/).

| Lab | Chapitre | Sujet |
|---|---|---|
| ASI-LAB-01 | 4 | Construire la cartographie des risques de LiZbiZ |
| ASI-LAB-02 | 3 | Analyser la matrice des droits de LiZbiZ |
| ASI-LAB-03 | 8 | Coter les documents sollicités, dimensionner les échantillons |
| ASI-LAB-04 | 9 | Contrôler une décomposition du domaine D |
| ASI-LAB-05 | 11 | Mesurer, situer et comparer les domaines |
| ASI-LAB-06 | 15 | Audit de conformité des paiements de l'ANPP |
| ASI-LAB-07 | 18 | Tests substantifs sur les données |
| ASI-LAB-08 | 21 | Audit d'infrastructure des quatre centres |
| ASI-LAB-09 | 23 | Auditer la continuité du système central de la BANQUE SANAGA |
| ASI-LAB-10 | 26 | Synthèse des trois cas |

## Compiler le livre

Avec une distribution LaTeX : depuis `fr/`, `pdflatex main_fr`, `biber main_fr`, `makeindex main_fr`, puis deux fois `pdflatex main_fr`.
Les présentations se régénèrent avec `python _outils_presentations/gen_specs.py` puis `python _outils_presentations/run.py ASI all` (Python 3 et python-pptx).

## Recherche

La méthode du cours s'appuie sur deux prépublications déposées sur HAL : *Vers l'auditologie* (A0, `hal-05701007`) et l'instrument OUI/NON/NEK (A1, `hal-05701270`). Les autres appuis sont des travaux publiés et vérifiables, listés dans la bibliographie du livre.

## Normes et documents sous licence

Les normes ISO/IEC et les autres documents sous licence cités dans le cours **ne sont pas fournis** dans ce dépôt.

## Licence

Contenu pédagogique : [CC BY-NC-SA 4.0](LICENSE.md). Code du générateur de présentations : MIT. Voir [`LICENSE.md`](LICENSE.md).
