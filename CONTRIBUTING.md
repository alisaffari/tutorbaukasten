# Mitmachen

Danke, dass du hilfst! Auch ohne Programmieren geht viel: testen, Texte vereinfachen, Lehrpläne gegenlesen.

## Regeln
- **Nie echte Daten von Kindern**, auch nicht in Screenshots oder Beispielen. Nimm Sarah.
- Keine Texte oder Bilder aus Schulbüchern.
- Keine geschützten Figuren aus Filmen, Büchern oder Spielen.
- Einfache Sprache: kurze Sätze, Du-Form, keine Fachwörter ohne Erklärung.
- Schutzregeln (Abschnitt 5 der Projekt-Anweisung) nur ändern, wenn sie dadurch besser schützen.

## Etwas ändern
1. Ändere nur die Quellen in `kern/`, `vorlage/`, `lehrplaene/` oder `scripts/seite.html`. `dist/` und `docs/index.html` werden erzeugt.
2. `python3 scripts/build.py`
3. `python3 scripts/pruefen.py`
4. Bei Änderungen am Tutor: passende [Testfälle](tests/testfaelle-sarah.md) in ChatGPT durchspielen und das Ergebnis in den Pull Request schreiben.
5. Eintrag im [Changelog](CHANGELOG.md).

## Release
1. `VERSION` und `CHANGELOG.md` anpassen, bauen, prüfen, committen.
2. `git tag -a v1.2.3 -m "Version 1.2.3"`, dann beides **zusammen** hochladen: `git push origin main v1.2.3`. Die Projekt-Anweisung lädt ihr Wissen aus genau diesem Tag, ohne ihn führt der Link ins Leere.
3. GitHub prüft alles und veröffentlicht das Release mit den fertigen Dateien.
