[← Contributors](README.md)


# Mert Karadag

## Meta-Goals

### Target grade

Meine angestrebte Note für dieses Modul ist 1,5.

### Personal goals

Mein persönliches Ziel ist es, meine Programmierkenntnisse zu erweitern und praktische Erfahrungen in der Full-Stack-Webentwicklung zu sammeln. Da ich bereits Grundkenntnisse in Java habe, möchte ich darauf aufbauen und im Laufe des Moduls Python und Flask erlernen.

Außerdem möchte ich besser verstehen, wie Frontend, Backend und Datenbanken zusammenarbeiten, und das Gelernte direkt in unserem Projekt PraFi anwenden.

Ein weiteres Ziel ist es, meine Kenntnisse in Git und GitHub zu verbessern, mich aktiv in die Teamarbeit einzubringen und eigenständig Verantwortung für die Entwicklung einer Funktion unserer Anwendung zu übernehmen.

---

## Eidesstattliche Erklärung

**[Mert Karadag, Matrikelnr.: 77211933697]**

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

**Bewerben & Status (V4)**

Ich war für das Feature „Bewerben & Status“ verantwortlich. Studierende können sich mit ihrem Lebenslauf auf eine aktive Stellenanzeige bewerben und unter „Meine Bewerbungen“ den Status ihrer Bewerbungen verfolgen. Unternehmen sehen unter „Eingegangene Bewerbungen“ alle Bewerbungen auf ihre Stellenanzeigen, können den Lebenslauf öffnen, Bewerber einladen oder ablehnen und per E-Mail Kontakt aufnehmen.

Der Status einer Bewerbung kann nur „offen“, „eingeladen“ oder „abgelehnt“ sein, und nur bestimmte Wechsel sind erlaubt (siehe [DD-09](../design-decisions/dd-09.md)). Statt eines eigenen Chats läuft der Kontakt über einen E-Mail-Link (siehe [DD-08](../design-decisions/dd-08.md)).

**Favoriten (zusätzlich übernommen)**

Zusätzlich habe ich die Merkliste umgesetzt, die in der App „Favoriten“ heißt. Sie gehörte zu keinem vertikalen Feature, war aber in der Value Proposition geplant. Studierende können Stellenanzeigen merken und unter „Meine Favoriten“ wiederfinden. Hinzufügen und Entfernen laufen über POST-Formulare mit CSRF-Schutz (siehe [DD-10](../design-decisions/dd-10.md)).

### Schritt-für-Schritt-Anleitung

**1. Bewerben**
1. Anwendung wie in der [README](../../README.md) beschrieben starten und http://127.0.0.1:5000 öffnen.
2. Als Studierende/r einloggen (z. B. max@stud.hwr-berlin.de / test1234).
3. Auf der Startseite eine Stellenanzeige öffnen und auf „Bewerben“ klicken.
4. Ist noch kein Lebenslauf im Profil hinterlegt, erscheint der Hinweis „Bitte laden Sie zuerst Ihren Lebenslauf hoch.“ und man landet auf „Profil bearbeiten“. Lebenslauf (PDF) hochladen und „Speichern“ klicken. Man wird automatisch zurück zum Bewerbungsformular geleitet.
5. Auf „Bewerbung absenden“ klicken. Man wird zu „Meine Bewerbungen“ weitergeleitet, die Bewerbung steht dort mit dem Status „offen“. In der Spalte „Kontakt“ steht „-“.

**2. Bewerbungen bearbeiten**
6. Ausloggen und als Unternehmen einloggen (z. B. kontakt@muster-gmbh.de / test1234).
7. In der Navigationsleiste auf „Bewerbungen“ klicken. Unter „Eingegangene Bewerbungen“ stehen Stelle, Bewerber, Datum, „Lebenslauf öffnen“, Status und die Buttons „Einladen“ und „Ablehnen“.
8. Auf „Lebenslauf öffnen“ klicken. Der Lebenslauf öffnet sich in einem neuen Tab.
9. Auf „Einladen“ klicken. Der Status wechselt auf „eingeladen“, danach ist nur noch „Ablehnen“ möglich. „abgelehnt“ ist endgültig.
10. Über „E-Mail schreiben“ öffnet sich eine E-Mail an den Bewerber.

