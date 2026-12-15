[← Documentation Home](README.md)

# Glossar

## 1. Begriffe

Diese Begriffe verwenden wir einheitlich in App, Dokumentation und Code. Aufgenommen sind nur Begriffe, die in PraFi eine bestimmte Bedeutung haben oder für die es mehrere Bezeichnungen gab.

| Begriff | Bedeutung | im Code |
| :-- | :-- | :-- |
| Studierende | Nutzergruppe: Studierende der HWR Berlin, registriert mit einer `@stud.hwr-berlin.de`-Adresse | Rolle `student`, Modell `Students` |
| Unternehmen | Nutzergruppe: Firmen, die Stellenanzeigen veröffentlichen | Rolle `company`, Modell `Businesses` |
| Gast | Nicht eingeloggte Person. Sieht Stellenanzeigen, kann sich aber nicht bewerben | `current_user.is_authenticated` ist `False` |
| Bewerber | Studierende im Zusammenhang mit einer Bewerbung (Sicht des Unternehmens) | `application.student` |
| Stellenanzeige | Praktikumsangebot eines Unternehmens. In Tabellen und kurzen Texten auch „Stelle“ | Modell `JobPosts`, `stellen.py` |
| aktiv / archiviert | Status einer Stellenanzeige. Archiviert heißt ausgeblendet, nicht gelöscht, siehe [DD-04](design-decisions/dd-04.md) | `status` `active` / `archived` |
| Art der Anstellung | Art des Praktikums einer Stellenanzeige, z. B. Pflichtpraktikum | `employment_type` |
| Ort | Ort der Stellenanzeige | `location` |
| Vergütung | Monatliches Gehalt in Euro, optional | `salary` |
| Studiengang | Studiengang, für den eine Stellenanzeige gedacht ist, und Studiengang im Profil der Studierenden | `study_program_id` |
| Bewerbung | Bewerbung von Studierenden auf eine Stellenanzeige, immer mit Lebenslauf | Modell `Applicants`, `applications.py` |
| offen / eingeladen / abgelehnt | Status einer Bewerbung. „abgelehnt“ ist endgültig, siehe [DD-09](design-decisions/dd-09.md) | `pending` / `invited` / `rejected` |
| Lebenslauf | PDF, das Studierende im Profil hochladen. Pflicht für eine Bewerbung | Feld `documents`, `cv_url`, Ordner `static/documents_upload` |
| Favoriten | Stellenanzeigen, die sich Studierende gemerkt haben, siehe [DD-10](design-decisions/dd-10.md) | Modell `LikedJobPosts`, `favorites.py` |

## 2. Buttons und Navigation

Alle Buttons und Links mit eigener ID. `<id>` steht für die Nummer der jeweiligen Stellenanzeige bzw. Bewerbung.

| Text in der App | ID | Art | Funktion | Seite | Rolle | Ziel |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Startseite | `nav-home` | Navi-Link | öffnet die Übersicht aller aktiven Stellenanzeigen | Navigation | alle | `/` |
| Favoriten | `nav-favorites` | Navi-Link | öffnet „Meine Favoriten“ | Navigation | Studierende | `/favorites` |
| Meine Bewerbungen | `nav-my-applications` | Navi-Link | öffnet die eigenen Bewerbungen | Navigation | Studierende | `/my_applications` |
| Bewerbungen | `nav-received-applications` | Navi-Link | öffnet „Eingegangene Bewerbungen“ | Navigation | Unternehmen | `/received_applications` |
| Profil | `nav-profile` | Navi-Link | öffnet das eigene Profil | Navigation | Studierende, Unternehmen | `/student_profile` bzw. `/company_profile` |
| Login | `nav-login` | Navi-Link | öffnet die Anmeldung | Navigation | Gast | `/login` |
| Logout | `nav-logout` | Navi-Link | meldet ab | Navigation | Studierende, Unternehmen | `/logout` |
| Bewerben | `btn-job-post-apply` | Link | öffnet das Bewerbungsformular. Ohne Lebenslauf geht es zuerst ins Profil | Detailseite Stellenanzeige | Studierende | `/apply/<id>` |
| Bewerbung absenden | `btn-application-submit` | Formular-Button (POST) | sendet die Bewerbung ab | Bewerbungsformular | Studierende | `/apply/<id>` |
| Zu Favoriten hinzufügen | `btn-favorite-add` | Formular-Button (POST) | merkt die Stellenanzeige als Favorit | Detailseite Stellenanzeige | Studierende | `/favorites/add/<id>` |
| Aus Favoriten entfernen | `btn-favorite-remove` | Formular-Button (POST) | entfernt die Stellenanzeige aus den Favoriten | Detailseite Stellenanzeige | Studierende | `/favorites/remove/<id>` |
| Aus Favoriten entfernen | `btn-favorite-remove-<id>` | Formular-Button (POST) | entfernt die Stellenanzeige aus den Favoriten | Meine Favoriten | Studierende | `/favorites/remove/<id>` |
| Einladen | `btn-application-invite-<id>` | Formular-Button (POST) | setzt den Status auf „eingeladen“ (nur bei „offen“) | Eingegangene Bewerbungen | Unternehmen | `/change_status/<id>` |
| Ablehnen | `btn-application-reject-<id>` | Formular-Button (POST) | setzt den Status auf „abgelehnt“ | Eingegangene Bewerbungen | Unternehmen | `/change_status/<id>` |
| E-Mail schreiben | `btn-student-contact-<id>` | Link | öffnet eine E-Mail an den Bewerber, siehe [DD-08](design-decisions/dd-08.md) | Eingegangene Bewerbungen | Unternehmen | `mailto:` |
| E-Mail schreiben | `btn-company-contact-<id>` | Link | öffnet eine E-Mail an das Unternehmen, nur bei Status „eingeladen“ | Meine Bewerbungen | Studierende | `mailto:` |

## 3. Begriffe für geplante Funktionen

Diese Funktionen stehen in der [Product Discovery](product-discovery/03-solution-elements.md), sind aber noch nicht umgesetzt. Die Begriffe sind hier festgelegt, damit sie bei einer späteren Umsetzung einheitlich verwendet werden.

| Begriff | Bedeutung |
| :-- | :-- |
| Bewertung | Studierende bewerten nach dem Praktikum das Unternehmen. Andere Studierende sehen die Bewertung, gut bewertete Unternehmen erhalten die Auszeichnung „von Studierenden empfohlen“. Nicht „Favoriten“ nennen, da „Favoriten“ bereits für gemerkte Stellenanzeigen steht |
| Schwarzes Brett | Studierende veröffentlichen selbst, welches Praktikum sie suchen |