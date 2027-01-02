# Information systems audit (INF3226), English version

| Item | Where |
|---|---|
| Course book | [`main_en.pdf`](main_en.pdf), source [`main_en.tex`](main_en.tex) |
| Slide decks | [`presentations/`](presentations/), PDF in [`presentations/pdf/`](presentations/pdf/) |
| Daily worksheets | [`fiches/`](fiches/) |
| Practical cases | [`cas_pratiques/`](cas_pratiques/) |
| Book sources | `front/`, `partie*/`, `annexes/`, `bibliographie/`, `figures/`, `Style_ASI_en.sty` |

To build the book, run from this folder `pdflatex main_en`, `biber main_en`, `makeindex main_en`, then `pdflatex main_en` twice. The practical cases build from this folder too, with `pdflatex -output-directory=cas_pratiques cas_pratiques/ASI_cas_pratiques.tex`.

[Course home page](../README.md) · [Version française](../fr/README.md)
