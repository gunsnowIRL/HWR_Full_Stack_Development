[← Contributors](README.md)


# Kseniia Chikunova

## Meta-Goals

### Target grade

etwa 1.3 oder 1.7

### Personal goals

Mein persönlcihes Ziel in diesem Modul ist es in erster Linie, gemeinsam mit dem Team eine funktionsfähige Webapplikation zum Thema der Praktikumssuche an unserer Hochschule zu entwickeln. Dabei möchte ich auf jeden Fall sowohl die Backend- als auch Frontend- Entwicklung besser zu verstehen und mir die Kenntnisse in Flask und den Umgang mit APIs aneignen. Da ich schon Erfahrung mit Python und SQLite habe, möchte ich meine Kenntnisse gerne vertiefen. Außerdem möchte ich meine Fähigkeiten in Visual Studio Code erweitern, da ich bisher hauptsächlich mit PyCharm gearbeitet habe.
Neben den tecchnischen Aspekten ist mir auch eine möglichst strukturierte und effektive Zusammenarbeit im Team wichtig.

## Eidesstattliche Erklärung

**[Kseniia Chikunova, Matrikelnr.: 77212020842]**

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

In dem Projekt "PraFi" verantworte ich das vertikale Feature Authentifizierung und Benutzerprofile für Studierende und Unternehmen. Dieses Feature umfasst eine rollenbasierte Registrierung (getrennt nach Studierenden mit HWR-E-Mail-Validierung und Unternehmen), passwortgeschützten Login und Logout über Flask-Login, den Zugriffsschutz geschützter Seiten (also mit `@login_required`) sowie die Ansicht und Bearbeitung der jeweiligen Profile inklusive Datei-Upload für Profilbilder, Unternehmenslogos (JPG, PNG) und Bewerbungsdokumente (PDF,DOC).

### Step-by-step walkthrough
**1. Registrierung aus Sicht der Studierenden und Unternehmen**
+ auf der Startseite in der Navigationsleiste auf `Login` drücken
+ da noch kein Konto Angelegt ist auf den Button `Registrieren` drücken
+ nach wunsch wählen, ob man Studierendenkonto (Button `Ich registriere mich als Studierender der HWR Berlin`) oder Unternehmenskonto (Button `Ich registriere mich als Unternehmen`) anlegen möchte
+ **Als Studierender:** Vor- und Nachnamen, gültige HWR-Email-Adresse (muss auf `@stud.hwr-berlin.de` enden) und ein Passwort (8-20 Zeichen) eingeben und auf Button "Registrieren" klicken
+ **Als Unternehmen:** Unternehmensnamen, Email-Adresse und ein Passwort (8-20 Zeichen) eingeben und auf Button `Registrieren` klicken
+ nach erfolgreicher Validierung wird ein Account (inkl. Password in Hash und zugehörigem Profil-Datensatz) in der Datenbank angelegt und man wird automatisch zur Login-Seite weitergeleitet

**2. Login**
+ registrierte Email-Adresse und Passwort eingeben (alternativ mit den Test-Accounts aus `flask init-db`, z. B. `max@stud.hwr-berlin.de` / `test1234` oder `kontakt@muster-gmbh.de` / `test1234`)
+ nach dem Login wird man automatisch auf die Startseite weitergeleitet

**3. Studentenprofil einsehen und bearbeiten (NUR wenn man sich als Student eingelogt hat)**
+ in der Navigationsleiste auf `Profil` klicken. Dort werden die Stammdaten, gewählter Studiengang, Semester, LinkedIn-Link, Beschreibungstext, Profilbild und hochgeladenes Dokument angezeigt.
+ klickt man auf den Button `Profil bearbeiten` öffnet sich das Fenster zum Bearbeiten des Profils. Das Formular wird automatisch mit den bisherigen Werten aus der Datenbank vorausgefüllt.
+ man kann nun die Felder ergänzen oder aktualisieren 
+ optional kann man ein Avatar hochladen (zu beachten: nur `.jpg` oder `.png` Format) und ein Lebenslauf (zu beachten: `.pdf` oder `.doc`). Hat man alles ausgefüllt und hochgeladen, was man wollte, kann man auf den Button `Speichern` klicken

