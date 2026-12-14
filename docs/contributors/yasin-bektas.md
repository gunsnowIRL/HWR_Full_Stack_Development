[← Contributors](README.md)

# Yasin Bektas

## Meta-Goals

### Target grade

1.0 - 1.7

### Personal goals

My main goal for this module is to get a good grade.

I want to properly understand the basics of full-stack web development and especially Python. As an information systems student, I see it as part of my degree.

Personally, I'm hoping for a smooth workflow, good group work and a good time together.

## Eidesstattliche Erklärung

**[Yasin Bektas, Matrikelnr.: 77211933574]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

**Verwaltung von Stellenanzeigen**

Ich war für das Feature zur Verwaltung Stellenanzeigen aus der Unternehmenssicht verantwortlich, sodass Unternehmen ihre Angebote auf der Plattform erstellen und verwalten können.

Die Unternehmen können ihre eigenen Stellenanzeigen erstellen, bearbeiten, archivieren und wiederherstellen.
Statt Stellenanzeigen dauerhaft zu löschen, können die Unternehmen dadurch sie archivieren und bei bedarf wiederherstellen.

Zudem hatte ich eine Zugriffskontrolle implementiert, die sicherstellt, dass nur angemeldete Unternehmensnutzer Stellenanzeigen verwalten können und dass Unternehmen nur auf ihre eigenen Stellenanzeigen zugreifen und auch ändern können. 

**Schritt für Schritt Anleitung**
1. Anwendung starten.
2. Mit einem Unternehmenskonto anmelden.
3. In der Navigationsleiste auf "Profil" klicken.
4. Runter scrollen und auf "Meine Anzeigen" klicken.
5. Auf der Seite zur Verwaltung der Stellenanzeigen auf "Neue Stellenanzeige erstellen" klicken.
6. Pflichtangaben ausfüllen: Titel, Beschreibung, Anforderungen, Beschäftigungsart, Gehalt in EUR, Dauer in Monaten, Studiengang und Standort. Der Link zur Webseite ist optional.
7. Auf "Stellenanzeige erstellen" klicken, um das Formular abzusenden. Nach dem erfolgreichen Absenden wird man zur Seite zur Verwaltung der Stellenanzeigen weitergeleitet.
8. Die neue Stellenanzeige erscheint anschließend unter "Aktive Stellenanzeigen".
9. Anschließend Auf "Bearbeiten" klicken, um eine aktive Stellenanzeige zu bearbeiten. Die Angaben ändern und mit "Stellenanzeige bearbeiten" speichern.
10. Auf "Archivieren" klicken, um eine aktive Stellenanzeige in den Bereich "Archivierte Stellenanzeigen" zu verschieben.
11. Auf "Wiederherstellen" klicken, um eine archivierte Stellenanzeige wiederherzustellen und zurück in die Liste der aktiven Stellenanzeigen zu verschieben.


| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Erstellung / Registrierung des Blueprints für die Stellenanzeigenverwaltung in der Flask-Anwendung | [a6154d9](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/a6154d9), [1177e91](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/1177e91) | [Flask-Dokumentation – Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/), AI Directory |
| Implementierung des Formulars, des HTML-Templates und der Backend-Logik zum Erstellen von Stellenanzeigen | [a6154d9](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/a6154d9), [1177e91](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/1177e91), [6647cce](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/6647cce), [06777da](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/06777da) | [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask-SQLAlchemy – Legacy Query Interface](https://flask-sqlalchemy.readthedocs.io/en/stable/legacy-query/), AI Directory |
| Anpassung der Formularfelder an das Datenbankmodell und Implementierung der Auswahlfelder für Beschäftigungsart und Studiengang| [362c3e3](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/362c3e3), [6647cce](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/6647cce), [ed5da60](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/ed5da60) | [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask-SQLAlchemy – Legacy Query Interface](https://flask-sqlalchemy.readthedocs.io/en/stable/legacy-query/), AI Directory |
| Implementierung der Login-Pflicht und der Zugriffskontrolle für unternehmenseigene Stellenanzeigen | [6647cce](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/6647cce) | [Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [Flask-SQLAlchemy – Legacy Query Interface](https://flask-sqlalchemy.readthedocs.io/en/stable/legacy-query/), AI Directory |
| Implementierung der Datenbankabfragen und der getrennten Darstellung aktiver und archivierter Stellenanzeigen | [6647cce](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/6647cce), [8f82ee6](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/8f82ee6), [06777da](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/06777da) | [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask-SQLAlchemy – Legacy Query Interface](https://flask-sqlalchemy.readthedocs.io/en/stable/legacy-query/), [Full-stack web development](https://hwrberlin.github.io/fswd/fswd-intro.html), [HTML + CSS](https://hwrberlin.github.io/fswd/html-css.html), AI Directory |
| Implementierung der Bearbeitungsfunktion für Stellenanzeigen mit vorausgefüllten Formularfeldern | [6647cce](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/6647cce), [06777da](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/06777da) | [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask-SQLAlchemy – Legacy Query Interface](https://flask-sqlalchemy.readthedocs.io/en/stable/legacy-query/), AI Directory |
| Implementierung der statusbasierten Archivierung und Wiederherstellung von Stellenanzeigen | [6647cce](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/6647cce), [ed5da60](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/ed5da60), [06777da](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/06777da) | Eigene Designentscheidung ([DD-04](../design-decisions/dd-04.md)), [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask-SQLAlchemy – Legacy Query Interface](https://flask-sqlalchemy.readthedocs.io/en/stable/legacy-query/), AI Directory |
| Gestaltung der Templates und Formulare mit Bootstrap | [8f82ee6](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/8f82ee6), [06777da](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/06777da) | [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), AI Directory |
| Anpassung des Modells `JobPosts` (Foreign Keys, Relationships, Status und Standort) | [b6d6247](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/b6d6247), [ed5da60](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/ed5da60), [06777da](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/06777da) | [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), AI Directory |


---

## Portfolio Ownership

[Indicate your [Portfolio Ownership](https://hwrberlin.github.io/fswd/assessment.html#vertical-feature-and-portfolio-ownership). Usually, it will be sufficicent to just write something like: "I owned Portfolio **B** in our **4-person** team."

**In addition**, supply ample proof of ownership, primarily through work diary entries, git commit traces, and other useful artifacts. Maintain a table like this.]

| Portfolio Task | Proof |
| :-- | :-- |
| **Discovery Process** | |
| Plan discovery activities | [Discovery Plan](../product-discovery/material/02-up/.todo) |
| Maintain discovery evidence | *01.11.:* I reminded everybody to upload their discovery evidence |
| | *05.11.:* I checked all uploads for completeness |
**API** | |
| Integrate API behavior | [74a6b7](https://github.com/hwrberlin/fswd/commit/74a6b7) |
| | |
| | |

---

## Design Decisions that I led

- [00: Title](../design-decisions/dd-00.md)
- [01: How to access the database - SQL or SQLAlchemy](../design-decisions/dd-01.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  |         |                |                                 |                             |
| 02  |         |                |                                 |                             |
| ... |         |                |                                 |                             |
