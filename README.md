# Tutorbaukasten

**Bau deinem Kind einen eigenen Lerntutor in ChatGPT.** Er kennt die Klasse, die Bücher, die nächsten Tests und weiß, wie dein Kind gut lernt. Kostenlos, quelloffen und ohne Programmieren.

> **Version 0.1 – zum Ausprobieren.** Die Texte sind neu und noch wenig getestet. ChatGPT macht Fehler: Schau besonders am Anfang mit drauf.

## Was du brauchst
- **ChatGPT Go oder höher.** Go kann Werbung zeigen, Plus nicht. Kostenlos geht es auch, aber mit [Nachteilen](docs/kostenlos-ausprobieren.md).
- Handy, Tablet oder Computer. Das Projekt liegt in deinem ChatGPT-Konto und ist deshalb auf allen Geräten gleich.
- Etwas Zeit und Ruhe für das Interview. Du brauchst **kein** GitHub-Konto.

## So geht’s

### 👉 [Zur Einrichtungs-Seite](https://alisaffari.github.io/tutorbaukasten/)

1. **Text einfügen:** In ChatGPT ein neues Projekt anlegen und den kopierten Text bei den Anweisungen einfügen.
2. **„Start“ schreiben:** Das machst du als Elternteil. Der Tutor stellt dir Fragen zu deinem Kind, du tippst oder sprichst. Daraus erstellt er das **Kinderprofil** und den ersten **Lernstand**. Beide speicherst du mit „Zu Projektquellen hinzufügen“.
3. **Loslernen:** Neuer Chat, Foto der Checkliste, und dein Kind kann anfangen.

Schalte vorher das [Training mit euren Daten ab](docs/datenschutz.md#training-abschalten). Ausführlich mit Hilfe bei Problemen: [ChatGPT einrichten](docs/chatgpt-einrichten.md)

## So lernt ihr für einen Test
1. Neuer Chat im Projekt, für jedes Testthema ein eigener.
2. Checkliste fotografieren und dazuschreiben: „Ich schreibe am 21. Januar Mathe. Mach mir einen Plan.“
3. Der Tutor gibt eine Aufgabe nach der anderen und erst Tipps, dann Lösungen.
4. Am Ende „Fertig“ schreiben und den neuen Lernstand speichern.

**Mit Plan, Beispiel-Chat und Sätzen zum Kopieren:** [Für einen Test oder ein Thema lernen](docs/fuer-einen-test-lernen.md)

**Du lernst mit und tippst selbst?** Schreib „Jetzt tippe ich“. Dann sagt dir der Tutor in jeder Nachricht, was du vorliest und was du eintippst.

## Erst einmal ausprobieren?
Nimm unser erfundenes [Beispielkind Sarah](beispiel/sarah/README.md). So siehst du, wie der Tutor arbeitet, bevor du etwas über dein Kind eingibst.

## Ab welchem Alter?
- **Unter 13:** nur gemeinsam mit dir, über dein Konto.
- **Ab 13:** mit eigenem Konto und deiner Zustimmung. Du kannst das Projekt mit deinem Kind teilen. Dein Kind kann dann **alles** im Projekt lesen, auch die Chats.

## Wichtig zu Daten
- Alles, was du eingibst, verarbeitet OpenAI. Alle Angaben sind freiwillig, voller Name und Adresse werden nicht gebraucht.
- Gibst du im Eltern-Chat **Diagnosen** wie ADS oder LRS an, sind das **Gesundheitsdaten**. Sie kommen in eine verschlüsselte [Eltern-Datei](docs/eltern-datei.md), damit dein Kind sie nicht zufällig liest. OpenAI sieht sie beim Ausfüllen trotzdem.
- **Passwort der Eltern-Datei verloren?** Dann legst du nur diese Datei neu an. Kinderprofil und Lernstände bleiben erhalten.

## Welche KI?
| | Stand |
| --- | --- |
| **ChatGPT** | ab Version 0.1 |
| **Claude** | geplant (Konto erst ab 18, also nur gemeinsam mit einem Elternteil) |
| **Gemini** | geplant |

Mehr dazu in der [Roadmap](ROADMAP.md).

## Mitmachen
Lehrkräfte, die unsere [Lehrpläne](lehrplaene/README.md) gegenlesen, und Eltern, die testen, helfen am meisten. So geht’s: [CONTRIBUTING.md](CONTRIBUTING.md). Bitte **nie echte Daten von Kindern** posten.

## Lizenz
[MIT](LICENSE): frei nutzen, ändern und weitergeben. Ideen und Dank: [DANKSAGUNG.md](DANKSAGUNG.md). Der Tutorbaukasten ist kein Angebot von OpenAI, Anthropic oder Google und ersetzt keine Lehrkraft, Therapie oder ärztlichen Rat.
