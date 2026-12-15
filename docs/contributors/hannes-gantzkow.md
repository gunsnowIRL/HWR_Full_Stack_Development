[← Contributors](README.md)


# Hannes Gantzkow

## Meta-Goals

### Target grade

Ich ziele immer auf eine zwei, bin über eine drei nicht traurig und eine eins macht meinen Tag ein ganzes Stück besser. Hinter dem Komma ist für mich sekundär. 

### Personal goals

Mein Ziel ist es vor allem, das Modul in einem angemessenen Aufwand-Nutzen-Verhältnis abzuschließen. Ich bin großer Anhänger des Pareto-Prinzips und freue mich, wenn ich das in meiner Arbeit anwenden kann. Für mich privat möchte ich gerne eine recht gute Note, ein funktionierendes Endprodukt, was bestenfalls als Referenz herhalten kann für spätere Projekte und einen vertiefenderen Einblick in die Koordinierung von Teams bei Programmieraufgaben.

---

## Eidesstattliche Erklärung

**[Hannes Gantzkow, Matrikelnr.: 77202200692]**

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

**Stellen finden und REST-API (V3)**

Meine Zuständigkeiten umfassten unter anderem das Feature "Stellen finden", dass für die Studierenden auf der Seite zentral ist. Sie sollen auf der Startseite alle aktiven Praktikumsstellen sehen können, sie nach Ort, Art der Anstellung und Studiengang filtern können, über das Suchfeld nach Begriffen suchen und so auch bei größeren Anzahlen von Stellen schnelle Ergebnisse für die eigene Suche liefern können und jede Stelle auf einer eigenen Detailseite ansehen können.

Die eingesetzten Filter lassen sich auch kombinieren: Innerhalb einer Filtergruppe gilt ein logisches ODER (z. B. Berlin oder Hamburg), zwischen den Filtergruppen gilt ein logisches UND (z. B. Berlin oder Hamburg und Pflichtpraktikum). Gefiltert wird direkt in der Datenbankabfrage (siehe [DD-06](../design-decisions/dd-07.md)). Archivierte Stellen (siehe [DD-04](../design-decisions/dd-04.md)) habe ich bewusst aus der Anzeige auf der Stellenseite ausgenommen.

Außerdem habe ich die REST-API für unsere App umgesetzt. Sie liefert dieselben Stellen mit denselben Filtern als JSON. So arbeiten Startseite und API nach derselben Logik. Sinnvoll sind diese API-Daten, wenn ander Anwendungen diese auswerten wollen, wie zum Beispiel die Praxisberatung, um die Stellen auf der Hochschulseite oder im Intranet einbinden zu können. 

### Schritt-für-Schritt-Anleitung

**1. Startseite**
1. Anwendung wie in der [README](../../README.md) beschrieben starten (`flask init-db`, danach `flask run`) und http://127.0.0.1:5000 öffnen.
2. Die Startseite zeigt bereits alle aktiven Stellen an. Um dieses Feature zu testen, ist kein Login nötig.

**2. Filtern**
3. Auf "Filtern nach..." klicken. Im sich links öffnenden Fenster die entsprechenden Filter, nach denen man aussortieren möchte, anwählen - gerne auch in Kombination.
4. Mit "Filter zurücksetzen" werden wieder alle Stellen angezeigt. Bei keinen Treffern erscheint "Keine Stellen gefunden.".

**3. Suchen**
5. In der Navigationsleiste einen Begriff eingeben (z. B. "Marketing") und auf "Suchen" klicken. Es erscheinen nur Stellen, die den Begriff im Titel, in der Beschreibung oder im Ort enthalten.
6. Danach erneut filtern. Der Suchbegriff bleibt erhalten, Suche und Filter wirken zusammen.

**4. Detailseite**
7. Auf einen Stellentitel klicken. Die Detailseite `/stellen/<id>` zeigt Eckdaten, Beschreibung, Anforderungen, den externen Link und einen Block zum Unternehmen.
8. Als Studierende/r eingeloggt (z. B. max@stud.hwr-berlin.de / test1234) erscheint der Button "Bewerben". Ab hier geht es mit dem Feature von Mert weiter.

