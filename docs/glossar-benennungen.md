[← Documentation Home](README.md)

# Glossar: Benennungen

[Legt fest, wie Begriffe in der Oberfläche, im Code und in der Datenbank heißen.]

## Datenobjekte

| Begriff in der App | Bedeutung | Klasse (Python) | Tabelle (Datenbank) |
|---|---|---|---|
| Konto | Login-Daten und Rolle einer Person | `User` | `users` |
| Studierendenprofil | Angaben eines Studierenden, z.B. Name, Semester, Lebenslauf | `Students` | `student_profiles` |
| Unternehmensprofil | Angaben eines Unternehmens, z.B. Firmenname, Branche, Website | `Businesses` | `company_profiles` |
| Studiengang | Studiengang der HWR Berlin, z.B. Wirtschaftsinformatik | `StudyProgram` | `study_programs` |
| Stelle | Praktikumsangebot eines Unternehmens | `JobPosts` | `job_posts` |
| Gespeicherte Stelle | Stelle, die sich ein Studierender gespeichert hat | `LikedJobPosts` | `liked_job_posts` |
| Bewerbung | Bewerbung eines Studierenden auf eine Stelle | `Applicants` | `applicants` |
| Nachricht | Nachricht zwischen zwei Konten | `Message` | `messages` |