**4. Unternehmensprofil einsehen und bearbeiten (NUR wenn man sich als Unternehmen eingelogt hat)**
+ in der Navigationsleiste auf `Profil` klicken. Dort werden die Stammdaten, Unternehmensbranche, Webseite, Beschreibung und Profilbild angezeigt.
+ klickt man auf den Button `Profil bearbeiten` öfnnet sich das Fenster zum Bearbeiten des Profils. Das Formular wird automatisch mit den bisherigen Werten aus der Datenbank vorausgefüllt.
+ man kann nun die Felder ergänzen oder aktualisieren. Optional kann man ein Avatar hochladen (zu beachten: nur `.jpg` oder `.png` Format). Hat man alles ausgefüllt und hochgeladen, was man wollte, kann man auf den Button `Speichern` klicken

**5. Logout**
+ in der Navigationsleiste zum Ausloggen `Logout` klicken. Benutzersitzung wird beendet und man wird auf die Login-Seite geleitet


| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Trennung aller Authentifizierungs- und Profilrouten `(bp = Blueprint('auth', __name__))` von der Hauptanwendung (`app.py`)| [1970c09](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/1970c094a9c23026ef8730e46cb41bdc03eff3ad) | [Flask Documentation- Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/) |
| Rollenbasierte Registrierung (`/register/students`, `/register/company`)| [dbae49f](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/dbae49f13a451fc0ac8f9b06a66ad5c54f3374b8) , [cc2ab69](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/cc2ab691c568ce688a3eeefddb375d544ba4e4dc) , [64bee85](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/64bee856e5287e1738acfff54c0a638e833bb455) , [03468d8](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/03468d84aca97a88f2f1dffd15416388c0ce4056) , [8715d18](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/8715d18e37090905827347daf45bb59fee03df17)| [Flask WTForms](https://flask.palletsprojects.com/en/stable/blueprints/) [Flask WTForms Validators](https://wtforms.readthedocs.io/en/2.3.x/validators/)|
| Login (mit Speicherung des Passworts, Login-Steuerung über Flask-Login)| [8715d18](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/8715d18e37090905827347daf45bb59fee03df17) , [e9b5e6e](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/e9b5e6ec47e189e8bf7fa4cb79d4b85ba5767bf9) | [Flask Login](https://flask-login.readthedocs.io/en/latest/#flask-login) [Werkzeug Security](https://werkzeug.palletsprojects.com/en/stable/utils/#werkzeug.security.generate_password_hash) |
| Studentenprofil und Studentenprofil bearbeiten + Studiengangauswahl| [56cc071](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/56cc0715d80ff2b04a774f7d193ccb6618b90195) , [26d9d09](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/26d9d0905bfc8d81bc01adbfcfcdbc421431e8e9) , [4a07596](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/4a075963924c44c003c7f576213fb64ca0044835) , [449a8e5](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/449a8e5b64c39e77807d7e9298f782ee1f2805d3) | [Flask Documentation- Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/)|
| Logout| [23ba46a](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/23ba46a59208baab5bf194c0ce64e75dc5c1870f) | [Logout](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-v-user-logins) |
| Unternehmensprofil + Unternehmensprofil bearbeiten| [e633911](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/e633911b4bc17459681bd909afe77285887ec951) | Quellen wie bei "Studentenprofil und Studentenprofil bearbeiten + Studiengangauswahl" |

---

## Portfolio Ownership

In unserem Team habe ich das Protfolio D übernommen.

**In addition**, supply ample proof of ownership, primarily through work diary entries, git commit traces, and other useful artifacts. Maintain a table like this.]

| Portfolio Task | Explanation | Proof |
| :-- | :-- | :-- |
| **Product Rules** | |
| Identify shared product rules | zentrale Rollen- und Zugriffsregeln festgelegt (`role="student"` und `role="company"`), HWR-Domain ist Pflicht für Studierende (`@stud.hwr-berlin.de`), sowie Zugriffsschutz geschützter Bereiche über `@login_required` (`auth.py`, `db.py`) |[dbae49f](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/dbae49f13a451fc0ac8f9b06a66ad5c54f3374b8) , [cc2ab69](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/cc2ab691c568ce688a3eeefddb375d544ba4e4dc) |
| Integrate domain behavior | einheitliche Umsetzung der Rollentrennung in der zentralen Navigationsstruktur (`base.html`) und die initiale Anlage des Grundlayouts (`base.html`, `index.html`)| [652f9ce](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/652f9ce9a9641a86699229435d3dbf955fb353c9) , [a70493a](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/a70493a88a6b669c560a2d6e3476ed7994cc4c0c#diff-690b81fad8df2a1f1ce37c846641d9247e3472d244f17039d2910a5ed0c98d5e)|
| Align HTML and API behavior | Abgrenzung zwischen geschützten personenbezogenen HTML_Bereichen (`@login_required`) und dem öffentlich lesenden REST-API-Endpunkt in Abstimmung mit API Verantwortlichen | [a216712](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/a2167126a39052341941e89d909e9f1dc77d12e6) (hier beispielsweise die `@login_required` implementiert) |
| **Documentation Quality** | |
| Maintain documentation structure | Pflege und Strukturierung der Projektdokumentation im Ordner `docs/` sowie der persönlichen Contributor-Dokumentation | Durchgehende persönliche Kommunikation mit Teammitgliedern bezüglich der Dokumentation , [4b67ad0](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/4b67ad04c67265494e752397b53792584cae1765) , [UI-Scribbles erstellt -> diese sind ursprünglich im Figma Link zu sehen und jetzt im repository unter "Value Proposition"](https://www.figma.com/design/mNUL20xoICYd0ZvvsiPgz0/AppDevelopment?node-id=0-1&p=f&t=wrRFWj0ddMC6KJ3H-0)|
| Coordinate documentation quality | Vereinheitlichung der deutschsprachigen Fachbegriffe, Code-Referenzen und Quellenverweise über App und Markdown-Dateien hinweg| z.Bsp: in Teambesprechungen die Teammitglieder darauf aufmerksam gemacht|
| Review design decisions | teils Ausarbeitung und durchgängige Strukturprüfung der Design Decisions nach Vorlage | [f1db28c](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/f1db28c81eff0a2228eb52828dd11a3d1556e455#diff-fd79377255f8b92877125d7bc93a28e822070e660f35ddba9a5d22d3eed8eddd) , Design Decision der Teammitglieder kontrolliert|
| Verify contribution documentation | Kontrolle der Dokumentation auf vollständigkeit | durchgehende Kommunikation mit dem Team bezüglich des Ausfüllens der Dokumentation|
| **Repository Delivery** | |
| Coordinate release identification | Prüfen vor Abgabe, dass alle branches in main gemerged sind, und `.gitignore` korrekt ausgefüllt ist | *14.12.:* Finaler Check des `main`-Branches|
| Verify readme instructions | Überprüfung und Vervollständigung der Installations- und Startanleitung ind der `README.md` | *14.12.:* letzte Überarbeitung von Hannes kontrolliert und *15.12.:* Final zusammen mit Teammittgliedern alle wichtigen Doku-Unterlagen durchgegangen und teild fehlende Informationen ergänzt|

---

## Design Decisions that I led

- [dd-03](../design-decisions/dd-03.md)
- [dd-05](../design-decisions/dd-05.md)

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  | Gemini (Chat) | Verwendung mehrerer Bootstrap-Klassen in einem class-Attribut und Trennzeichen | HTML-/Jinja-Templates (Styling von Elementen) | Prompt (sinngemäß): „wenn ich mehrere Bootstrap"eigenschaften" für ein Element anwenden möchte, wie zum beispiel hier: `class="btn-solid theme-primary m-4 shadow p-3 bg-body rounded`" - wie mach ich das am besten? durch ; trennen oder iwie anders“ – Geklärt, dass CSS-Klassen in class durch Leerzeichen getrennt werden (nicht durch Semikolon). |
| 02  | Gemini (Chat) | Grundlagen zu Flask-Forms, `SECRET_KEY`, `Flash-Messages` und `db.session.flush()` vs. `commit(`) | `app.py` / Konfiguration, Templates (`get_flashed_messages()`), Datenbank-Session-Handling | Prompt (sinngemäß): Fragen zu `render_template()` vs. `redirect()`, Flash-Messages, lokalem `SECRET_KEY` und dem Unterschied zwischen `db.session.flush()` und `db.session.commit()`. |
| 03 | Gemini (Chat) | Strukturierung von WTForms-Klassen (`forms.py` vs. Routen-Dateien vs. `request.form`) | 	Formulardefinitionen & Routen-Dateien (`forms.py`, `auth.py`) | Prompt: „also braucht man auch eine `forms.py`? bitte schreib mir hier kein Code mehr rein“ – Konzeptuelle Einordnung ohne Code-Ausgabe. |
| 04  | Gemini (Chat) | Analyse von "`ModuleNotFoundError: No module named 'email_validator'`" bei der Registrierung | Registrierungs-Route & Formular-Validierung (`auth.py`, Registrierungsformular) | Prompt: Traceback der /register-Route + „ich habe getestet, ob man sich registrieren kann und diese exceptions bekommen, wo soll ich schauen wo der fehler liegt?“ – Ursache auf fehlendes Paket `email_validator` zurückgeführt. |
| 05  | Gemini (Chat) | Konzeption teilweiser Profil-Updates (`nullable=True` und Erhalt bestehender Werte) |  SQLAlchemy-Model (Students) & Profil-Bearbeitungslogik |  Prompt: „ich möchte ein Studentenprofil erstellen. dabei möchte ich, dass wenn die Person ihr Profil bearbeitet, nicht alles auf einamal ausgefüllt wird: also man kann nur ein Teil ausfüllen und später weiter machen.reicht es wenn ich dafür in der db für diese nicht ausgefüllten werte `nullable=true` setze, oder muss ich es anders umsetzen?“ |
| 06 | Gemini (Chat) | Bewertung von PDF-Speicheroptionen mit SQLite (BLOB vs. externe/lokale Ablage in WebApps) | Dokumenten-Handling im Studentenprofil & Datenbankschema | „ist es überhaupt möglich, wenn wir SQLite als db verwenden, dass wir pdf dateien speichern können?“ |
| 07  | Gemini (Chat) | Anpassung der Größe eines Textfelds unter `form.username` im Card-Layout | Studentenprofil-Template (`profile_student.html` / Bearbeiten-Template) |  HTML-Snippet der Card + „ich möchte, dass unter `form.username` eine Textfeld erscheint in welches man Einträge machen kann. dabei möchte ich aber vorerst die größe des Textfeldes anpassen, wie kann ich es machen?“  |
| 08  | Gemini (Chat) | Planung dynamischer Avatar-Uploads ohne Code-Vorgaben | Avatar-Upload-Ablauf | ich habe jetzt in meiner WebApp ein Bild hinterlegt aber gehardcoded (...) ich möchte es dynamisch machen: also dass der User das Foto ändern kann, aus seinem lokalen Ordner dann hochladen zum beispiel. lässt sich das mithilfe von Forms gestalten? oder muss etwas anderes passieren? ich brauche kein code, gib mir einfach Vorschläge, wie sich das realisieren lässt bzw. womit“ |
| 09 | Gemini (Chat) | Behebung von `OperationalError: no such column: student_profiles.avatar`  | SQLAlchemy-Model (Students) & SQLite-Datenbankschema (student_profiles)  | Traceback der `/student_profile`-Route + „was genau passt nicht?“ – Geklärt, dass `db.create_all(`) bestehende SQLite-Tabellen nicht nachträglich um neue Spalten erweitert. |
| 10 | Gemini (Chat)| Behebung des Jinja-TypeError bei `student.avatar` (`NoneType` statt `str`) | Profilansicht-Template (`profile_student.html)  | Jinja-Traceback (`TypeError: can only concatenate str (not "NoneType") to str`) + „was ist das problem“ – Fehlenden Fallback bei None identifiziert |
| 11 | Gemini (Chat)| Behebung von `AttributeError: 'str' object has no attribute 'filename'` & Upload-Prüfung in WTForms | Profil-Bearbeiten-Route (`edit_student_profile` in `auth.py`)  | Traceback der `/edit_student_profile-Route`; (...) „gib mir einen Vorschlag (ohne code) wie ich die Überprüfung durchführen kann“ |
| 12 | GitHub Copilot (Inline Code Completion)| Autovervollständigung bei der Vervollständigung ausschließlich kleiner Codesnipplets (nur wenige zeilen Code) an versch. Stellen | hauptsächlich in `forms.py`  | Autovervollständigung bei der Definition von Formularfeldern  in VS Code. Keine expliziten Chat-Prompts. |

## weitere Quellen

Während der Bearbeitung des projektes stützte ich mich in erster Linie auf die Quellen aus öffentlich zugänglichen Dokumentationen und Blog-Einträgen (Liste s.u.). Die Nutzung der KI erfolgte unterstützend dazu. Die Quellen wurden außerdem im Code verlinkt, an den Stellen, wo ich diese während der bearbeitung genutzt habe.

+ **Directory erstellen in Python:** https://www.geeksforgeeks.org/python/how-to-create-directory-if-it-does-not-exist-using-python/ ; https://www.w3schools.com/python/ref_os_makedirs.asp
+ **Flask Grundlage und Sessions:** https://flask.palletsprojects.com/en/latest/quickstart/#sessions
+ **Flask Blueprints:** https://flask.palletsprojects.com/en/stable/blueprints/
+ **Secret Key Konfiguration:** https://flask.palletsprojects.com/en/stable/config/#SECRET_KEY
+ **Login:** https://flask-login.readthedocs.io/en/latest/#flask-login ; https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-v-user-logins
+ **Nutzung von UserMixin:** https://stackoverflow.com/questions/63231163/what-is-the-usermixin-in-flask ; https://flask-login.readthedocs.io/en/latest/#flask_login.UserMixin
+ **Logout:** https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-v-user-logins
+ **Password-Hashing**: https://werkzeug.palletsprojects.com/en/stable/utils/#werkzeug.security.generate_password_hash
+ **Formulare und Validierung (WTF/Flask-WTForms):** https://flask.palletsprojects.com/en/stable/patterns/wtforms/ ; https://wtforms.readthedocs.io/en/2.3.x/validators/ ; https://flask-wtf.readthedocs.io/en/1.0.x/api/
+ **SelectField & choices:** https://wtforms.readthedocs.io/en/2.3.x/fields/#wtforms.fields.SelectField
+ **Datei-Uploads (FileField und secure_filename):** https://flask-wtf.readthedocs.io/en/1.2.x/form/ ; https://blog.miguelgrinberg.com/post/handling-file-uploads-with-flask
+ **Attributprüfung mit hasattr():** https://stackabuse.com/bytes/check-if-an-object-has-an-attribute-in-python/
+ **Frontend-Styling & Komponente:** https://getbootstrap.com/
