[← Product Discovery](README.md)

# Solution Elements

## Übersicht: Idee, Herkunft, Stand

Stand der Umsetzung laut Repo am 14.12.2026 (Commit `fe1b456`), Suche und Merkliste nachgezogen nach Repo-Stand vom 15.12.2026.

| Lösungselement | Herkunft | Stand |
| :-- | :-- | :-- |
| Zentrale Stellenbörse: Unternehmen veröffentlichen Praktikumsstellen | Canvas 12.10. ("Praktikumsplattform"), README 26.10. | Umgesetzt (V2 Stellen verwalten, Yasin. V3 Stellen finden, Hannes) |
| Filter nach Ort, Art der Anstellung und Studiengang, kombinierbar | Canvas 12.10. ("Filterfunktion (?)"), Vorschläge im Team 11.12. (Studiengang, Gehalt, Semester) | Umgesetzt, siehe [DD-06](../design-decisions/dd-06.md) |
| Freie Suche (Suchfeld) | README 26.10. ("Such- und Filterfunktion") | Im Nutzertest am 14.12. ohne Funktion (Issue #42). Danach umgesetzt: Suchbegriff läuft über dieselbe Route und Filterfunktion wie die Filter (`stellen.py`, `base.html`). [4390055](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/4390055) |
| Zugang für Studierende nur mit Uni-Mail | Canvas 12.10. ("Anmeldung nur mit Uni-Konto", "Leadqualifizierung") | Umgesetzt (`forms.py`, Prüfung auf `@stud.hwr-berlin.de`) |
| Studiengang im Profil | Canvas 12.10. ("Studiengangsabfrage") | Umgesetzt (Studierendenprofil, V1 Kseniia) |
| Geprüfte Praktikumsstellen durch die Hochschule | Canvas 12.10. ("von der Uni zertifizierte Praktikumsstellen") | Bewusst nicht in der Plattform, siehe [DD-00](../design-decisions/dd-00.md) |
| Bewertung, Auszeichnung "von Studierenden empfohlen" | Canvas 12.10., bestätigt durch Idee der Praxisberatung (15.10.) | Nicht umgesetzt |
| Schwarzes Brett für Gesuche von Studierenden | Idee der Praxisberatung (15.10.) | Nicht umgesetzt (in der README von Anfang an als optional markiert) |
| Merkliste ("Gespeichert") | Value Proposition 02.11. | Umgesetzt am 15.12. nur für Studierende (`favorites.py`), bei Unternehmen aus der Navigation entfernt. Commit [dfb6822](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/dfb6822e3a0661efb03a3b31dc9b92086e888756) |
| Chat zwischen Unternehmen und Studierenden | Value Proposition 02.11., [UI-Mockup "Chat"](../01-value-proposition.md#initial-target-scope-as-per-assignment)| Im Kickoff 16.11. gestrichen, ersetzt durch E-Mail-Link (`mailto`) |
| Willkommensseite vor dem Login | [Figma-Mockup (02.11.)](../01-value-proposition.md#initial-target-scope-as-per-assignment) | Verworfen, siehe unten |
| Stellen archivieren statt löschen | Yasin beim Umsetzen (11.12.) | Umgesetzt (V2) |
| Bewerbung nur mit Lebenslauf | Diskussion 09.12. bis 11.12. | Umgesetzt (V4 Mert, Anpassung durch Kseniia) |

---

## Raw Material

### 1. Value Proposition Canvas (12.10.2026)

[Foto](material/01-design-challenge/miro_board_canvas.png). Features und Pain Relievers aus dem Canvas sind die ersten Lösungselemente.

### 2. Ideen der Praxisberatung (15.10.2026)

Gesuche von Studierenden und Kennzeichnung favorisierter Praktikumsgeber. [Anfrage-Mail](material/01-design-decision/WhatsAppImage2026-12-14at17.01.59.jpeg), [Antwort-Mail](material/01-design-decision/WhatsAppImage2026-12-14at17.01.43.jpeg). Beide Ideen waren in der ersten Fassung der README, [Commit 71f4b5a](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/71f4b5a), ("Schwarzes Brett", Bewertungsfunktion), sind aber noch nicht umgesetzt.

### 3. Low-Res-Prototypen

- **UI-Scribbles in Figma** (Kseniia, ab 28.10.2026): [Figma-Projekt](https://www.figma.com/design/mNUL20xoICYd0ZvvsiPgz0/AppDevelopment?node-id=0-1&p=f&t=wrRFWj0ddMC6KJ3H-0). Screenshots der Screens stehen in der [Value Proposition](../01-value-proposition.md#initial-target-scope-as-per-assignment).
- **Happy Paths** in draw.io (Kseniia, 02.11.2026): [SVG im Repo](../assets/html/Happy_Paths.svg), [HTML-Export](../assets/html/happy_paths.drawio.html).

### 4. Feedback im Lab am 02.11.2026
[Notizen](material/03-solution-elements/Peer-Review.png)
- Vorauswahl zu Tags erstellen (welche Kategorien). Tags per Default, Unternehmen kann selbst einschränken.
- Bild 8, "gespeichert": Welchen Zweck erfüllt es, welche Pain Points löst es?
- Notiz machen, dass wir uns den Aufbau des Portals angeschaut und festgestellt haben, dass es unpraktisch ist, und deshalb z. B. dieses Feature gebaut haben. Vergleichende User Journey zur Darstellung (Grund: man muss mehrere Tabs öffnen).
- Bild 9: "jetzt bewerben" überdenken.
- Bild 10: Praktikumsbüro fragen, wozu wir die "Nachrichten"-Funktion brauchen.

Ergebnis: Die Nachrichten-Funktion wurde im Kickoff am 16.11. gestrichen. 

### 5. Entscheidungen im Team (Auszüge aus dem Teamchat)

**Willkommensseite verworfen (02.11.2026)**
> Kseniia: "... ein 'Welcome Screen' ... im Happy path nicht unterbringen da es a) die Gestaltung vom Happy Path sehr kompliziert macht und b) bin ich mittlerweile sehr unsicher, ob wir es im Verlauf des projekts doch iwie ausklammern."
> Hannes: "Dann lass es weg, wir gewinnen wenig, wenn wir es mit aufnehmen und es kostet dich scheinbar viel Zeit"

**Chat gestrichen, E-Mail stattdessen (16.11. bis 11.12.2026)**
> Hannes (16.11.): "Empfehlung ... war, nach wie vor drauf zu verzichten, aber das können wir ja jetzt nochmal neu bewerten anhand seiner Nachrichten"
> Mert (09.12.): "Den Chat hatten wir im Kickoff gestrichen (Kontakt per mailto). Kann das raus, oder plant jemand doch was damit?"
> Hannes (09.12.): "Mailto ist die kleinere Lösung, können wir noch einbauen, wenn er noch mehr von uns möchte"

**Lebenslauf als Pflicht für eine Bewerbung (11.12.2026)**
> Kseniia: "Es macht nämlich bisschen mehr Sinn sich ausschließlich mit einem Lebenslauf zu bewerben. Sonst bewirbt man sich nur mit seinen 'knappen Infos' über sich"
> Yasin: "finde sollte schon Pflicht sein"

**Filter nach Studiengang und Semester (11.12.2026)**
> Yasin: "Vielleicht interessiert es einen BWLer nicht wenn ein Angebot IT-lastig ist und nur an WiInfer gerichtet ist"
> Kseniia: "Vllt auch nach Semester ... Manchmal steht das aber wirklich in den Stellenausschreibungen"

**Archivieren statt löschen (11.12.2026)**
> Yasin: "... dass man die Stellen nicht löscht, sondern archiviert und dann wiederherstellen kann, falls man bspw nach 4-5 Monaten einen neuen Praktikanten einstellen möchte"
> Kseniia: "Das ist sogar sehr praktisch, haben wir in meinem Praktikum tatsächlich so gemacht"

**Merkliste für Unternehmen (12.12. und 14.12.2026)**
> Yasin: "was sollen die Unternehmen in der Merkliste haben?"
> Mert: "Gespeichert macht glaube ich nur für Studi Sinn"
> Hannes (14.12.): Bei Unternehmen "sollte das raus"

### Belege und Annahmen getrennt

| Aussage | Status |
| :-- | :-- |
| Filter nach Studiengang hilft Studierenden, unpassende Stellen auszublenden | **Annahme** im Team (11.12.), nicht getestet |
| Archivieren spart Unternehmen Arbeit bei wiederkehrenden Stellen | **Annahme**, gestützt durch eine Praktikumserfahrung im Team (Kseniia) |
| Anmeldung nur mit Uni-Mail führt zu passenderen Bewerbungen | **Annahme** (Canvas) |
| E-Mail-Link reicht statt Chat | **Teamentscheidung** aus Aufwandsgründen, nicht mit Nutzern geprüft |

### Lücken

- Die Frage aus dem Lab-Feedback, welchen Pain Point die Merkliste löst, ist nicht beantwortet.
- Die Bewertungsfunktion war ein zentrales Element (Canvas und Praxisberatung), ist aber nicht umgesetzt. Die Value Proposition beschreibt sie noch.