**3. Status sehen**
11. Wieder als Studierende/r einloggen und „Meine Bewerbungen“ öffnen. Der Status steht jetzt auf „eingeladen“, in der Spalte „Kontakt“ erscheint „E-Mail schreiben“ an das Unternehmen.

**4. Favoriten**
12. Als Studierende/r eine Stellenanzeige öffnen und auf „Zu Favoriten hinzufügen“ klicken. Es erscheint eine Meldung, der Button wechselt zu „Aus Favoriten entfernen“.
13. In der Navigationsleiste auf „Favoriten“ klicken. Unter „Meine Favoriten“ stehen Stelle, Unternehmen und Ort. Archivierte Stellenanzeigen bleiben sichtbar und sind mit „(nicht mehr verfügbar)“ gekennzeichnet.
14. Mit „Aus Favoriten entfernen“ wird die Stellenanzeige wieder entfernt.
15. Als Unternehmen gibt es keinen Favoriten-Link und keinen Favoriten-Button.

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Routen für Bewerben, Meine Bewerbungen, Eingegangene Bewerbungen und Statuswechsel, Statusregeln (`STATUS_LABELS`, `ALLOWED_TRANSITIONS`) | [a9bf442](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/a9bf442) | [Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [Flask-Login](https://flask-login.readthedocs.io/en/latest/), AI Directory 01 |
| Formulare für Bewerben und Status ändern mit Flask-WTF | [21f02b4](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/21f02b4) | [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), AI Directory 01 |
| Bewerbung nur mit Lebenslauf, sonst Weiterleitung ins Profil | [e44b2e4](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/e44b2e4) | [Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), AI Directory 01 |
| Templates: Bewerbung absenden, Meine Bewerbungen, Eingegangene Bewerbungen mit Einladen/Ablehnen und E-Mail-Link | [37ac37d](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/37ac37d) | [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), Eigene Designentscheidung ([DD-08](../design-decisions/dd-08.md)), AI Directory 01 |
| Bewerben-Button und Navigationslinks je nach Rolle | [b3975b7](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/b3975b7) | AI Directory 01 |
| Feinschliff: Kontakt erst nach Einladung, Bewerben nur auf aktive Stellenanzeigen | [b338220](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/b338220), [PR #24](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/24) | Eigene Designentscheidung ([DD-09](../design-decisions/dd-09.md)), AI Directory 01 |
| Bugfix: Rücksprung zur Bewerbung nach dem Lebenslauf-Upload | [d540484](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/d540484), Issue [#53](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/53), [PR #55](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/55) | [Flask routing + requests (`request.args`)](https://hwrberlin.github.io/fswd/flask.html), AI Directory 04 |
| Bugfix: Unternehmen konnten den Lebenslauf nicht öffnen, falscher Speicherpfad bei Lebenslauf und Unternehmenslogo | [194551d](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/194551d), Issue [#54](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/54), [PR #55](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/55) | AI Directory 03 |
| Favoriten: `FavoriteForm` und POST-Routen zum Hinzufügen und Entfernen | [061c10e](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/061c10e), Issue [#43](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/43) | [User Interfaces (CSRF-Schutz)](https://hwrberlin.github.io/fswd/user-interfaces.html), Eigene Designentscheidung ([DD-10](../design-decisions/dd-10.md)), AI Directory 02 |
| Favoriten: Button auf der Stellenseite, Seite „Meine Favoriten“, Navigationslink nur für Studierende, Blueprint registriert | [2c7fabb](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/2c7fabb), [PR #50](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/50) | [Flask-Dokumentation, Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/), AI Directory 02 |

---

## Portfolio Ownership

In unserem 4-Personen-Team war ich für Portfolio **C** zuständig.
Dieses umfasst die Bereiche User Experience und Design + Code Coherence.

| **Portfolio Task** | **Explanation** | **Proof** |
| --- | --- | --- |
| **User Experience** | | |
| Maintain the central user journey | Fehler im Bewerbungsablauf aus den Nutzertests behoben: Rücksprung zur Bewerbung nach dem Lebenslauf-Upload und Öffnen des Lebenslaufs durch Unternehmen. | Issues [#53](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/53), [#54](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/54), [PR #55](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/55) |
| Integrate navigation and page structure | Navigationslinks je nach Rolle, Favoriten nur für Studierende, einheitliche IDs für alle Navigationslinks. | [b3975b7](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/b3975b7), [2c7fabb](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/2c7fabb), Issue [#45](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/45), [7557e72](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7557e72) |
| Integrate forms and feedback | Doppelte Flash-Meldungen entfernt, sodass alle Meldungen einheitlich aus `base.html` kommen. Login-Hinweis von Flask-Login auf Deutsch umgestellt. | Issue [#44](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/44), [7557e72](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7557e72), [PR #56](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/56) |
| Maintain UI terminology | Sichtbare Texte aller Templates mit Dokumentation und Code abgeglichen und ein Glossar mit einheitlichen Begriffen sowie allen Buttons und Navigationslinks mit ID angelegt. | [Glossar](../03-glossary.md), Issue [#49](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/49) |
| **Design + Code Coherence** | | |
| Enforce software-design boundaries | Eigene Features als Blueprints (`applications.py`, `favorites.py`), Zugriffsschutz mit `@login_required` und Rollenprüfung mit `abort(403)`. | [a9bf442](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/a9bf442), [061c10e](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/061c10e) |
| Integrate cross-cutting code conventions | Alle meine Formulare, die Daten ändern, als POST mit CSRF-Token über Flask-WTF. Fehlenden CSRF-Schutz und eine Debug-Ausgabe an anderer Stelle als Issue für das Team gemeldet. | [DD-10](../design-decisions/dd-10.md), Issues [#46](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/46), [#47](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/47) |
| Monitor code integration | `main` regelmäßig in meine Feature-Branches gemergt und alle Änderungen über Pull Requests integriert. | [7c5c30e](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/7c5c30e), [d069a8a](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/d069a8a), [PR #24](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/24), [PR #50](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/50), [PR #55](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/55), [PR #56](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/pull/56) |

---

## Design Decisions that I led

- [08: Kontakt per E-Mail statt eigenem Chat](../design-decisions/dd-08.md)
- [09: Bewerbungsstatus als feste Zustände mit erlaubten Übergängen](../design-decisions/dd-09.md)
- [10: Favoriten per POST-Formular mit CSRF-Schutz statt GET-Link](../design-decisions/dd-10.md)

---

## AI Directory

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01 | Claude (Chat), https://claude.ai | V4: Routen für Bewerben, Meine Bewerbungen, Eingegangene Bewerbungen und Statuswechsel | `applications.py`. Commit `a9bf442` | **Dezember 2026 (bis PR #24):** Unterstützung bei der Umsetzung von Routen. Claude erklärte die Statusregeln mit `STATUS_LABELS` und `ALLOWED_TRANSITIONS` die ich getestet und angepasst habe. |
| 02 | Claude (Chat), https://claude.ai | V4: Formulare für Bewerben und Status ändern, Bewerbung nur mit Lebenslauf | `forms.py`, `applications.py`. Commits `21f02b4`, `e44b2e4` | **Dezember 2026 (bis PR #24):** Unterstützung bei den Formularen. Die Regel, dass eine Bewerbung nur mit Lebenslauf möglich ist, wurde von mir vorgegeben. |
| 03 | Claude (Chat), https://claude.ai | V4: Templates für Bewerbungen und Navigation nach Rolle | `apply.html`, `my_applications.html`, `received_applications.html`, `stelle_detail.html`, `base.html`. Commits `37ac37d`, `b3975b7` | **Dezember 2026 (bis PR #24):** Unterstützung bei der Struktur der Templates und der Navigation nach Benutzerrolle. Commit-Messages von mir. |
| 04 | Claude (Chat), https://claude.ai | V4: Kontakt erst nach Einladung, Bewerben nur auf aktive Stellenanzeigen | `my_applications.html`, `stelle_detail.html`. Commit `b338220`, PR #24 | **Dezember 2026 (bis PR #24):** Claude erklärte die Bootstrap-Klassen des Teams (Bootstrap 6 statt Kursversion 5). Von mir geprüft und umgesetzt. |
| 05 | Claude (Chat), https://claude.ai | Favoriten: Datenmodell `LikedJobPosts`, Blueprint `favorites.py`, `FavoriteForm` für das CSRF-Token | `favorites.py`, `forms.py`, `app.py`. Commit `061c10e` | **14.12.2026:** Claude erklärte die Zusammenhänge zwischen Datenmodell, Blueprint und Template. |
| 06 | Claude (Chat), https://claude.ai | Favoriten: Button auf der Detailseite und Seite „Meine Favoriten“ | `stellen.py`, `stelle_detail.html`, `my_favorites.html`, `base.html`. Commit `2c7fabb` | **14.12.2026:** Unterstützung mit Namensvorschlägen. Die Entscheidung der Bezeichnung „Favoriten“ statt „Gespeichert“ stammt von mir. |
| 07 | Claude (Chat), https://claude.ai | Issues für das Team formulieren | Issues #43 bis #47, #49 | **14.12.2026:** Unterstützung mit der Funktion Issues. Die Problemstellungen stammen von mir. |
| 08 | Claude (Chat), https://claude.ai | Tagesplan für die Abgabe | Keine im Repo | **14. bis 15.12.2026:** Unterstützung bei der Formulierung und Planung. Prioritäten und Inhalte von mir vorgegeben. |
| 09 | Claude (Chat), https://claude.ai | Issue #54: Speicherpfad für Lebenslauf und Unternehmenslogo | `auth.py`. Commit `194551d` | **15.12.2026:** Unterstützung bei der Fehleranalyse . |
| 10 | Claude (Chat), https://claude.ai | Issue #53: Rücksprung zur Bewerbung nach dem Lebenslauf-Upload | `applications.py`, `auth.py`. Commit `d540484` | **15.12.2026:** Claude erklärte `request.args`. |
| 11 | Claude (Chat), https://claude.ai | Git: Commit rückgängig machen, Pull Request, Issues schließen | PR #55, Issues #43, #44, #45, #53, #54 | **15.12.2026:** Unterstützung beim Git-Workflow. Commit-Nachrichten und Kommentare von mir. |
| 12 | Claude (Chat), https://claude.ai | Issue #44: Login-Hinweis auf Deutsch | `app.py`. Commit `7557e72` | **15.12.2026:** Claude erklärte die Hinweise in Flask-Login und schlug `login_message` vor. Von mir umgesetzt. |
| 13 | Claude (Chat), https://claude.ai | Issue #45: Einheitliche IDs für die Navigation | `base.html`. Commit `7557e72` | **15.12.2026:** Claude erklärte die Funktion von HTML-IDs. Entscheidung für einheitliche IDs von mir. |
| 14 | Claude (Chat), https://claude.ai | Doppelte Flash-Meldungen entfernen | `my_favorites.html`, `my_applications.html`, `received_applications.html`. PR #56 | **15.12.2026:** Unterstützung bei der Erklärung, warum Flask ohne Debug-Modus Templates nicht neu lädt. Änderungen von mir geprüft und umgesetzt. |
| 15 | Claude (Chat), https://claude.ai | Format und Nachweise der Design Decisions | `docs/design-decisions/` | **15.12.2026:** Unterstützung beim Vergleich mit Kursvorlage. |
| 16 | Claude (Chat), https://claude.ai | Entwürfe der Design Decisions 08 bis 10 | `dd-08.md`, `dd-09.md`, `dd-10.md`. PR #58 | **15.12.2026:** Unterstützung bei Formulierung und Struktur. Von mir umgesetzt. |
| 17 | Claude (Chat), https://claude.ai | Product Discovery auf Stellen zu meinen Features geprüft | `docs/product-discovery/` | **15.12.2026:** Gefundene Punkte von mir mit dem Team abgestimmt. |
| 18 | Claude (Chat), https://claude.ai | Glossar: Begriffe und Buttons aus Templates, Doku und Code abgeglichen | `docs/03-glossary.md`, Issue #49 | **15.12.2026:** Claude erklärte, wie `grep` funktioniert, und unterstützte mich beim Auslesen der Texte. Aufbau, Begriffe und Umsetzung von mir festgelegt.|
| 19 | Claude (Chat), https://claude.ai | Struktur und Formulierung dieser Contributor-Seite | Diese Seite | **15.12.2026:** Claude half bei Formulierung der Contributer-Seite. Inhalte von mir geprüft und angepasst. |

Agentic AI habe ich zu keiner Zeit genutzt. Claude hatte keinen Zugriff auf das Repository, alle Änderungen habe ich selbst eingetippt und committet.
## weitere Quellen

Neben den Kursseiten habe ich vor allem die offiziellen Dokumentationen genutzt (Liste s. u.). Die KI habe ich unterstützend dazu eingesetzt. Die Quellen sind außerdem im Code an den Stellen verlinkt, an denen ich sie verwendet habe.

+ **Zusammenspiel von Browser, Flask und Datenbank:** [Full-stack web development](https://hwrberlin.github.io/fswd/fswd-intro.html)
+ **Kursseiten:** [Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html) ; [HTML + CSS](https://hwrberlin.github.io/fswd/html-css.html) ; [User Interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html) ; [SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) ; [Design Decisions](https://hwrberlin.github.io/fswd/design-decisions.html) ; [Git + GitHub](https://hwrberlin.github.io/fswd/git.html)
+ **Flask Blueprints:** https://flask.palletsprojects.com/en/stable/blueprints/
+ **Query-String mit `request.args`:** https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object
+ **`url_for`, `redirect` und `abort`:** https://flask.palletsprojects.com/en/stable/quickstart/#url-building ; https://flask.palletsprojects.com/en/stable/quickstart/#redirects-and-errors
+ **Flash-Meldungen:** https://flask.palletsprojects.com/en/stable/patterns/flashing/
+ **Login-Pflicht, `current_user` und `login_message`:** https://flask-login.readthedocs.io/en/latest/
+ **Formulare und CSRF-Schutz mit Flask-WTF:** https://flask-wtf.readthedocs.io/en/stable/csrf/ ; https://wtforms.readthedocs.io/en/stable/fields/
+ **GET und POST:** https://developer.mozilla.org/de/docs/Web/HTTP/Methods
+ **Datenbankabfragen mit `filter_by` und `first`:** https://flask-sqlalchemy.readthedocs.io/en/stable/legacy-query/
+ **Dateipfade mit `os.path.join`:** https://docs.python.org/3/library/os.path.html#os.path.join
+ **E-Mail-Link mit `mailto:`:** https://developer.mozilla.org/de/docs/Web/HTML/Element/a
+ **Jinja-Templates:** https://jinja.palletsprojects.com/en/stable/templates/
+ **Issues per Pull Request schließen (`Fixes #`):** https://docs.github.com/en/issues/tracking-your-work-with-issues/linking-a-pull-request-to-an-issue