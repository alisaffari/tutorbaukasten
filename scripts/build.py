#!/usr/bin/env python3
"""Baut die fertigen Texte für ChatGPT und die Einrichtungs-Seite.

python3 scripts/build.py          schreibt dist/ und docs/index.html
python3 scripts/build.py --check  prüft nur, ob alles aktuell ist
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def lies(pfad):
    return (ROOT / pfad).read_text(encoding="utf-8")


def repo_slug():
    slug = re.search(r"^REPO_SLUG=(.*)$", lies("projekt.env"), re.M).group(1).strip()
    if slug and not re.fullmatch(r"[\w.-]+/[\w.-]+", slug):
        raise SystemExit("projekt.env: REPO_SLUG muss NAME/REPO sein.")
    return slug


def fuelle(text, werte):
    for name, wert in werte.items():
        text = text.replace("{{" + name + "}}", wert)
    offen = re.findall(r"\{\{\w+\}\}", text)
    if offen:
        raise SystemExit(f"Platzhalter nicht ersetzt: {offen}")
    return text


def ausgaben():
    version, slug = lies("VERSION").strip(), repo_slug()
    # Immer die feste Version laden, nie den Entwicklungsstand.
    link = ("Liegt es nicht in den Projektquellen, öffne genau diese Adresse und lies die Datei bis zum Ende: "
            f"https://raw.githubusercontent.com/{slug}/v{version}/dist/chatgpt/tutorwissen.md – "
            "Klappt das nicht, sag es kurz und arbeite mit dieser Anweisung weiter."
            if slug else "Liegt es nicht in den Projektquellen, bitte darum, tutorwissen.md hochzuladen, und arbeite solange mit dieser Anweisung.")
    anweisung = fuelle(lies("kern/anweisung.md"), {
        "VERSION": version, "WISSEN_LINK": link,
        "VORLAGE_KINDERPROFIL": lies("vorlage/kinderprofil.md").strip(), "VORLAGE_LERNSTAND": lies("vorlage/lernstand.md").strip()})
    plaene = sorted(p for p in (ROOT / "lehrplaene").rglob("*.md") if p.parent != ROOT / "lehrplaene")
    wissen = "\n\n".join([
        f"# TUTORWISSEN v{version}\n\nNachschlagewerk zur Projekt-Anweisung. Bei Widersprüchen gilt die Projekt-Anweisung.",
        lies("kern/interview.md").strip(), lies("kern/lernregeln.md").strip(), lies("kern/figuren.md").strip(),
        "## Lehrpläne",
        *[re.sub(r"^(#+) ", r"##\1 ", p.read_text(encoding="utf-8").strip(), flags=re.M) for p in plaene],
    ]) + "\n"
    eltern = fuelle(lies("kern/eltern-chat.md"), {
        "VERSION": version, "ELTERNDATEI_PY": lies("kern/elterndatei.py").strip(),
        "VORLAGE_ELTERN": "````markdown\n" + lies("vorlage/eltern-datei.md").strip() + "\n````"})
    seite = fuelle(lies("scripts/seite.html"), {
        "VERSION": version, "TEST_LINK": f"https://github.com/{slug}/blob/main/docs/fuer-einen-test-lernen.md" if slug else "fuer-einen-test-lernen.md", "ANWEISUNG": html.escape(anweisung), "WISSEN": html.escape(wissen), "ELTERN": html.escape(eltern)})
    return {"dist/chatgpt/projekt-anweisung.txt": anweisung, "dist/chatgpt/tutorwissen.md": wissen,
            "dist/chatgpt/eltern-chat.txt": eltern, "docs/index.html": seite}


def main():
    alt = []
    for pfad, text in ausgaben().items():
        ziel = ROOT / pfad
        if "--check" in sys.argv:
            if not ziel.is_file() or ziel.read_text(encoding="utf-8") != text:
                alt.append(pfad)
        else:
            ziel.parent.mkdir(parents=True, exist_ok=True)
            ziel.write_text(text, encoding="utf-8")
            print(f"{pfad}: {len(text)} Zeichen")
    if alt:
        raise SystemExit("Nicht aktuell, bitte scripts/build.py ausführen: " + ", ".join(alt))


if __name__ == "__main__":
    main()
