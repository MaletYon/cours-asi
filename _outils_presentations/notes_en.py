"""Speaker notes (English), composed from each slide, followed by the notes written in the specs."""
import re

ORD = ["First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh", "Eighth", "Ninth", "Tenth"]


def clean(s):
    s = str(s).replace("**", "").replace("\n", " ")
    return re.sub(r"\s+", " ", s).strip()


def phrase(s):
    s = clean(s)
    if s and s[-1] not in ".!?:”)":
        s += "."
    return s[:1].upper() + s[1:] if s else s


def enum(items):
    out = []
    for i, it in enumerate(items):
        lab = ORD[i] if i < len(ORD) else "Next"
        t = clean(it)
        out.append(f"{lab}: {t}" + ("" if t.endswith((".", "?", "!", "…")) else "."))
    return " ".join(out)


def _side(side):
    if not side:
        return ""
    t = side.get("text", "")
    t = " ".join(clean(x) for x in t) if isinstance(t, list) else clean(t)
    return f" Box “{clean(side.get('head', ''))}”: {t}"


def compose(d, course, day):
    k = d["k"]
    titre = clean(d.get("title", ""))
    kick = clean(d.get("kicker", ""))
    L = []
    if k == "title":
        if day:
            L.append(f"Good morning everyone. This is day {day} of {course.get('n_jours', 15)} of the course “{course['titre']}”.")
        else:
            L.append(f"Good morning everyone. This presentation gives an overview of the course “{course['titre']}”.")
        L.append(f"Today's session is entitled: {titre}.")
        if d.get("sub"):
            L.append(f"I suggest you keep this sentence in mind: {clean(d['sub'])}")
        if d.get("right"):
            L.append(f"We will work on: {clean(d['right'])}.")
        L.append("Have something to write with: every notion seen today will be checked by the NDAP SUKULU worksheet of the chapter.")
    elif k == "synthese":
        L.append(f"{kick or 'Summary'}. Before moving on, let us fix the key points.")
        L.append(enum(d["items"]))
        L.append("If any of these points is not clear, now is the time to ask.")
    elif k == "agenda":
        L.append("Here is the plan of our session.")
        for dur, it in d["items"]:
            L.append(f"We will spend {clean(dur)} on: {clean(it)}.")
        L.append("I will tell you each time we move to a new part.")
    elif k == "chapitre":
        L.append(f"We now open {clean(d.get('short', d.get('num', '')))}, “{titre}”.")
        if d.get("part"):
            L.append(f"It belongs to {clean(d['part'])}.")
        if d.get("question"):
            L.append(f"The question that guides the whole chapter is this: {clean(d['question'])} "
                     "Keep it in mind: we will answer it at the end.")
    elif k == "objectifs":
        L.append("Here is what you should be able to do at the end of this chapter.")
        L.append(enum(d["items"]))
        L.append("These objectives are exactly those checked by the exercises of the book and the self-assessment worksheet.")
    elif k == "table":
        L.append(f"{kick + '. ' if kick else ''}This table is about: {titre}.")
        head = [clean(h) for h in d["head"]]
        L.append("Let us read it line by line.")
        for r in d["rows"]:
            cells = [clean(c) for c in r]
            if len(cells) > 1:
                parts = "; ".join(f"{head[i].lower()}: {cells[i]}" for i in range(1, min(len(cells), len(head))) if cells[i])
                L.append(f"{cells[0]}: {parts}.")
            else:
                L.append(phrase(cells[0]))
        if d.get("note"):
            L.append(f"Remember: {clean(d['note'])}")
    elif k == "steps":
        L.append(f"{titre}. The approach has {len(d['items'])} steps, to be followed in order.")
        for i, (h, t) in enumerate(d["items"], 1):
            L.append(f"Step {i}, {clean(h)}: {clean(t)}")
    elif k == "stats":
        L.append(f"{titre}{', ' + kick if kick else ''}. Figures to remember.")
        for v, lab in d["items"]:
            L.append(f"{clean(v)}: {clean(lab)}.")
        if d.get("bottom"):
            L.append(phrase(d["bottom"]))
    elif k == "points":
        L.append(f"{kick + '. ' if kick else ''}{titre}.")
        L.append(enum(d["items"]))
        L.append(_side(d.get("side")).strip())
    elif k == "cards":
        L.append(f"{kick + '. ' if kick else ''}{titre}.")
        if d.get("lead"):
            L.append(phrase(d["lead"]))
        for c in d["items"]:
            L.append(f"{clean(c.get('head', ''))}: {clean(c.get('text', ''))}")
    elif k == "definition":
        L.append("Let us stop on a definition, to be noted word for word.")
        for item in d["items"]:
            L.append(f"{clean(item[0])}: {clean(item[1])}")
        if d.get("source"):
            L.append(f"Source: {clean(d['source'])}.")
        L.append("Ask yourselves each time: which example from the running case illustrates this definition?")
    elif k == "scenario":
        L.append(f"Let us turn to the case. {titre}{' (' + clean(d['label']) + ')' if d.get('label') else ''}.")
        for p in d.get("text", []):
            L.append(clean(p))
        L.append("In this account, carefully distinguish what is observed from what is interpreted.")
    elif k == "compare":
        L.append(f"{kick + '. ' if kick else ''}{titre}. Let us compare the two columns.")
        for side in ("left", "right"):
            s = d.get(side) or {}
            items = "; ".join(clean(x) for x in s.get("items", []))
            L.append(f"{clean(s.get('head', ''))}: {items}.")
        if d.get("bottom"):
            L.append(phrase(d["bottom"]))
    elif k == "quote":
        L.append(f"Let us listen to this quotation: “{clean(d['text'])}”, {clean(d['author'])}.")
        L.append("I leave you a moment to react: what does it tell us about governance?")
    elif k == "exercice":
        L.append(f"Time for the exercise: {clean(d.get('title', 'your turn'))}.")
        if d.get("duree"):
            L.append(f"Duration: {clean(d['duree'])}.")
        if d.get("text"):
            L.append(f"Instructions: {clean(d['text'])}")
        for i, q in enumerate(d.get("questions", []), 1):
            L.append(f"Question {i}: {clean(q)}")
        L.append("Let them work, walk between the groups, then have two or three answers reported "
                 "before giving the correction.")
    elif k == "maison":
        L.append("For the next session, here is your personal work.")
        if d.get("ateliers"):
            L.append("Question and answer workshops: " + "; ".join(clean(a) for a in d["ateliers"]) + ".")
        if d.get("labs"):
            L.append("NDAP SUKULU labs: " + "; ".join(clean(a) for a in d["labs"]) + ".")
        if d.get("lecture"):
            L.append("Preparatory reading: " + "; ".join(clean(a) for a in d["lecture"]) + ".")
        L.append("If the portal is not yet open, the paper worksheets are in the course worksheet folder.")
    elif k == "fin":
        L.append(f"To conclude, the next session will cover: {clean(d['next'])}.")
        if d.get("items"):
            L.append("We will see in particular: " + "; ".join(clean(i) for i in d["items"]) + ".")
        L.append("Thank you for your attention. I will now take your questions.")
    else:
        L.append(titre)
    txt = " ".join(x for x in L if x)
    if d.get("notes"):
        txt += "\n\nNote for the presenter: " + clean(d["notes"])
    return txt
