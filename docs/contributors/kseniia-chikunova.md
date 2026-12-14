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

[First, briefly describe the vertical feature(s) that you owned.

Next, provide a **step-by-step walkthrough** of owned vertical feature(s) that examiner can follow in app. Ensure this matches actually implemented functionality.

**In addition**, supply ample proof of ownership, primarily through exemplary git commit traces. For every vertical feature you owned, maintain a table like this.]

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| [Design Challenge research] | [Research traces](../product-discovery/01-design-challenge.md#raw-materia) | See left |
| [Refactor to use Flask Blueprints] | [d816e4](https://github.com/hwrberlin/fswd/commit/d816e4), [75a6c1](https://github.com/hwrberlin/fswd/commit/75a6c1) | [Flask Documentation](https://flask.palletsprojects.com/en/stable/blueprints/#the-concept-of-blueprints) |
|  |  |  |
|  |  |  |
|  |  |  |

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

- [dd-03](../design-decisions/dd-03.md)
- [dd-05](../design-decisions/dd-05.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  | Gemini (Chat) | Verwendung mehrerer Bootstrap-Klassen in einem class-Attribut und Trennzeichen | HTML-/Jinja-Templates (Styling von Elementen) | Prompt (sinngemäß): „wenn ich mehrere Bootstrap"eigenschaften" für ein Element anwenden möchte, wie zum beispiel hier: class="btn-solid theme-primary m-4 shadow p-3 bg-body rounded" - wie mach ich das am besten? durch ; trennen oder iwie anders“ – Geklärt, dass CSS-Klassen in class durch Leerzeichen getrennt werden (nicht durch Semikolon). |
| 02  | Gemini (Chat) | Grundlagen zu Flask-Forms, SECRET_KEY, Flash-Messages und db.session.flush() vs. commit() | app.py / Konfiguration, Templates (get_flashed_messages()), Datenbank-Session-Handling | Prompt (sinngemäß): Fragen zu render_template() vs. redirect(), Flash-Messages, lokalem SECRET_KEY und dem Unterschied zwischen db.session.flush() und db.session.commit(). |
| 03 | Gemini (Chat) | Strukturierung von WTForms-Klassen (forms.py vs. Routen-Dateien vs. request.form) | 	Formulardefinitionen & Routen-Dateien (forms.py, auth.py) | Prompt: „also braucht man auch eine forms.py? bitte schreib mir hier kein Code mehr rein“ – Konzeptuelle Einordnung ohne Code-Ausgabe. |
| 04  | Gemini (Chat) | Analyse von "ModuleNotFoundError: No module named 'email_validator'" bei der Registrierung | Registrierungs-Route & Formular-Validierung (auth.py, Registrierungsformular) | Prompt: Traceback der /register-Route + „ich habe getestet, ob man sich registrieren kann und diese exceptions bekommen, wo soll ich schauen wo der fehler liegt?“ – Ursache auf fehlendes Paket email_validator zurückgeführt. |
| 05  | Gemini (Chat) | Konzeption teilweiser Profil-Updates (nullable=True und Erhalt bestehender Werte) |  SQLAlchemy-Model (Students) & Profil-Bearbeitungslogik |  Prompt: „ich möchte ein Studentenprofil erstellen. dabei möchte ich, dass wenn die Person ihr Profil bearbeitet, nicht alles auf einamal ausgefüllt wird: also man kann nur ein Teil ausfüllen und später weiter machen.recht es wenn ich dafür in der db für diese nicht ausgefüllten werte nullable=true setze, oder muss ich es anders umsetzen?“ |
| 06 | Gemini (Chat) | Bewertung von PDF-Speicheroptionen mit SQLite (BLOB vs. externe/lokale Ablage in WebApps) | Dokumenten-Handling im Studentenprofil & Datenbankschema | „ist es überhaupt möglich, wenn wir SQLite als db verwenden, dass wir pdf dateien speichern können?“ |
| 07  | Gemini (Chat) | Anpassung der Größe eines Textfelds unter form.username im Card-Layout | Studentenprofil-Template (profile_student.html / Bearbeiten-Template) |  HTML-Snippet der Card + „ich möchte, dass unter form.username eine Textfeld erscheint in welches man Einträge machen kann. dabei möchte ich aber vorerst die größe des Textfeldes anpassen, wie kann ich es machen?“  |
| 08  | Gemini (Chat) | Planung dynamischer Avatar-Uploads ohne Code-Vorgaben | Avatar-Upload-Ablauf | ich habe jetzt in meiner WebApp ein Bild hinterlegt aber gehardcoded (...) ich möchte es dynamisch machen: also dass der User das Foto ändern kann, aus seinem lokalen Ordner dann hochladen zum beispiel. lässt sich das mithilfe von Forms gestalten? oder muss etwas anderes passieren? ich brauche kein code, gib mir einfach Vorschläge, wie sich das realisieren lässt bzw. womit“ |
| 09 | Gemini (Chat) | Behebung von OperationalError: no such column: student_profiles.avatar  | SQLAlchemy-Model (Students) & SQLite-Datenbankschema (student_profiles)  | Traceback der /student_profile-Route + „was genau passt nicht?“ – Geklärt, dass db.create_all() bestehende SQLite-Tabellen nicht nachträglich um neue Spalten erweitert. |
| 10 | Gemini (Chat)| Behebung des Jinja-TypeError bei student.avatar (NoneType statt str) | Profilansicht-Template (profile_student.html)  | Jinja-Traceback (TypeError: can only concatenate str (not "NoneType") to str) + „was ist das problem“ – Fehlenden Fallback bei None identifiziert |
| 11 | Gemini (Chat)| Behebung von AttributeError: 'str' object has no attribute 'filename' & Upload-Prüfung in WTForms | Profil-Bearbeiten-Route (edit_student_profile in auth.py)  | Traceback der /edit_student_profile-Route; (...) „gib mir einen Vorschlag (ohne code) wie ich die Überprüfung durchführen kann“ |

## weitere Quellen

Während der Bearbeitung des projektes stützte ich mich in erster Linie auf die Quellen aus öffentlich zugänglichen Dokumentationen und Blog-Einträgen (Liste s.u.). Die Nutzung der KI erfolgte unterstützend dazu. Die Quellen wurden außerdem im Code verlinkt, an den Stellen, wo ich diese während der bearbeitung genutzt habe.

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
