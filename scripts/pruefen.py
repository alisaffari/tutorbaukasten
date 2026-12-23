#!/usr/bin/env python3
"""Automatische Prüfung des Repos. Beendet sich mit Fehler, wenn etwas nicht stimmt."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "kern"))
from elterndatei import entschluesseln, verschluesseln  # noqa: E402

fehler = []


def pruefe(ok, text):
    if not ok:
        fehler.append(text)


def lies(pfad):
    return (ROOT / pfad).read_text(encoding="utf-8")


def ueberschriften(text):
    return re.findall(r"^## .+$", text, re.M)


# Fertige Texte sind aktuell und passen in ChatGPT.
lauf = subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), "--check"], capture_output=True, text=True)
pruefe(lauf.returncode == 0, (lauf.stderr or lauf.stdout).strip())
laenge = len(lies("dist/chatgpt/projekt-anweisung.txt"))
pruefe(laenge <= 7900, f"Projekt-Anweisung hat {laenge} Zeichen, ChatGPT nimmt höchstens 8000 (Ziel: 7900).")

# Version steht im Changelog.
version = lies("VERSION").strip()
pruefe(re.fullmatch(r"\d+\.\d+\.\d+", version), "VERSION hat nicht die Form 1.2.3")
pruefe(f"## [{version}]" in lies("CHANGELOG.md"), f"CHANGELOG.md: Eintrag für {version} fehlt")

# Beispielkind folgt den Vorlagen.
for datei in ("kinderprofil", "lernstand"):
    pruefe(ueberschriften(lies(f"vorlage/{datei}.md")) == ueberschriften(lies(f"beispiel/sarah/{datei}.md")),
           f"beispiel/sarah/{datei}.md: Abschnitte weichen von der Vorlage ab")
pruefe(ueberschriften(lies("vorlage/eltern-datei.md")) == ueberschriften(lies("beispiel/sarah/eltern-datei-klartext.md")),
       "Eltern-Datei von Sarah weicht von der Vorlage ab")
pruefe(len(lies("beispiel/sarah/lernstand.md").split()) <= 900, "Lernstand von Sarah ist zu lang")

# Vertrauliches steht nie dort, wo das Kind mitliest.
TABU = r"\b(LRS|Legasthenie|AD(H)?S|Dyskalkulie|Diagnose:|Prüfungsangst|Nachteilsausgleich|Beratungsstelle)\b"
for datei in ("beispiel/sarah/kinderprofil.md", "beispiel/sarah/lernstand.md", "vorlage/kinderprofil.md", "vorlage/lernstand.md"):
    treffer = re.search(TABU, lies(datei))
    pruefe(not treffer, f"{datei}: vertraulicher Begriff {treffer and treffer.group()!r}")

# Eltern-Datei: hin und zurück, falsches Passwort, Veränderung, Umlaute.
klar = lies("beispiel/sarah/eltern-datei-klartext.md")
passwort = "Kletterwand-2027"
datei = lies("beispiel/sarah/Eltern-Datei.txt")
pruefe(entschluesseln(datei, passwort) == klar, "Eltern-Datei.txt passt nicht zum Klartext")
pruefe(entschluesseln(datei.replace("\n", "\r\n"), f" {passwort} ") == klar, "Windows-Zeilenenden machen die Datei kaputt")
pruefe("LRS" not in datei, "Eltern-Datei.txt enthält Klartext")
pruefe("Kinderprofil und Lernstände bleiben erhalten" in datei, "Hinweis zum verlorenen Passwort fehlt")
probe = verschluesseln("Größe: ✓ süß", "Gru\u0308ne-Wand")
pruefe(entschluesseln(probe, "Gr\u00fcne-Wand") == "Größe: ✓ süß", "Umlaute im Passwort funktionieren nicht")


def muss_scheitern(aktion, text):
    try:
        aktion()
    except ValueError:
        return
    fehler.append(text)


muss_scheitern(lambda: entschluesseln(datei, "Momo1234"), "Falsches Passwort wird angenommen")
muss_scheitern(lambda: verschluesseln("x", "kurz"), "Zu kurzes Passwort wird angenommen")
muss_scheitern(lambda: entschluesseln("Hallo", passwort), "Beliebiger Text gilt als Eltern-Datei")
zeilen = datei.split("\n")
zeilen[8] = ("A" if zeilen[8][0] != "A" else "B") + zeilen[8][1:]
muss_scheitern(lambda: entschluesseln("\n".join(zeilen), passwort), "Veränderte Datei fällt nicht auf")

# Schutzregeln dürfen nicht versehentlich verschwinden.
anweisung, eltern = lies("dist/chatgpt/projekt-anweisung.txt"), lies("dist/chatgpt/eltern-chat.txt")
for satz in ("öffne, entschlüssle oder deute sie nie", "116 111", "höchste Nummer", "Kinder unter 13", "Training"):
    pruefe(satz in anweisung, f"Projekt-Anweisung: Regel fehlt: {satz}")
for satz in ("Gesundheitsdaten", "nirgends gespeichert", "Lernstände bleiben erhalten", "Diesen Chat löschen"):
    pruefe(satz in eltern, f"Eltern-Chat: Hinweis fehlt: {satz}")

for datei in ("kinderprofil", "lernstand"):
    pruefe(lies(f"vorlage/{datei}.md").strip() in anweisung, f"Projekt-Anweisung: Vorlage {datei} fehlt")
if re.search(r"^REPO_SLUG=\S", lies("projekt.env"), re.M):
    pruefe(f"/v{version}/dist/chatgpt/tutorwissen.md" in anweisung, "Projekt-Anweisung: Link zum Tutorwissen passt nicht zur Version")

# Lehrpläne haben Quelle und Stand.
for p in (ROOT / "lehrplaene").rglob("*.md"):
    if p.parent != ROOT / "lehrplaene":
        t = p.read_text(encoding="utf-8")
        pruefe("**Quelle:** [" in t and "**Stand:**" in t, f"{p.relative_to(ROOT)}: Quelle oder Stand fehlt")

# Links zwischen Dateien stimmen.
for p in ROOT.rglob("*.md"):
    if {".git", "vorlage", "dist"} & set(p.relative_to(ROOT).parts) or p.name == "vorlage.md":
        continue
    for ziel in re.findall(r"\]\(([^)#\s]+)[^)]*\)", p.read_text(encoding="utf-8")):
        if not re.match(r"https?:|mailto:", ziel):
            pruefe((p.parent / ziel).exists(), f"{p.relative_to(ROOT)}: Link {ziel} führt ins Leere")

if fehler:
    print("FEHLER")
    print("\n".join(f"  - {f}" for f in fehler))
    sys.exit(1)
print(f"OK – v{version}, Projekt-Anweisung {laenge} von 8000 Zeichen")
