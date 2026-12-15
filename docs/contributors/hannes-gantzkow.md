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

Die eingesetzten Filter lassen sich auch kombinieren: Innerhalb einer Filtergruppe gilt ein logisches ODER (z. B. Berlin oder Hamburg), zwischen den Filtergruppen gilt ein logisches UND (z. B. Berlin oder Hamburg und Pflichtpraktikum). Gefiltert wird direkt in der Datenbankabfrage (siehe [DD-07](../design-decisions/dd-07.md)). Archivierte Stellen (siehe [DD-04](../design-decisions/dd-04.md)) habe ich bewusst aus der Anzeige auf der Stellenseite ausgenommen.

Außerdem habe ich die REST-API für unsere App umgesetzt. Sie liefert dieselben Stellen mit denselben Filtern als JSON. So arbeiten Startseite und API nach derselben Logik. Sinnvoll sind diese API-Daten, wenn ander Anwendungen diese auswerten wollen, wie zum Beispiel die Praxisberatung, um die Stellen auf der Hochschulseite oder im Intranet einbinden zu können. 

### Schritt-für-Schritt-Anleitung

**1. Startseite**
1. Anwendung wie in der [README](../../README.md) beschrieben starten (`flask run`) und http://127.0.0.1:5000 öffnen.
2. Die Startseite zeigt bereits alle aktiven Stellen an. Um dieses Feature zu testen, ist kein Login nötig.

**2. Filtern**
1. Auf "Filtern nach..." klicken. Im sich links öffnenden Fenster die entsprechenden Filter, nach denen man aussortieren möchte, anwählen - gerne auch in Kombination.
2. Mit "Filter zurücksetzen" werden wieder alle Stellen angezeigt. Bei keinen Treffern erscheint "Keine Stellen gefunden.".

**3. Suchen**
1. In der Suchleistte nach einem Begriff suchen, etwa "Marketing" und dann auf "Suchen" klicken. Es erscheinen nur noch die Stellen, bei denen der gesuchte Begriff in Titel, der Beschreibung oder im Ort enthalten sind.
1. Danach das Filtern nochmal probieren. Der Suchbegriff bleibt erhalten, die Filterung wirkt dann auf die per Suche gefilterten Stellen.

**4. Detailseite**
1. Auf einen Stellentitel klicken. Die Detailseite `/stellen/<id>` zeigt Details zu dem angeklickten Stellenangebot.
2. Wenn man als Studierender eingeloggt ist (z. B. als Mail: max@stud.hwr-berlin.de / PW: test1234) erscheint ein Bewerbungsbutton. Hier folgt der Bewerbungsprozess, der von [Mert](mert-karadag.md) erstellt wurde.

**5. Archivierte Stellen**
1. Als Unternehmen einloggen (z. B. Mail: kontakt@muster-gmbh.de / PW: test1234), unter "Profil" --> "Meine Anzeigen" klicken und eine Stelle archivieren (Feature von [Yasin](yasin-bektas.md)).
2. Ausloggen und die Startseite öffnen. Die archivierte Stelle ist verschwunden, wenn man die URL der Detailseite öffnet, wird ein 404 geliefert.

**6. REST-API**
1. Im Browser `/api/stellen/` aufrufen. Alle aktiven Stellen kommen als JSON.
2. `/api/stellen/?location=Berlin&employment_type=Pflichtpraktikum` aufrufen. Man kann dieselben Filter wie auf der Startseite setzen. Auch die Suche mit `?q=Marketing` funktioniert.
3. `/api/stellen/1` liefert eine einzelne Stelle mit der ID 1, `/api/stellen/999` liefert `{"fehler": "Stelle nicht gefunden"}` mit Status 404, wenn keine Stelle mit der entsprechenden ID angelegt wurde. Das dürfte in unserer DB nicht der Fall sein


| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Erstellung des Blueprints `stellen` und Anzeige der Stellen auf der Startseite per Jinja-Schleife | [95e4e3a](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/95e4e3a), [PR #9](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/9) | [Flask-Dokumentation, Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/), [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), AI Directory 10 |
| Implementierung der Detailseite einer Stelle mit `abort(404)` | [982b29f](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/982b29f), [PR #9](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/9) | [Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [Flask Variable Rules](https://flask.palletsprojects.com/en/stable/quickstart/#variable-rules), AI Directory 12 |
| Implementierung der JSON-API für die Liste und für einzelne Stellen, JSON-Fehler mit Status 404 | [d871fb8](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/d871fb8), [5a191cb](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/5a191cb), [PR #13](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/13) | [REST APIs](https://hwrberlin.github.io/fswd/api.html), [Flask jsonify](https://flask.palletsprojects.com/en/stable/api/#flask.json.jsonify), AI Directory 13, 14 |
| Anbindung an die Datenbank, Feld für den Ort, Beispieldaten und Test-Logins über `init-db` | [0e5bf38](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/0e5bf38), [PR #15](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/15) | [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), AI Directory 16 |
| Detailseite und API lesen aus der Datenbank, `to_dict()` für die JSON-Ausgabe | [ec9c044](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/ec9c044), [55e1502](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/55e1502) | [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [REST APIs](https://hwrberlin.github.io/fswd/api.html), AI Directory 17 |
| Ortsfilter, Optionen als Nachweis auf eigenem Branch, Merge nach Umbenennung `ort` zu `location` | [849db9b](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/849db9b), [c681d55](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/c681d55), [e05f427](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/e05f427), [PR #21](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/21) | [SQLAlchemy WHERE](https://docs.sqlalchemy.org/en/20/tutorial/data_select.html#the-where-clause), Eigene Designentscheidung ([DD-06](../design-decisions/dd-06.md)), AI Directory 18, 19 |
| Filterformular auf der Startseite (GET-Formular, Auswahl bleibt erhalten, Zurücksetzen) | [1a8b08e](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/1a8b08e), [PR #22](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/22) | [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [MDN dialog](https://developer.mozilla.org/de/docs/Web/HTML/Element/dialog), AI Directory 20 |
| Nur aktive Stellen auf Startseite, Detailseite und API | [7d27720](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7d27720), Issue [#28](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/28) | Eigene Designentscheidung von Yasin ([DD-04](../design-decisions/dd-04.md)), [Flask abort](https://flask.palletsprojects.com/en/stable/api/#flask.abort), AI Directory 21 |
| Detailseite und Karten mit allen Angaben und Unternehmensinfos | [a900343](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/a900343), Issue [#27](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/27) | [Jinja Templates](https://jinja.palletsprojects.com/en/stable/templates/), AI Directory 22 |
| Kombinierbare Filter nach Ort, Art der Anstellung und Studiengang für Startseite und API, direkt in der Datenbankabfrage | [5fedc1b](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/5fedc1b), Issue [#29](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/29) | [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Werkzeug MultiDict.getlist](https://werkzeug.palletsprojects.com/en/stable/datastructures/), Eigene Designentscheidung ([DD-07](../design-decisions/dd-07.md)), AI Directory 23 |
| Anbindung des Suchfelds an die Filter, Suche auch über die API | [4390055](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/4390055) | [SQLAlchemy contains](https://docs.sqlalchemy.org/en/20/core/sqlelement.html#sqlalchemy.sql.expression.ColumnOperators.contains), [SQLAlchemy or_](https://docs.sqlalchemy.org/en/20/core/sqlelement.html#sqlalchemy.sql.expression.or_), AI Directory 28 |

---

## Portfolio Ownership

In unserem 4-Personen-Team war ich für Portfolio **A** zuständig.
Dieses umfasst die Bereiche Discovery Process und API.

| **Portfolio Task** | **Explanation** | **Proof** |
| --- | --- | --- |
| **Discovery Process** | | |
| Plan discovery activities | Planung und Durchführung von Usertests, Auflistung von daraus resultierenden Issues | [Tests](../product-discovery/04-tests.md) |
| Maintain discovery evidence | Rohmaterial (Canvas, Mailwechsel, Testnotizen, Auszüge aus dem Teamchat, Issues) gesammelt, wesentliches in der Testseite aufgelistet. Usertest am 14.12.2026 selbst durchgeführt und protokolliert. | [Product Discovery](../product-discovery/README.md), [Notizen Nutzertest 1](../product-discovery/04-tests.md#test-4-nutzertest-1-happy-path-14122026), Issues [#33](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/33) bis [#42](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/42) |
| Identify discovery gaps | Die Projektdokumentation nach schwachen Argumenten, Annahmen und Lücken durchsucht und diese benannt. | Abschnitte "Lücken" in [Users + Problems](../product-discovery/02-users-problems.md), [Solution Elements](../product-discovery/03-solution-elements.md) und [Tests](../product-discovery/04-tests.md) |
| **API** | | |
| Define the API purpose | Die API stellt die aktiven Praktikumsstellen lesend für andere Anwendungen bereit. Damit können diese Daten für andere Zwecke verwendet werden, etwa um diese auf der Hochschulseite oder dem Intranet automatisiert bereitzustellen. Es werden keine Daten von Studierenden ausgegeben. | [d871fb8](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/d871fb8), [REST-API in der README](../../README.md#rest-api) |
| Integrate API behavior | Einheitliche Pfade mit `/api/` und Nomen im Plural, dieselbe JSON-Darstellung über `to_dict()`, Status 200 bzw. 404 mit einheitlichem JSON-Fehler. Da die API nur öffentliche, aktive Stellen liest, ist keine Authentifizierung nötig. Gleiche Logik für API-Filterung wie für Filterung in der Anwendung benutzt. | [5a191cb](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/5a191cb), [55e1502](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/55e1502), [7d27720](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7d27720), [5fedc1b](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/5fedc1b) |
| Verify API readiness | Funktion der API und auch das Auftreten von Fehlern getestet. | [REST-API in der README](../../README.md#rest-api), [7fde856](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7fde856) |
| **Team-Technik** | | |
| Repository-Struktur und Abhängigkeiten | Projekt- und Doku-Struktur sowie Contributor-Seiten angelegt, `.gitignore` und `requirements.txt` gepflegt. | [6b61fa6](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/6b61fa6), [fe7121d](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/fe7121d), [7405e82](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7405e82), [f1d32c5](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/f1d32c5), [e23524f](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/e23524f) |

---

## Design Decisions that I led

- [00: Nicht-Implementierung der hochschulseitigen Prüfung der Angebote direkt auf der Plattform](../design-decisions/dd-00.md)
- [06: Ortsfilter in Python statt als DB-Abfrage](../design-decisions/dd-06.md) (obsolete, erneuert durch DD-06)
- [07: Kombinierbare Filter in der Datenbankabfrage statt in Python](../design-decisions/dd-07.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01 | Claude (Chat), https://claude.ai | Einarbeitung und Zusammenfassunng der Kursunterlagen (Bewertungslogik, Regeln, Termine) | Keine im Repo. Private Notizen | **09.11.2026:** Bereitstellung der Kursunterlagen mit der Bitte um einen Überblick über Anforderungen, Bewertungslogik, Regeln und Termine. Zusammenfassungen mit den Originalunterlagen abgeglichen. |
| 02 | Claude (Chat), https://claude.ai | Vorbereitung des Kick-Off-Meetings: Vorschläge zur Aufteilung der Features, mögliche Timeline, Entwurf einer Meeting-Agenda | Keine im Repo. Private Notizen | **09.11.2026:** Fragen zur sinnvollen Aufteilung der Arbeitspakete im Team. Vorschläge als Diskussionsgrundlage genutzt. Entschidungen wurden getroffen im Team-Kickoff am 16.11. |
| 03 | Claude (Chat), https://claude.ai | Verständnisfragen zu Regeln und Anforderungen (JSON erlaubt, Portfolios, Entscheidungen aus dem Kickoff, Work Diary, ob eine API Pflicht ist) | Keine im Repo. Grundlage für spätere Entscheidungen | **09.11. bis 08.12.2026:** Einzelne Rückfragen, zum Beispiel „Noch eine kurze Nachfrage: Ist das Erstellen einer API überhaupt Vorgabe?“. Antworten mit den Kursunterlagen abgeglichen. |
| 04 | Claude (Chat), https://claude.ai | Arbeitspakete pro Person für die erste Woche nach dem Kickoff | Keine im Repo. Notion-Seiten der Teammitglieder | **16.11.2026:** Bereitstellung der Kickoff-Ergebnisse mit „Mein Wunsch ist, dass du das jetzt für die nächste Woche in Arbeitspakete schnürst, die ich den Teamkollegen in ihre Notionboards kopieren kann“. Inhalte entsprechen den Beschlüssen aus dem Kickoff, Übertrag nach Notion selbst. |
| 05 | Claude (Chat), https://claude.ai | Einordnung des bisherigen Stands im Repo vor dem Einstieg in die Umsetzung | Feature-Branch für V3 (von mir angelegt) | **02.12.2026:** Händische Bereitstellung des aktuellen Branches mit den eigenen vertikalen Features und dem Portfolio. Rückfragen zum bestehenden Code geklärt, keine Arbeiten im Repo. |
| 06 | Claude (Chat), https://claude.ai | Aufräumen des Repos: Cache-Dateien aus Git nehmen, `.gitignore` ergänzen, Ablauf für einen Pull Request | `.gitignore`, PR `cleanup` | **02.12.2026:** „Lass uns mal mit dem aufräumen anfangen. Erkläre mir wirklich kleinschrittig, was ich mache und warum ich es mache, damit ich es verstehe.“ Befehle selbst ausgeführt, Branch-Name und Commit-Message selbst gewählt. |
| 07 | Claude (Chat), https://claude.ai | Grundlagen zur Einrichtung der Entwicklungsumgebung (venv, PowerShell-Ausführungsrichtlinie, Windows-App-Steuerung, Flask starten, später venv mit Python 3.13 auf dem Mac) | Lokale Entwicklungsumgebung, kein Code. Indirekt `README.md` (Voraussetzungen) | **02. bis 09.12.2026**: Bereitstellung der Terminalausgaben mit „Ok, das hat jetzt funktioniert. Mir wird angezeigt, dass es auf auf 127.0.0.1:5000 läuft. Aber da kriege ich eine Not Found - Page“. Erklärungen zu venv, Ausführungsrichtlinie und Flask-Start, später zur venv mit Python 3.13 auf dem Mac. Einrichtung selbst durchgeführt. |
| 08 | Claude (Chat), https://claude.ai | Analyse eines Merge-Konfliktes (Cache-Dateien auf Kseniias Branch, `prafi.sqlite´) und Grundlagen zum Git-Workflow (vim, Pager, wann Branches gelöscht werden können) | Git-Workflow, Merges der Feature-Branches in `main` | **04. bis 11.12.2026:** Bereitstellung der Git-Ausgaben mit „Ich habe den Branch von Kseniia zur Kontrolle bekommen vor der PR. Ich denke, es liegt nur am __pycache__, aber ich kann es im Webdesign nicht beheben. Was muss ich tun?“. Erklärungen zum Lösen der Konflikte, danach Rückfragen zu vim, Pager und dem Löschen von Branches. Konflikte selbst gelöst. |
| 09 | Claude (Chat), https://claude.ai | Analyse fehlender Pakete in `requirements.txt` und eines UTF-16-Problems in PowerShell | Abhängigkeiten (`requirements.txt`) | **04. bis 09.12.2026:** Bereitstellung der Terminalausgaben von `flask run`, `pip freeze` und `git diff`. Geklärt, welche Pakete nicht eingetragen waren. Fehlende Pakete selbst nachgetragen. |
| 10 | Claude (Chat), https://claude.ai | V3 Startseite: Erklärung des Templates `index.html`, Quellen zu Flask-Blueprints, Vorschlag für Stellen-Karten per Jinja-Schleife | Stellen-Blueprint und Startseite (`stellen.py`, `app.py`, `index.html`) | **02. bis 04.12.2026:** Schrittweise Erklärung des Templates mit dem Ziel, den Code selbst zu verstehen. Blueprint und Schleife auf dieser Grundlage gebaut, Quellen im Code verlinkt. Testdaten später durch die DB ersetzt (Eintrag 16, 18). |
| 11 | Claude (Chat), https://claude.ai | Übersicht über meine Aufgaben in V3 und Portfolio A, Abgrenzung zu den anderen Features, Lernliste zum Nacharbeiten | Keine im Repo. Private Notizen | **04. bis 09.12.2026:** Übersichten mit der Aufteilung aus dem Kickoff abgeglichen, Lernliste zum Nacharbeiten genutzt. Reihenfolge der Aufgaben selbst festgelegt. |
| 12 | Claude (Chat), https://claude.ai | V3 Detailseite einer Stelle: Route mit Stellen-ID, `abort(404)` und eigenes Template | Detailseite (`stellen.py`, `stelle_detail.html`, `index.html`) | **04. bis 06.12.2026:** „Lass uns das Filtern mal hinten anstellen. Ich hätte jetzt gerne erstmal die Detailseite gemacht“. Codevorschläge für Route und Template als Grundlage, Prüfung des Codes durchgeführt. Detailseite später auf die DB umgestellt (Eintrag 17). |
| 13 | Claude (Chat), https://claude.ai | V3 Ortsfilter: Quellen und Code-Beispiele für die JSON-API der Stellenliste | JSON-API der Stellenliste (`stellen.py`) | **06. bis 08.12.2026:** „Warum benötigen wir die API und an welchen Stellen?“ Vorschläge mit der Flask-Dokumentation abgeglichen, Fehlerbehandlung für die Ortsfilterung selbst angeregt. Filterschleife später ersetzt (Eintrag 18, 23). |
| 14 | Claude (Chat), https://claude.ai | JSON-API für eine einzelne Stelle mit Fehlermeldung und 404, Text für die PR-Beschreibung | JSON-API der Einzelstelle (`stellen.py`), PR-Beschreibung | **08.12.2026:** Codevorschlag für die Route mit Fehlermeldung, im Browser getestet. |
| 15 | Claude (Chat), https://claude.ai | Zusammenfassung der neuen Vorlesungsfolien und Prüfung meines Codes gegen die Vorgaben | Keine direkte Änderung. Stellen-Blueprint (`stellen.py`) | **07.12.2026:** „Wir haben jetzt neue Vorgaben bekommen, mit neuen Folieninhalten“. Erklärung von API-Code aus der Vorlesung, Vorschläge für Code (Eintrag 17, 23). Eigene 404-Seite und Route /stellen/ bewusst nicht übernommen. |
| 16 | Claude (Chat), https://claude.ai | Konzeption der Beispieldaten (`insert_sample()`), des CLI-Befehls `init-db` und der Test-Logins für Unternehmen und Studierende | Datenbank und App-Konfiguration (`db.py`, `app.py`, `requirements.txt`) | **08. bis 09.12.2026:** Bereitstellung des bestehenden Datenmodells und der Fehlermeldungen beim Initialisieren der DB. Vorschläge für Beispieldaten und Test-Logins. Feld für den Ort selbst angelegt, Kommentare in `insert_sample()` ergänzt. |
| 17 | Claude (Chat), https://claude.ai | Vorschlag, wie Detailseite und API-Einzelstelle aus der DB lesen, `to_dict()` für JSON | Detailseite und JSON-API (`stellen.py`, `db.py`, `stelle_detail.html`) | **09.12.2026:** Bereitstellung des aktuellen Stands nach der Umstellung auf die DB mit „Hier ist der aktuelle Stand. Es lööpt nicht“. Codevorschläge, wie Detailseite und API-Einzelstelle die Stelle aus der DB lesen, danach Rückfragen zu `api_stelle` und `to_dict()`. Kommentare im Stil des Teams, Text gekürzt. |
| 18 | Claude (Chat), https://claude.ai | Bewertung einer Alternative zum Ortsfilter in Python (Filter direkt in der DB-Abfrage) | Ortsfilter (`stellen.py`, `index.html`), Nachweis-Branch für DD-06 | **09. bis 11.12.2026:** Bereitstellung des eigenen Ortsfilters mit „Dann gehe jetzt mit mir den Code schrittweise durch für den DD-Branch. Was muss wo rein?“. Vergleich beider Optionen und Codevorschläge für den Nachweis-Branch. Prüfung des Codes, Entscheidung für Option 1 und die Begründung "ease of use" von mir. |
| 19 | Claude (Chat), https://claude.ai | Analyse der Merge-Konflikte nach Yasins Umbenennung von `ort` in `location`, Text für die PR-Beschreibung | Merge von `main` in meinen Branch (`db.py`, `index.html`, `stelle_detail.html`) | **11.12.2026:** „Aber vorher würde ich gerne den aktuellen Stand auf main mergen. Das wird definitiv einen Konflikt auslösen“. Erklärung, welche Seite je Konflikt zu übernehmen ist. Konflikte selbst gelöst. |
| 20 | Claude (Chat), https://claude.ai | Informationen und Vorschläge für das Filterformular auf der Startseite | Startseite (`index.html`) | **11.12.2026:** Bereitstellung von Code-Vorschlägen, Rückfragen „Aber könnte man das auch über WTForms lösen?“ und nach einer Quelle für die Filterlogik. Gegen die WTForms-Variante entschieden, weil das Formular nur Daten abfragt. |
| 21 | Claude (Chat), https://claude.ai | Issue: archivierte Stellen erscheinen auf der Startseite, Issue-Text und Codevorschlag | Detailseite und JSON-API (`stellen.py`) | **12.12.2026:** Fehler im Teamtest gefunden, Bereitstellung mit „Archivierte Stellen werden angezeigt auf der Homepage“. Vorschläge nur für die zu ändernden Zeilen. |
| 22 | Claude (Chat), https://claude.ai | Issue: Konzeption der fehlenden Angaben (Gehalt, Dauer, Art, Studiengang) und Unternehmensinfos auf Detailseite und Karten | Startseite und Detailseite (`index.html`, `stelle_detail.html`) | **12.12.2026:** Fehlende Angaben im Teamtest gefunden, Bereitstellung mit dem aktuellen Code. Vorschläge nur für die zu ändernden Zeilen |
| 23 | Claude (Chat), https://claude.ai | Issue: Grundlagen zu kombinierbaren Filtern nach Ort, Art der Anstellung und Studiengang, Erklärung UND/ODER, Fehlersuche in meiner Datei | Filterlogik, Startseite und JSON-API (`stellen.py`, `index.html`) | **12. bis 13.12.2026:** „Ich möchte eigentlich ganz gerne, dass man auch mehrere Orte gleichzeitig auswählen kann, also dort auch eine UND-ODER hergestellt wird, verstehst du, was ich meine?“ Später Bereitstellung der eigenen `stellen.py` zur Fehlersuche. Vorschlag für zusätzliche Testdaten nicht übernommen. Grundlage für DD-07. |
| 24 | Claude (Chat), https://claude.ai | Erklärung des gesamten Codes mit Quellen, Fragen zur Jinja-Syntax | Keine im Repo. Private Notizen | **13.12.2026:** Bereitstellung des aktuellen Stands mit „Wichtig ist vor allem, dass ich die Konzepte verstehe, zeigen kann, woher einzelne Sachen kommen und den Code verstehe und erklären kann“. Erklärung des Codes, danach Rückfragen zur Jinja-Syntax. |
| 25 | Claude (Chat), https://claude.ai | Entwürfe für die Abgabe: README (Installation, Testzugänge, Happy Path, REST-API), Hilfe beim Schreiben von DD-06 und DD-07 | `README.md`, [DD-06](../design-decisions/dd-06.md), [DD-07](../design-decisions/dd-07.md) | **13. bis 14.12.2026:** Bereitstellung des bisherigen Stands mit der Bitte um Entwürfe. Entwürfe überarbeitet, Happy Path in der README angepasst. |
| 26 | Claude (Chat), https://claude.ai | Struktur für dieses KI-Verzeichnis und das Prompt-Protokoll | Diese Tabelle | **23.11. bis 15.12.2026:** Zusammenstellung bisheriger KI-Nutzungen zur Dokumentation. |
| 27 | Claude (Chat), https://claude.ai | Product Discovery: Sortierung des Materials aus Teamchat, Mailwechsel, Canvas, Nutzertest und Issues | [Product Discovery](../product-discovery/README.md) (`01` bis `04` und `material/`) | **14. bis 15.12.2026:** Bereitstellung von Teamchat, Mailwechsel, Canvas und Testnotizen mit der Bitte, Struktur hineinzubringen. Testdurchführung, Notizen und Issues von mir. Händische Aufarbeitung der gesamten Ergebnisse, weitgehend nur Übernahme der Struktur, Inhalt händisch überarbeitet |
| 28 | Claude (Chat), https://claude.ai | Bewertung und Vorschlag zum Einbinden des Suchfeldes in der Navigationsleiste | Suche (`stellen.py`, `base.html`, `index.html`) | **14.12.2026:** „(...) nimm denn eingegebenen String und filtere die DB-Ergebnisse, wie beim Filtern, nach nur den Einträgen, die den exakten String in Titel, Beschreibung oder Ort enthalten (...) Ist das viel Aufwand?“ Idee und Suchlogik vorgegeben, Umsetzung auf dieser Grundlage. |
| 29 | Claude (Chat), https://claude.ai | Formulierung und Struktur dieser Contributor-Seite nach dem Vorbild der Seiten im Team, Zusammenstellung der Nachweise | Diese Seite | **15.12.2026:** Unterstützung bei Formulierung und Struktur nach dem Vorbild der Seiten im Team. Inhalte, Commits und Zuordnung von mir geprüft. |


## weitere Quellen

Neben den Kursseiten habe ich vor allem die offiziellen Dokumentationen genutzt (Liste s. u.). Die KI habe ich unterstützend dazu eingesetzt.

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
