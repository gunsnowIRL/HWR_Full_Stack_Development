# PraFi - Praktikumsfinder
## Beschreibung
![PraFi Startseite](docs/assets/html/Startseite-Studentensicht.png)

PraFi ist eine zentrale Praktikumsplattform, die die Unternehmen und die Studierenden der HWR Berlin zusammenbringt. Die Plattform verfolgt das Ziel, die Praktikumssuche und -vermittlung übersichtlicher und effizienter zu gestalten. Die Studierenden der HWR Berlin können über die Pattform passende Praktikumsangebote entdecken, nach verschiedenen Kriterien filtern, Unternehmen als favoriten markieren und eigenes Profil erstellen und gestalten. Die Unetrnehmen erhalten wiederum die Möglichkeit, ihre Praktikumsstellen zu veröffentllichen, Unternehmensprofile anzulegen und eingehende Bewerbungen mit Lebenslauf an einem Ort sehen. Die Plattform schafft mithilfe ihrer Features eine Schnittstelle, die den Vermittlungsprozess sowohl für die Studierenden der HWR Berlin, als auch für die Unternehmen, vereinfacht.

## Tech Stack

+ **Python**
+ **Flask**
+ **HTML**
+ **Bootstrap**
+ **WTForms**
+ **Flask SQLalchemy**

## Installation

Voraussetzungen: Python 3.10 oder neuer

1. Repository clone und in den Ordner wechseln

```bash
git clone https://github.com/gunsnowIRL/HWR_Full_Stack_Development.git
cd HWR_Full_Stack_Development
```

2. Venv anlegen und aktivieren

MacOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:
```bash
py -m venv venv
venv\Scripts\Activate.ps1
```

3. Requirements insttallieren
```bash
pip install -r requirements.txt
```

4. (optional, nach einchecken der prafi.sqlite nicht mehr nötig):
DB mit Testdaten neu anlegen / Zurücksetzen vonn instance/prafi.sqlite
```bash
flask init-db
```
Achtung: Danach gibt es nur noch die Testzugänge, die sich in der db.py finden (kontakt@muster-gmbh.de, jobs@beispiel-ag.de, max@stud.hwr-berlin.de jeweils mit Passwort test1234). Für den Happy Path ist tdieser Schritt nicht nötig. 

5. App starten
```bash
flask run
```
Im Browser http://127.0.0.1:5000 öffnen


## Unsere Testzugänge:

Passwort für alle Testkonten: **test1234**
### Unternehmen
| Rolle | E-Mail |
|---|---|
| Unternehmen 1 | prafi-seed-firma1@example.com |
| Unternehmen 2 | prafi-seed-firma2@example.com |
| Unternehmen 3 | prafi-seed-firma3@example.com |
| Unternehmen 4| kontakt@muster-gmbh.de |
| Unternehmen 5| jobs@beispiel-ag.de |

### Studenten
| Rolle | E-Mail |
|---|---|
| Student 1 | prafi-seed-student1@stud.hwr-berlin.de |
| Student 2 | prafi-seed-student2@stud.hwr-berlin.de |
| Student 3 | prafi-seed-student3@stud.hwr-berlin.de |
| Student 4 | max@stud.hwr-berlin.de|




## Happy Path

1. Als Unternehmen anmelden (s. Tabelle oberhalb)
2. Unter http://127.0.0.1:5000/unternehmen/stellen/ eine neue Stelle anlegen
3. Als Studierende/r anmelden (s. Tabelle oberhalb)
4. Auf "Profil", "Profil bearbeiten" --> Lebenslauf einstellen und speichern
5. Auf die Startseite (http://127.0.0.1:5000/) gehen und mit dem Filter nach Ort filtern
6. Stelle öffnen und Details ansehen
7. "Bewerben" und "Bewerbung absenden"
8. Ausloggen, wieder als Unternehmen einloggen (s. Tabelle oben)
9. Unter "Bewerbungen" die Bewerbung ansehen und auf "Einladen" klicken
10. Wieder ausloggen und als Studierende/r (s. Tabelle oben) einloggen
11. Unter "Meine Bewerbungen" den Status "eingeladen" undn den Mail-Link zum Unternehmen ansehen

## REST-API

| Methode | Pfad | Beschreibung |
|---|---|---|
| GET | /api/stellen/ | Alle aktiven Stellen als JSON. Filter kombinierbar: ?location=Berlin&employment_type=Pflichtpraktikum&study_program=1. Suche in Titel, Beschreibung und Ort: ?q=z.B.Berlin |
| GET | /api/stellen/<id> | Eine aktive Stelle als JSON, sonst 404 mit {"fehler": "Stelle nicht gefunden"} |

## Refinements since Submission
[List (a) which refinements or improvements you have promised during Oral Examination and (b) to which extent you managed to implement them with the Refined Submission (and reasons for deviations, if any).]