**5. Archivierte Stellen**
9. Als Unternehmen einloggen (z. B. kontakt@muster-gmbh.de / test1234), unter "Profil" auf "Meine Anzeigen" klicken und eine Stelle archivieren (Feature von Yasin).
10. Ausloggen und die Startseite öffnen. Die archivierte Stelle ist verschwunden, ihre Detailseite liefert 404.

**6. REST-API**
11. Im Browser `/api/stellen/` aufrufen. Alle aktiven Stellen kommen als JSON.
12. `/api/stellen/?location=Berlin&employment_type=Pflichtpraktikum` aufrufen. Es gelten dieselben Filter wie auf der Startseite, ebenso die Suche mit `?q=Marketing`.
13. `/api/stellen/1` liefert eine einzelne Stelle, `/api/stellen/999` liefert `{"fehler": "Stelle nicht gefunden"}` mit Status 404.


| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Erstellung des Blueprints `stellen` und Anzeige der Stellen auf der Startseite per Jinja-Schleife | [95e4e3a](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/95e4e3a), [PR #9](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/9) | [Flask-Dokumentation, Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/), [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), AI Directory |
| Implementierung der Detailseite einer Stelle mit `abort(404)` | [982b29f](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/982b29f), [PR #9](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/9) | [Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [Flask Variable Rules](https://flask.palletsprojects.com/en/stable/quickstart/#variable-rules), AI Directory |
| Implementierung der JSON-API für die Liste und für einzelne Stellen, JSON-Fehler mit Status 404 | [d871fb8](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/d871fb8), [5a191cb](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/5a191cb), [PR #13](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/13) | [REST APIs](https://hwrberlin.github.io/fswd/api.html), [Flask jsonify](https://flask.palletsprojects.com/en/stable/api/#flask.json.jsonify), AI Directory |
| Anbindung an die Datenbank, Feld für den Ort, Beispieldaten und Test-Logins über `init-db` | [0e5bf38](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/0e5bf38), [PR #15](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/15) | [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), AI Directory |
| Detailseite und API lesen aus der Datenbank, `to_dict()` für die JSON-Ausgabe | [ec9c044](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/ec9c044), [55e1502](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/55e1502) | [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [REST APIs](https://hwrberlin.github.io/fswd/api.html), AI Directory |
| Ortsfilter, Optionen als Nachweis auf eigenem Branch, Merge nach Umbenennung `ort` zu `location` | [849db9b](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/849db9b), [c681d55](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/c681d55), [e05f427](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/e05f427), [PR #21](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/21) | [SQLAlchemy WHERE](https://docs.sqlalchemy.org/en/20/tutorial/data_select.html#the-where-clause), Eigene Designentscheidung ([DD-05](../design-decisions/dd-06.md)), AI Directory |
| Filterformular auf der Startseite (GET-Formular, Auswahl bleibt erhalten, Zurücksetzen) | [1a8b08e](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/1a8b08e), [PR #22](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/22) | [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [MDN dialog](https://developer.mozilla.org/de/docs/Web/HTML/Element/dialog), AI Directory |
| Nur aktive Stellen auf Startseite, Detailseite und API | [7d27720](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7d27720), Issue [#28](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/28) | Eigene Designentscheidung von Yasin ([DD-04](../design-decisions/dd-04.md)), [Flask abort](https://flask.palletsprojects.com/en/stable/api/#flask.abort), AI Directory |
| Detailseite und Karten mit allen Angaben und Unternehmensinfos | [a900343](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/a900343), Issue [#27](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/27) | [Jinja Templates](https://jinja.palletsprojects.com/en/stable/templates/), AI Directory |
| Kombinierbare Filter nach Ort, Art der Anstellung und Studiengang für Startseite und API, direkt in der Datenbankabfrage | [5fedc1b](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/5fedc1b), Issue [#29](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/29) | [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Werkzeug MultiDict.getlist](https://werkzeug.palletsprojects.com/en/stable/datastructures/), Eigene Designentscheidung ([DD-06](../design-decisions/dd-07.md)), AI Directory |
| Anbindung des Suchfelds an die Filter, Suche auch über die API | [COMMIT] | [SQLAlchemy contains](https://docs.sqlalchemy.org/en/20/core/sqlelement.html#sqlalchemy.sql.expression.ColumnOperators.contains), [SQLAlchemy or_](https://docs.sqlalchemy.org/en/20/core/sqlelement.html#sqlalchemy.sql.expression.or_), AI Directory |

---

## Portfolio Ownership

In unserem 4-Personen-Team war ich für Portfolio **A** zuständig.
Dieses umfasst die Bereiche Discovery Process und API.

| **Portfolio Task** | **Explanation** | **Proof** |
| --- | --- | --- |
| **Discovery Process** | | |
| Plan discovery activities | Ablauf der Discovery festgehalten: Value Proposition Canvas, Mailanfrage an die Praxisberatung FB1, interne Tests und zwei Nutzertests. Für jeden Schritt festgehalten, welche Frage er beantworten soll und wer beteiligt war. | [Design Challenge](../product-discovery/01-design-challenge.md), [Tests](../product-discovery/04-tests.md), [COMMIT] |
| Maintain discovery evidence | Rohmaterial (Canvas, Mailwechsel, Testnotizen, Auszüge aus dem Teamchat, Issues) gesammelt, wörtlich abgeschrieben und auf jeder Seite Belege von Annahmen getrennt. Nutzertest 1 am 14.12.2026 selbst durchgeführt und protokolliert. | [Product Discovery](../product-discovery/README.md), [Notizen Nutzertest 1](../product-discovery/04-tests.md#test-4-nutzertest-1-happy-path-14122026), Issues [#33](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/33) bis [#42](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/42) |
| Identify discovery gaps | Auf jeder Seite unbelegte Aussagen, schwache Belege und offene Fragen benannt. | Abschnitte "Lücken" in [Users + Problems](../product-discovery/02-users-problems.md), [Solution Elements](../product-discovery/03-solution-elements.md) und [Tests](../product-discovery/04-tests.md) |
| Value Proposition und Happy Paths | Value Proposition ausgearbeitet, Happy Paths visualisiert und die UI-Scribbles nach dem Feedback zum Assignment eingebunden. | [2146e13](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/2146e13), [211893a](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/211893a), [d717f3b](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/d717f3b), [ae80ef7](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/ae80ef7), [7d8cf75](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7d8cf75) |
| **API** | | |
| Define the API purpose | Die API stellt die aktiven Praktikumsstellen lesend für andere Anwendungen bereit, z. B. damit Hochschulseiten aktuelle Stellen einbinden können. Personenbezogene Daten gibt sie nicht aus. | [d871fb8](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/d871fb8), [REST-API in der README](../../README.md#rest-api) |
| Integrate API behavior | Einheitliche Pfade mit `/api/` und Nomen im Plural, dieselbe JSON-Darstellung über `to_dict()`, Status 200 bzw. 404 mit einheitlichem JSON-Fehler. Da die API nur öffentliche, aktive Stellen liest, ist keine Authentifizierung nötig. Startseite und API nutzen dieselbe Funktion `stellen_filtern`, also dieselben Regeln (nur aktive Stellen, gleiche Filter, gleiche Suche). | [5a191cb](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/5a191cb), [55e1502](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/55e1502), [7d27720](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7d27720), [5fedc1b](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/5fedc1b) |
| Verify API readiness | Erfolgs- und Fehlerbeispiele in der README dokumentiert und vor der Abgabe auf dem aktuellen Stand geprüft. | [REST-API in der README](../../README.md#rest-api), [7fde856](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7fde856) |
| **Team-Technik** | | |
| Repository-Struktur und Abhängigkeiten | Projekt- und Doku-Struktur sowie Contributor-Seiten angelegt, `.gitignore` und `requirements.txt` gepflegt. | [6b61fa6](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/6b61fa6), [fe7121d](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/fe7121d), [7405e82](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7405e82), [f1d32c5](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/f1d32c5), [e23524f](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/e23524f) |

---

## Design Decisions that I led

- [00: Nicht-Implementierung der hochschulseitigen Prüfung der Angebote direkt auf der Plattform](../design-decisions/dd-00.md)
- [05: Ortsfilter in Python statt als DB-Abfrage](../design-decisions/dd-06.md) (obsolete, erneuert durch DD-06)
- [06: Kombinierbare Filter in der Datenbankabfrage statt in Python](../design-decisions/dd-07.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

Die Prompt-Nummern (P-...) verweisen auf mein Prompt-Protokoll, das ich auf Anfrage vorlege.

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01 | Claude (Chat), https://claude.ai | Einarbeitung: Kursunterlagen, Bewertungslogik, Regeln, Termine und Repo-Stand zusammengefasst. FB1-KI-Regelung gesucht und Protokoll danach aufgebaut. Hinweis zur Rework-Abgabe | Keine im Repo. Private Notizen | **09.11.2026:** P-01 bis P-04. Nur Zusammenfassungen und ein Ratschlag. |
| 02 | Claude (Chat), https://claude.ai | Projektplanung: Arbeitspakete, Kandidaten für Design Decisions, Kanban, Entscheidungstabelle, Timeline, Meeting-Agenda. In Notion strukturiert und auf eine kopierbare Seite verdichtet | Keine im Repo. Notion-Seiten des Teams | **09.11.2026:** P-05 bis P-10, P-12. Entscheidungen bewusst offen gelassen, getroffen im Team-Kickoff am 16.11. |
| 03 | Claude (Chat), https://claude.ai | Verständnisfragen zu Regeln und Anforderungen: JSON erlaubt, Portfolios und Querschnittsthemen, Entscheidungen E-02 und E-04, Work Diary, Abgleich README und DD-00, ob eine API Pflicht ist, Erwartung des Profs an die API, Zalando-Guide | Keine direkt. Grundlage für spätere Entscheidungen | **09.11. bis 08.12.2026:** P-11, P-035 bis P-040, P-087, P-091, P-093, P-094, P-111. Nur Antworten im Chat. |
| 04 | Claude (Chat), https://claude.ai | Wochenpakete pro Person aus den Kickoff-Ergebnissen vom 16.11. | Keine im Repo. Notion-Seiten der Teammitglieder | **16.11.2026:** P-13. Nur Übersetzung der Team-Entscheidungen in Aufgaben. |
| 05 | Claude (Chat), https://claude.ai | Einstieg in die Umsetzung: Klonen, eigenen Feature-Branch anlegen, Überblick über Repo-Stand, Abhängigkeiten und Abgrenzung zu den anderen Features | Branch `feature/v3-stellen-finden` (von mir angelegt) | **02.12.2026:** P-042 bis P-047. Ab P-043 ausdrücklich nur Chat, kein Arbeiten im Repo. |
| 06 | Claude (Chat), https://claude.ai | Repo aufräumen: `.gitignore` ergänzen, Cache-Dateien aus Git nehmen, Pull Request selbst mergen | `.gitignore` Z. 2 bis 4, Commit `f1d32c5`, PR #3 (`cleanup`) | **02.12.2026:** P-048 bis P-056. Branch-Name und Commit-Message von mir. |
| 07 | Claude (Chat), https://claude.ai | Entwicklungsumgebung: venv, PowerShell-Ausführungsrichtlinie, Windows-App-Steuerung, Flask starten, Vorschau im Browser, später venv mit Python 3.13 auf dem Mac | Kein Code. Indirekt `README.md` (Voraussetzung Python 3.10, Commit `7fde856`) | **02. bis 09.12.2026:** P-058 bis P-062, P-068, P-080 bis P-082, P-148 bis P-154. Nur Befehle und Erklärungen. |
| 08 | Claude (Chat), https://claude.ai | Git-Workflow: Merge-Konflikte lösen (Cache-Dateien auf Kseniias Branch, `prafi.sqlite`), `main` in den Feature-Branch holen, vim, Pager, Branches löschen, "Merge remote-tracking branch" | Merge-Commits `d0f5ee8`, `90c458e` (auf `feature/v1-auth`, PR #5), `cdd47fa` (PR #9), `b189dc6` (PR #15) | **04. bis 11.12.2026:** P-063 bis P-067, P-098, P-099, P-103, P-105, P-138, P-140 bis P-145, P-193, P-194. Konflikte von mir gelöst. |
| 09 | Claude (Chat), https://claude.ai | Fehlende Pakete in `requirements.txt` finden und eintragen (`pip freeze`, UTF-16-Problem in PowerShell) | `requirements.txt` Z. 6, 8, 17 (Commit `e23524f`, PR #6). Z. 3, 4, 9 (Commit `0e5bf38`) | **04. bis 09.12.2026:** P-069, P-071 bis P-075, P-136. |
| 10 | Claude (Chat), https://claude.ai | V3 Startseite: Template `index.html` Block für Block erklärt, Blueprint `stellen.py` mit Testdaten, Blueprint in `app.py` registrieren, Stellen-Karten per Jinja-Schleife | `stellen.py` Z. 4, 23, 24. `app.py` Z. 28, 31. `auth.py` Z. 77. `index.html` Z. 43, 56 bis 58. Commit `95e4e3a`, PR #9 | **02. bis 04.12.2026:** P-057, P-076, P-078, P-079. Testdaten später durch die DB ersetzt (Eintrag 17, 19). |
| 11 | Claude (Chat), https://claude.ai | Aufgabenübersicht V3 und Portfolio A, Abgrenzung zu den anderen, Lernliste zum Nacharbeiten, offene Punkte | Keine im Repo. Lernlisten im Projektordner | **04. bis 09.12.2026:** P-070, P-077, P-083 bis P-085, P-095, P-096, P-106, P-117, P-163. |
| 12 | Claude (Chat), https://claude.ai | V3 Detailseite einer Stelle: Route mit `<int:stelle_id>`, `abort(404)`, neues Template | `stellen.py` Z. 33, 34, 37, 38 (`detail`). `stelle_detail.html` Z. 1 bis 4, 44, 45. Commit `982b29f`, PR #9 | **04. bis 06.12.2026:** P-086, P-088, P-089. |
| 13 | Claude (Chat), https://claude.ai | V3 Ortsfilter (GET, `request.args.getlist`, Hilfsfunktion) und JSON-API für die Liste. Optionen für die API-DD erklärt, ich habe Option A gewählt | `stellen.py` Z. 1, 40, 41 (`api_stellen`). Commit `d871fb8`, PR #13 | **06. bis 08.12.2026:** P-090, P-107 bis P-116, P-118, P-119. Filterschleife später ersetzt (Eintrag 19, 24). |
| 14 | Claude (Chat), https://claude.ai | API für eine einzelne Stelle mit 404 als JSON. Text für die PR-Beschreibung | `stellen.py` Z. 45, 46, 49 (`api_stelle`). Commit `5a191cb`, PR #13 | **08.12.2026:** P-118 bis P-121. |
| 15 | Claude (Chat), https://claude.ai | Erklärung eines Sonderzeichens (Mittelpunkt) in einem Template, Ersatz durch Komma | `index.html` Z. 47, `stelle_detail.html` Z. 6. Commit `0e5bf38` | **08.12.2026:** P-100, P-101, P-104. Die Regel kam von mir. |
| 16 | Claude (Chat), https://claude.ai | Vorlesungsfolien zusammengefasst und eigenen Code gegen die neuen Vorgaben geprüft | Keine direkte Änderung. Vorschläge teils nicht übernommen (404-Seite, Route /stellen/) | **07. bis 08.12.2026:** P-16 bis P-18, P-092, P-097, P-102. |
| 17 | Claude (Chat), https://claude.ai | Datenbank: Feld für den Ort in `JobPosts`, Beispieldaten mit `insert_sample()`, CLI-Befehl `init-db`, Test-Logins für Unternehmen und Studierende, `email-validator` | `db.py` Z. 4, 125 bis 167. `app.py` Z. 2, 16. `requirements.txt` Z. 3, 4, 9. Commit `0e5bf38`, PR #15 | **08. bis 09.12.2026:** P-122 bis P-137, P-139. Feldname `ort` von mir gewählt, später von Yasin in `location` umbenannt. |
| 18 | Claude (Chat), https://claude.ai | Detailseite und API-Einzelstelle lesen aus der DB, `to_dict()` für JSON, Kommentare im Stil von Kseniia | `stellen.py` Z. 2, 35, 44, 47, 50. `db.py` Z. 90 bis 98. `stelle_detail.html` Z. 5. Commits `ec9c044`, `55e1502` | **09.12.2026:** P-146, P-147, P-155 bis P-161. Kommentartext von mir gekürzt. |
| 19 | Claude (Chat), https://claude.ai | Design Decision Ortsfilter: Option 1 (Filter in Python) umgesetzt, Option 2 (Filter in der DB-Abfrage) als Nachweis auf eigenem Branch | Commit `849db9b` (Option 1, Testliste entfernt). Branch `dd/Ortsfilter_in_DB_statt_Python`, Commit `c681d55`. `index.html` Z. 46 | **09. bis 11.12.2026:** P-162, P-164 bis P-173. Entscheidung für Option 1 und die Begründung "ease of use" von mir (P-167). |
| 20 | Claude (Chat), https://claude.ai | Merge-Konflikte nach Yasins Umbenennung `ort` zu `location` lösen, PR-Beschreibung | `db.py` Z. 96, `index.html` Z. 47, `stelle_detail.html` Z. 6. Commit `e05f427`, PR #21 | **11.12.2026:** P-176 bis P-188. |
| 21 | Claude (Chat), https://claude.ai | Filterformular auf der Startseite (GET-Formular mit Checkbox je Ort aus der DB, Auswahl bleibt erhalten, Zurücksetzen). WTForms-Variante als Alternative erklärt | `index.html` Z. 12, 14, 16, 36, 38, 39. Commit `1a8b08e`, PR #22 (`feature/v3-filterbuttons`) | **11.12.2026:** P-174, P-175, P-189 bis P-192, P-195, P-196. WTForms-Variante nicht übernommen. |
| 22 | Claude (Chat), https://claude.ai | Issue: archivierte Stellen erscheinen auf der Startseite. Issue-Text und Code | `stellen.py` Z. 36 (`detail`), Z. 48 (`api_stelle`). Commit `7d27720`. Z. 7 (Commit `5fedc1b`) | **12.12.2026:** P-20, P-22, P-23. Commit-Message von mir. |
| 23 | Claude (Chat), https://claude.ai | Issue: fehlende Angaben (Gehalt, Dauer, Art, Studiengang) und Unternehmensinfos auf Detailseite und Karten | `index.html` Z. 48 bis 53. `stelle_detail.html` Z. 7 bis 40. Commit `a900343` | **12.12.2026:** P-20, P-22. |
| 24 | Claude (Chat), https://claude.ai | Issue: kombinierbare Filter nach Ort, Art der Anstellung und Studiengang auf Startseite und API, Filter direkt in der DB-Abfrage. Erklärung UND/ODER. Fehlersuche in meiner Datei | `stellen.py` Z. 6 bis 21 (`stellen_filtern`, `filter_aus_anfrage`), Z. 25 bis 31 (`index`), Z. 42 (`api_stellen`). `index.html` Z. 13, 17 bis 34. Commit `5fedc1b` | **12. bis 13.12.2026:** P-21, P-22, P-24, P-25. Seed-Befehl für Testdaten nicht übernommen. Grundlage für DD-06. |
| 25 | Claude (Chat), https://claude.ai | Work Diary: Entwurf bis 04.12., Vorlage fürs Team, Einträge 06.12. bis 13.12. | Noch nicht im Repo | **04. bis 13.12.2026:** P-14, P-15, P-30. Bei Übernahme hier Datei nachtragen und im Diary kennzeichnen. |
| 26 | Claude (Chat), https://claude.ai | Vorbereitung Peer Review am 14.12.: Erklärdokument zum ganzen Code mit Quellen und Fragenkatalog. Fragen zu Anforderungen, KI-Einordnung, Jinja-Syntax (`{%-`, `is not none`) | Keine Code-Änderung. Lernmaterial | **13.12.2026:** P-26 bis P-29. |
| 27 | Claude (Chat), https://claude.ai | Entwürfe für die Abgabe: README (Installation, Testzugänge, Happy Path, REST-API), ER-Diagramm, DD-05 und DD-06, Contributor-Seite, Liste kleiner Korrekturen, Stand Portfolio A | `README.md` Abschnitte Installation, Testzugänge, Happy Path, REST-API (Commit `7fde856`). [DD-05](../design-decisions/dd-06.md), [DD-06](../design-decisions/dd-07.md) | **13. bis 14.12.2026:** P-30, P-32 bis P-34. Happy Path in der README von mir angepasst. |
| 28 | Claude (Chat), https://claude.ai | Dieses KI-Verzeichnis und das Prompt-Protokoll gepflegt und ausgegeben, auch als Vorlage für eine Kommilitonin | Diese Tabelle | **23.11. bis 14.12.2026:** P-17, P-31, P-041, P-197. |
| 29 | Claude (Chat), https://claude.ai | Product Discovery: Material aus Teamchat, Mailwechsel, Canvas, Nutzertest und Issues sortiert, Belege von Annahmen getrennt, Lücken benannt, Entwürfe für die vier Seiten | [Product Discovery](../product-discovery/README.md): `01` bis `04` und `material/` | **14. bis 15.12.2026:** P-198 bis P-200. Testdurchführung, Notizen und Issues von mir. Personas in 02 von Kseniia. |
| 30 | Claude (Chat), https://claude.ai | Suchfeld in der Navigationsleiste an die Filter angebunden (Suche in Titel, Beschreibung und Ort, kombinierbar mit den Filtern, auch über die API mit `?q=`). Erklärung, welche Teile aus der Vorlesung stammen und wo die Groß- und Kleinschreibung bei Umlauten an Grenzen stößt | `stellen.py` Z. 8, 16 bis 21 (`stellen_filtern`), Z. 28 (`filter_aus_anfrage`). `base.html` Z. 54 bis 59. `index.html` Z. 13 | **14.12.2026:** P-201 bis P-203. Idee und Suchlogik (Teilstring in Titel, Beschreibung oder Ort) von mir vorgegeben. |
| 31 | Claude (Chat), https://claude.ai | Formulierung und Struktur dieser Contributor-Seite nach dem Vorbild der Seiten im Team, Zusammenstellung der Nachweise | Diese Seite | **15.12.2026:** P-204. Inhalte, Commits und Zuordnung von mir geprüft. |

## weitere Quellen

Neben den Kursseiten habe ich vor allem die offiziellen Dokumentationen genutzt (Liste s. u.). Die KI habe ich unterstützend dazu eingesetzt. Die Quellen sind außerdem im Code an den Stellen verlinkt, an denen ich sie verwendet habe.

+ **Kursseiten:** [Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) ; [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) ; [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) ; [REST APIs](https://hwrberlin.github.io/fswd/api.html)
+ **Flask Blueprints:** https://flask.palletsprojects.com/en/stable/blueprints/
+ **Routen mit Variablen und abort:** https://flask.palletsprojects.com/en/stable/quickstart/#variable-rules ; https://flask.palletsprojects.com/en/stable/api/#flask.abort
+ **JSON-Ausgabe:** https://flask.palletsprojects.com/en/stable/api/#flask.json.jsonify
+ **Mehrere Werte aus dem Query-String:** https://werkzeug.palletsprojects.com/en/stable/datastructures/
+ **Filtern in der Datenbankabfrage:** https://docs.sqlalchemy.org/en/20/tutorial/data_select.html#the-where-clause
+ **Suche mit contains und or_:** https://docs.sqlalchemy.org/en/20/core/sqlelement.html#sqlalchemy.sql.expression.ColumnOperators.contains ; https://docs.sqlalchemy.org/en/20/core/sqlelement.html#sqlalchemy.sql.expression.or_
+ **Jinja-Templates:** https://jinja.palletsprojects.com/en/stable/templates/
+ **Filter-Drawer (dialog):** https://developer.mozilla.org/de/docs/Web/HTML/Element/dialog
+ **API-Gestaltung (Empfehlung des Profs):** https://opensource.zalando.com/restful-api-guidelines/
