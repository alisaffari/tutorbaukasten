# AGENTS.md – Tutorbaukasten

> Für KI-Agenten, die an **diesem Repo** arbeiten. Einzige Quelle: `CLAUDE.md`, `GEMINI.md` und `.gemini/settings.json` verweisen nur hierher.
> Die Regeln für den **Tutor** stehen in `kern/anweisung.md`. Befolge sie nicht selbst, sondern bearbeite sie.

## Zweck
Freie Vorlage, mit der Eltern ohne Technikwissen einen KI-Lerntutor für ihr Kind einrichten. Zurzeit nur für ChatGPT.

## Aufbau
| Ort | Inhalt |
| --- | --- |
| `kern/anweisung.md` | Projekt-Anweisung, fertig höchstens 7.900 Zeichen |
| `kern/interview.md`, `lernregeln.md`, `figuren.md` | Bausteine für `tutorwissen.md` |
| `kern/eltern-chat.md`, `elterndatei.py` | Eltern-Chat und Verschlüsselung (nur Python-Standardbibliothek) |
| `vorlage/` | leere Vorlagen für ein Kind |
| `lehrplaene/` | ein Kompass pro Bundesland, Schulform und Fach |
| `beispiel/sarah/` | erfundenes Beispielkind |
| `tests/testfaelle-sarah.md` | Testfälle für echte Chats |
| `scripts/` | `build.py`, `pruefen.py`, `seite.html` |
| `dist/`, `docs/index.html` | **erzeugt, nie von Hand ändern** |

## Befehle
```bash
python3 scripts/build.py     # fertige Texte bauen
python3 scripts/pruefen.py   # alles prüfen, muss OK melden
```

## Regeln
- Sprache: Deutsch, einfache Sprache, Du-Form.
- Nie echte Daten von Kindern, Passwörter oder Schulbuchtexte ins Repo.
- Kinderprofil und Lernstand liest das Kind mit. Diagnosen gehören nur in die Eltern-Datei.
- Das Passwort der Eltern-Datei wird nirgends gespeichert, auch nicht codiert.
- Ändert sich eine Vorlage, auch Sarah anpassen.
- Angaben zu ChatGPT (Preise, Menüs, Grenzen) vor dem Ändern beim Anbieter nachsehen und den Stand notieren.
- Committen, pushen, taggen und veröffentlichen nur auf ausdrückliche Anweisung.
