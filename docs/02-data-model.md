[← Documentation Home](README.md)

# Data Model

## Overview

PraFi speichert Benutzerkonten, Studierenden- und Unternehmensprofile, Stellenanzeigen, Studiengänge, Favoriten sowie Bewerbungen.

Die Plattform unterscheidet zwischen zwei Nutzergruppen: Studierenden und Unternehmen. Beide nutzen dieselbe Tabelle für die Anmeldung, während die jeweiligen Profildaten in separaten Tabellen gespeichert werden.

Unternehmen können Stellenanzeigen erstellen und verwalten, während Studierende nach passenden Stellen suchen und sich auf diese bewerben können. Studiengänge dienen dabei als gemeinsame Referenz und ermöglichen das Filtern von Stellenanzeigen.

## Entity-Relationship Diagram

```mermaid
erDiagram

    users {
        int id PK
        string email UK
        string password_hash
        string role
    }

    study_programs {
        int id PK
        string name UK
    }

    student_profiles {
        int user_id PK, FK
        int study_program_id FK
        string username
        string phone_number
        int semester
        string linked_in_url
        string bio_text
        string avatar
        string documents
    }

    company_profiles {
        int user_id PK, FK
        string company_name UK
        string industry
        string company_description
        string logo_url
        string website_url
    }

    job_posts {
        int id PK
        string title
        text description
        int company_id FK
        text requirements
        string employment_type
        datetime created_at
        datetime updated_at
        float salary
        string website_link
        int duration_months
        int study_program_id FK
        string location
        string status
    }

    liked_job_posts {
        int id PK
        int student_id FK
        int job_post_id FK
    }

    applicants {
        int id PK
        int student_id FK
        int job_post_id FK
        datetime application_date
        string status
        string cv_url
    }

    users ||--o| student_profiles : has
    users ||--o| company_profiles : has

    study_programs |o..o{ student_profiles : includes
    study_programs ||..o{ job_posts : categorizes

    company_profiles ||..o{ job_posts : publishes

    student_profiles ||..o{ liked_job_posts : saves
    job_posts ||..o{ liked_job_posts : appears

    student_profiles ||..o{ applicants : submits
    job_posts ||..o{ applicants : receives


```

## Entities and Relationships

### Benutzer und Rollen:

Die Tabelle `users` enthält die Daten, die für beide Nutzergruppen benötigt werden. Dazu gehören die E-Mail-Adresse, das Passwort in gehashter Form und die Rolle (student oder company). Die E-Mail-Adresse wird sowohl für die Anmeldung als auch für die spätere Kontaktaufnahme verwendet. Bei der Registrierung von Studierenden wird zusätzlich geprüft, ob es sich um eine HWR-E-Mail-Adresse mit der Endung @stud.hwr-berlin.de handelt.

Da Studierende und Unternehmen unterschiedliche Profilinformationen benötigen, wurden mit `student_profiles` und `company_profiles` zwei separate Tabellen erstellt.

Beide Tabellen verwenden die `user_id` sowohl als Primär- als auch als Fremdschlüssel. Dadurch ist jedes Profil einem Benutzerkonto zugeordnet und benötigt keine zusätzliche ID. Dass ein Benutzerkonto entweder ein Studierenden- oder ein Unternehmensprofil besitzt, aber nicht beide gleichzeitig, lässt sich mit der Syntax von Mermaid nicht direkt abbilden.

Welches Profil bei der Registrierung erstellt wird, hängt von der jeweiligen Benutzerrolle ab. Der Zugriff auf geschützte Funktionen wird ebenfalls anhand der Rolle oder des zugehörigen Profils geprüft.

### Stellenanzeigen:
Die Tabelle `job_posts` bildet die von Unternehmen veröffentlichten Stellenanzeigen ab. Jede Stellenanzeige ist einem Unternehmensprofil und einem Studiengang zugeordnet.

Die Zuordnung zu einem Studiengang dient insbesondere der Filterung innerhalb der Stellensuche. 

Nicht mehr aktuelle Stellenanzeigen werden nicht aus der Datenbank gelöscht, sondern mithilfe des Attributs `status` archiviert. Dadurch bleiben bereits eingegangene Bewerbungen erhalten und Unternehmen haben die Möglichkeit, archivierte Stellenanzeigen wiederherzustellen. In der Stellensuche werden ausschließlich aktive Stellenanzeigen angezeigt.

### Studiengänge:
Die Tabelle `study_programs` dient der zentralen Verwaltung der Studiengänge. Dadurch müssen die Bezeichnungen der Studiengänge nicht mehrfach in unterschiedlichen Tabellen gespeichert werden.

Bei der Erstellung einer Stellenanzeige muss ein Studiengang ausgewählt werden, damit die Stelle entsprechend eingeordnet und in der Stellensuche gefiltert werden kann.

### Bewerbungen:
Die Tabelle `applicants` bildet die Interaktion zwischen Studierenden und Unternehmen ab.

Neben der Zuordnung zwischen Studierendenprofil und Stellenanzeige werden das Bewerbungsdatum, der Bewerbungsstatus und der Link für den Lebenslauf gespeichert.

Studierende können ihre eingereichten Bewerbungen sowie deren Status in der Bewerbungsübersicht einsehen. Unternehmen erhalten eine Übersicht über die eingegangenen Bewerbungen mit dem jeweiligen Bewerbungsdatum und einem Link zum Lebenslauf.

Neue Bewerbungen erhalten zunächst den Status `pending`. Unternehmen können Studierende anschließend einladen (`invited`) oder ablehnen (`rejected`).

### Favoriten:

Die Tabelle `liked_job_posts` ermöglicht es Studierenden, interessante Stellenanzeigen für eine spätere Betrachtung zu speichern.

Studierende können Stellenanzeigen zu ihren Favoriten hinzufügen, diese in einer separaten Übersicht einsehen und wieder entfernen.

Archivierte Stellenanzeigen bleiben weiterhin in der Favoritenübersicht erhalten, werden jedoch als nicht mehr verfügbar gekennzeichnet.

### Kontakt zwischen beiden Seiten:

Für die Kommunikation zwischen Studierenden und Unternehmen wird kein internes Nachrichtensystem verwendet. Stattdessen erfolgt die Kontaktaufnahme per E-Mail über die in der Tabelle `users` hinterlegten E-Mail-Adressen.

Unternehmen können Studierende über die Bewerbungsübersicht kontaktieren. Studierende erhalten diese Möglichkeit, sobald sie eine Einladung vom Unternehmen erhalten haben.

## Related Design Decisions

- [01: Bestimmung der Datenbankmodelle für Benutzer und Profile](design-decisions/dd-01.md)
- [04: Archivieren statt Löschen von Stellenanzeigen](design-decisions/dd-04.md)
- [05: Einsatz von Flask-WTForms](design-decisions/dd-05.md)
- [08: Tabelle messages entfernt](design-decisions/dd-08.md)
- [09: Statuswerte von applicants](design-decisions/dd-09.md)
- [10: Liked_Job_Posts](design-decisions/dd-10.md)