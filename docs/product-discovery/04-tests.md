# Tests

## Übersicht

| # | Datum | Art | Wer testet | Was getestet | Ergebnis |
| :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | 09.11.2026 | Bewertung des Assignments | Prof | Value Proposition, UI-Scribbles, Happy Path | Nicht bestanden, weil UI-Screens nicht als Datei im Folder ersichtlich waren. Links waren da, aber optisch schlecht sichtbar. Am selben Tag behoben |
| 2 | 09.12.2026 | Interner Test | Yasin | Registrierung, Login, Profil bearbeiten | 3 Rückmeldungen an Kseniia (V1) |
| 3 | 12.12.2026 | Interner Durchlauf als Unternehmen, danach Discord-Call | Yasin, Kseniia, Mert | Unternehmensseite, Stellen anlegen, Startseite | Fehlerliste je Owner, [Issue 27](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/27), [Issue 28](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/28), [Issue 29](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues/29) |
| 4 | 14.12.2026 | Nutzertest 1 (Happy Path) | Testperson 1, Mitbewohner von Hannes, Durchführung Hannes | Ganzer Happy Path, Rolle Student und Unternehmen | 13 Beobachtungen, daraus Issues [#33 bis #42](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/issues) |
| 5 | 14./15.12.2026 | Nutzertest 2 | Testperson 2, Durchführung Kseniia | Ganze Seite | 3 positive, 3 negative Punkte |

---

## Raw Material

### Test 1: Feedback des Profs zum Assignment (09.11.2026)

"Bitte zur Re-Submission fixen: UI-Screens lokal in Repo verfügbar anstatt Figma-Link". Behoben in Commits [2a1990a](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/2a1990a), [aadad47](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/aadad47) und [8cd4464](https://github.com/gunsnowIRL/HWR_Full_Stack_Development/commit/8cd4464).

### Test 2: Interner Test Registrierung und Login (09.12.2026)

Kseniia bat das Team, Registrierung und Login auszuprobieren ("Auch gerne mal falsche Adresse verwenden"). Rückmeldung von Yasin, wörtlich gekürzt ([Screenshot 1](material/04-te/2026-12-09-teamtest-yasin-1.jpg), [2](material/04-te/2026-12-09-teamtest-yasin-2.jpg), [3](material/04-te/2026-12-09-teamtest-yasin-3.jpg)):

- "Auf der Startseite steht schon direkt Logout anstatt sowas wie 'Login / Register'"
- Auf der Login-Seite "steht nirgendwo, dass man sich registrieren kann". Vorschlag: Button zur Registrierung.
- Altes Bild und Dokument lassen sich im Profil nicht entfernen, nur ersetzen.

Reaktion: Kseniia schlug vor, die Registrierung zur Startseite zu machen (09.12., 11.12.). Der Punkt "Logout ohne Anmeldung" kam am 13.12. erneut auf. Derselbe Eindruck ("Startseite verwirrend") zeigte sich im Nutzertest am 14.12. wieder (Issue #33).

### Test 3: Interner Durchlauf als Unternehmen (12.12.2026)

Yasin hat die Seite als Unternehmen durchgeklickt. Ergebnis nach dem Discord-Call (Teamchat 12.12., 15:13), [Screenshot Fehler](material/04-te/2026-12-12-teamtest-fehler-unternehmensprofil.jpg), [Screenshot fremde Anzeigen](material/04-te/2026-12-12-teamtest-fremde-anzeigen.jpg):

- Kseniia (V1): Profildaten werden beim Anlegen einer Stelle nicht übernommen, Fehler beim Speichern des Unternehmensprofils. Kein Weg von der Startseite zu "Meine Stellen".
- Hannes (V3): Nicht alle Angaben (z. B. Gehalt) erscheinen auf der Startseite. Archivierte Stellen werden auf der Startseite angezeigt.

Daraus entstandene und geschlossene Issues (V3, Hannes): #27 Stelle-Detailseite erweitern, #28 Rausfiltern von bereits archivierten Stellen aus der Startseite, #29 Filterung in API und Startseite erweitern. [Screenshot geschlossene Issues](material/04-te/2026-12-14-issues-geschlossen.png)

### Test 4: Nutzertest 1, Happy Path (14.12.2026)

**Aufbau**

- Testperson: Mitbewohner von Hannes, nicht im Modul, nicht im Team.
- Hannes hat den Happy Path kurz beschrieben. Danach hat die Testperson ihn ohne weitere Hilfe selbst durchlaufen.
- Gerät: Laptop von Hannes, lokaler Stand der App.
- Notizen: Hannes, während des Tests. [Notizen als Bild](material/04-te/2026-12-14-usertest-1-notizen.png)

**Beobachtungen (wörtlich aus den Notizen) und Issues**

| Beobachtung | Issue | Art |
| :-- | :-- | :-- |
| Startseite verwirrend | #33 | enhancement |
| Komisch, dass Passwort keine Sonderzeichen enthalten darf | #34 | enhancement |
| Keine Fehlermeldung bei falschem Passwort | #35 | enhancement |
| Komisch, dass man direkt ein Profilbild hat als Unternehmen | #36 | enhancement |
| Neue Stellenanzeige erstellen ist sehr versteckt | #37 | enhancement |
| Website: nur https:// angenommen, nicht einfach www, ist komisch | #38 | bug |
| Link zur Stellenanzeige auf Unternehmerseite führt nur zur allgemeinen Unternehmensseite | #39 | bug |
| Bewerben, wenn Profil nicht schlüssig ist, läuft durch, aber taucht dann nicht unter "Meine Bewerbungen" auf | #40 | enhancement |
| Es ist unklar, was benötigt wird, um sich zu bewerben | #40 | enhancement |
| Es gab einen Error, als mein Testuser ein Dokument als Lebenslauf hochladen wollte | #41 | bug |
| Fehlercode 2: im Pfad waren Double Backslashes zu sehen | #41 | bug |
| Suchmaske funktioniert nicht | #42 | bug |
| An einigen Stellen fehlt User Guidance | kein eigenes Issue | |

[Screenshot offene Issues](material/04-te/2026-12-14-issues-offen.png)

**Einordnung durch das Team (Teamchat 14.12.2026)**

- Zwei Punkte als dringend bis zur Abgabe eingestuft: Suche (#42) und Bewerbung mit Dokument (#40, #41).
- Vermutete Ursachen laut Hannes: fehlender Ordner beim Upload. Die Suche "hat einfach keiner von uns gemacht", das Suchfeld war nur HTML.
- Übrige Punkte: "hauptsächlich Kleinigkeiten, die wir für später im Kopf behalten können".

**Stand der Issues (Repo-Stand vom 15.12.2026):** Für #42 gibt es jetzt ein funktionierendes Suchfeld (`base.html`, `stellen.py`). Für #41 legt `auth.py` den Upload-Ordner jetzt selbst an (`os.makedirs`). Beide Issues mit Commit schließen und hier verlinken. Die übrigen Issues hier als offen mit kurzem Grund markieren.

### Test 5: Nutzertest 2 (Kseniia)

**Aufbau**

- Testperson: aus dem privaten Umfeld von Kseniia, nicht im Modul, nicht im Team.
- Kseniia und die Testperson sind die Seite gemeinsam durchgegangen. Ergebnis von Kseniia am 15.12.2026 an Hannes übermittelt. [Ergebnis als Bild](material/04-te/2026-12-15-usertest-2-ergebnis.png)

**Was gut ankam (wörtlich)**

- "Die Idee und Umsetzung mit den Features allgemein"
- "die Gestaltung und 'Begrenzung', dass die Studierenden bei der Suche sich im Endeffekt effizient auf die Suche der Praktika fokussieren"
- "und halt sonst das Übliche: Layout etc."

**Was man verbessern könnte (wörtlich) und Issues**

| Beobachtung | Issue |
| :-- | :-- |
| Stellenanzeigen Container haben unterschiedliche Größe | noch anlegen |
| wenn man sich bewerben möchte und noch kein CV hochgeladen hat, dann CV hochlädt, wird man nicht zurück zur Stellenanzeige umgeleitet | noch anlegen, verwandt mit #40 |
| von der Unternehmensseite konnte man das CV nicht aufmachen, was hochgeladen war | noch anlegen, evtl. verwandt mit #41 |

**Einordnung:** Der zweite und dritte Punkt betreffen wieder die Bewerbung, wie schon in Test 4. Der positive Punkt zur "Begrenzung" ist die erste Rückmeldung von außen, die unsere Value Proposition stützt (fokussierte Suche statt großer Jobportale). Es ist aber nur eine Person.

---

## Was wir aus den Tests ableiten

| Erkenntnis | Status |
| :-- | :-- |
| Eine Person von außen kommt nach kurzer Beschreibung grundsätzlich durch den Happy Path | **Beleg**, 1 Person (Test 4) |
| Einstieg und Startseite sind unklar (Logout ohne Anmeldung, kein Weg zur Registrierung) | **Beleg**, zweimal unabhängig beobachtet (Test 2 und Test 4) |
| Die Bewerbung ist der schwächste Schritt: unklare Voraussetzungen, Fehler beim Upload, kein Rücksprung nach dem CV-Upload, CV für Unternehmen nicht zu öffnen | **Beleg**, in beiden Nutzertests (Test 4 und Test 5) |
| Die fokussierte Suche nur nach Praktika wird als Vorteil wahrgenommen | **Schwacher Beleg**, 1 Person (Test 5) |
| Unternehmen finden "Stellenanzeige erstellen" schwer | **Beleg** (Test 3 und Test 4) |

## Lücken

- Nur zwei externe Tests, beide mit Personen aus dem privaten Umfeld des Teams. Kein Test mit einem echten Unternehmen.
- Die Tests prüfen die Bedienbarkeit (usable). Ob die App das Problem löst (desirable, z. B. "findet man schneller ein passendes Praktikum?"), wurde nicht getestet.
