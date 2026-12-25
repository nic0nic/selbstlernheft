# Kritik Kürzung LB 02, fachlich

> **Umgesetzt (Paula, 25.12.2026):** S1 bis S5, K1 (Darum geht es, Bleistift und Lineal in einem Punkt), K3 (2.4.5 jetzt mit „Entscheide“, neue Werte: A 200,00 € günstiger), K5, K8. **Offen:** M1 (Otto). **Nicht umgesetzt:** K2 (Hinweis auf Merkblätter müsste davon abhängen, ob sie im Heft sind), K4 (so freigegeben), K6 (Umbruchregel gilt für alle Hefte), K7 (Seite voll).

Konrad, 25.12.2026. Geprüft: Commit 11caa09 gegen 93b891a, Kürzungsplan mit Freigabe, PDFs von 22:59 Uhr (Heft 30 Seiten als Bild, Heft mit Z-Aufgaben 36 Seiten, Hilfen und Lösungen, Merkblätter), Rückmeldungen der Lehrkraft, AP-Originale.

**Urteil:** Die Kürzung ist sauber. Keine Aufgabe ging verloren, keine Buchung und kein Betrag ist falsch. Im Heft selbst gibt es kein Muss, vor der Ausgabe aber eines bei den Online-Lösungen.

## Muss

**M1. Online-Lösungen und HTML-Auswahl haben noch die alten Nummern.** `werkzeuge/ausgabe/heft/bwr9/lb2.js` (22:36 Uhr) und die Kopie in `~/vibe-learning/pb_public/heft/bwr9/` (22:42 Uhr) sind älter als die Kürzung (ab 22:53 Uhr). Sie enthalten noch 2.4.13, 2.4.14, 2.8.9, 2.8.10, 2.12.7 und 2.12.8 und keine Z-Aufgaben. Dasselbe gilt vom Zeitstempel her für „Heft zusammenstellen BwR 9 II.html“ (22:40 Uhr).
- Folge: Wer im neuen Heft den QR-Code bei 2.4.5 (Hobelmaschinen) scannt, bekommt die Lösung zum Hochdruckreiniger. Betroffen sind 2.1, 2.2, 2.4, 2.6, 2.7, 2.8 und 2.12.
- Vorschlag: nach den letzten Korrekturen `loesungen-web.py` und `auswahl.py` neu laufen lassen, nach vibe-learning übertragen, erst dann das Heft ausgeben. Kein Platzbedarf. Den Stand auf dem Server habe ich nicht geprüft.

## Sollte

**S1. S. 26, Merkkasten 2.9: Der Grund für die Vorsteuer beim Notar fehlt.** Gestrichen wurde „denn nur seine Rechnung enthält Umsatzsteuer“. Auf S. 25 steht „Du buchst also keine Vorsteuer“, auf S. 26 „Vorsteuer gibt es nur beim Notar“. Ohne Grund wirkt das wie ein Widerspruch, und 2.9.8 C fragt genau danach.
- Neu: „Alle Nebenkosten bezahlt der Käufer. Vorsteuer nur beim Notar, nur er berechnet Umsatzsteuer.“ Etwa gleich lang, bleibt voraussichtlich einzeilig.

**S2. S. 26, Merkkasten 2.9: Das Wort Aktivierung fehlt.** Es stand vorher hier und kommt jetzt im Pflichtweg nur noch auf S. 16 vor. AP 2024 HT 8.2.2 C, darunter als „Jetzt lösbar“ genannt, fragt nach „aktivierungspflichtigen Anschaffungsnebenkosten“.
- Neu: „Aktiviere sie auf den Anlagekonten.“ statt „Buche sie auf die Anlagekonten.“ Vier Zeichen mehr, die Zeile hat Platz.

**S3. S. 26, Aufgabe 2.10.2: Der Vergleich mit dem Gewinn ist verschwunden.** Früher: „Auf dem Bankkonto bleibt mehr übrig, als der Gewinn beträgt.“ Jetzt sagt nur noch die Lösung, dass das Ergebnis der ersten Spalte der Gewinn ist. „Mehr übrig“ hat kein Gegenstück.
- Neu: „Nenne die Zeile, durch die auf dem Bankkonto mehr bleibt als der Gewinn. Berechne, wie viel mehr.“ Etwa gleich lang.

**S4. S. 17, Merkkasten 2.5: Die Girocard kommt im Pflichtweg nicht mehr vor.** Sie stand nur in der alten 2.8.8, jetzt Z 2.8.5. AP 2023 HT 4.5 (auf S. 23 als „Jetzt lösbar“) ist ein Kassenbeleg mit Girocard.
- Neu: „Zahlt Saitgig sofort, steht im Haben `2800 BK` (Überweisung, Girocard) oder `2880 KA` (bar).“ Bleibt eine Zeile.

**S5. S. 14, Aufgabe 2.4.9 b): „gerundet“ fehlt.** „Berechne die Zeit auf zwei Stellen nach dem Komma“ lässt auch 2,67 zu, die Lösung ist 2,68.
- Neu: „Berechne die Zeit und runde auf zwei Stellen nach dem Komma.“ Etwas länger, die Zeile ist fast voll. Dafür „Fülle in Aufgabe 2.4.8“ zu „Fülle in 2.4.8“ kürzen.

## Kann

- **K1. S. 1:** Der rote Faden des Bereichs („Jakob will investieren: …“) steht jetzt als sechster von acht Punkten zwischen Arbeitshinweisen und geht unter. Als ersten Punkt setzen oder mit „**Darum geht es:**“ beginnen. „Lege zusätzlich Bleistift und Lineal bereit“ gehört zum zweiten Punkt.
- **K2. S. 1:** Das Heft sagt nirgends, dass es Merkblätter zum Lernen gibt. Auf S. 1 ist unten Platz für „Zum Wiederholen gibt es Merkblätter, eine Seite je Bereich.“ Nur einsetzen, wenn sie nicht im Heft sind.
- **K3. S. 12, Aufgabe 2.4.5:** Nach der Tabelle fehlt ein Ergebnis. Die Aussage, dass A um 250,00 € günstiger ist, steht nur noch in Lösung Z 2.4.5. Aufgabe: „Ergänze die Tabelle und unterstreiche das günstigere Angebot.“ Lösung um „Angebot A ist um 250,00 € günstiger“ ergänzen.
- **K4. S. 26, Aufgabe 2.9.6:** Ohne Z-Aufgaben steht ein einzelnes „a)“ da. Die Lehrkraft hat das so freigegeben. Wer es ändern will, macht den Grundbuch-Teil zu einer eigenen Z 2.9.6, wie bei Z 2.4.5.
- **K5. S. 17, Aufgabe 2.5.8:** „nicht zu den AK“ ausschreiben: „nicht zu den Anschaffungskosten“ (Regel aus der Rückmeldung zu LB 02, war schon vorher so). Vorher prüfen, ob die Aufgabe bei drei Zeilen bleibt.
- **K6. Heft mit allen Z-Aufgaben:** S. 27 enthält nur 2.8.8, S. 22 beginnt mit dem „Jetzt lösbar“ von 2.6. Die AP-Zeile sollte bei der letzten Aufgabe bleiben (`umbruch-regel.js`). Das Standardheft ist nicht betroffen.
- **K7. S. 16:** Unter der Buchungszeile 2.5.4 folgt die nächste Überschrift sehr dicht. Lesbar, 1 bis 2 mm mehr wären schöner, die Seite ist aber voll.
- **K8. Kürzungsplan, Tabelle „Genug AP-Übung“:** AP 2023 NT 3.2.5 streichen. Die Aufgabe gehört laut Recherche zu LB 03 und steht zu Recht nicht in `bereiche.json`.

## Geprüft und in Ordnung

- **Vollständigkeit:** 96 normale und 17 Z-Aufgaben. Aus 111 alten wurden 113, weil 2.4.11 und 2.10.4 geteilt sind. Dazu kommen drei Teilpunkte mit z (2.8.7 z1 und z3, 2.10.6 z4) und 2.9.6 z1. Zuordnung wie in der Tabelle des Plans, Nummern lückenlos. Freigabe eingehalten: 2.8.8 und 2.9.6 a) sind normal, eine Teilaufgabe 2.8.6 b) gibt es nicht.
- **Hilfen und Lösungen:** Jede Aufgabe hat ihre Lösung, jede Hilfe ihre Aufgabe, in beiden Fassungen. Im Standard erscheinen keine Z-Reste. Alle Verweise auf Aufgaben und Abschnitte stimmen.
- **Pflichtweg:** Keine normale Aufgabe braucht ein Z-Ergebnis. 2.7.5 und 2.7.7 sind mit dem Kasten „Erinnerungswert“ lösbar, 2.8.4 und 2.8.5 mit dem ergänzten Kasten zu GWG.
- **Zahlen:** neue Zeile in 2.10.1 (1.144.000,00 €), Rechnung 2.8.6 (1.890,00 + 359,10 = 2.249,10 €), 2.6.6, 2.4.5, 2.4.9, 2.8.4, 2.8.8 und 2.9.6 a) nachgerechnet.
- **Lehrplan:** Alle Inhalte von LB 2 kommen im Pflichtweg vor. Dünn ist die Bedeutung der Sachanlagen für die Fertigung: nur ein Satz auf S. 3, die Aufgabe dazu ist Z 2.1.8. Die AP fragt danach nicht.
- **AP-Verweise:** Alle passen noch zum Abschnitt. Im Original nachgelesen: 2023 HT 4.4 und 4.5, 2024 HT 4.5 und 8.2, 2024 NT 5.2 und 5.3.2, 2025 HT 4.1 und 4.3, 2025 NT 2.2 und 2.3. S2 und S4 machen zwei davon sicherer. Bei 2023 HT 6.4 fehlt der Beleg im Skill, dort lag nur der Lösungsvorschlag vor.
- **Rückmeldungen der Lehrkraft:** weiter umgesetzt, unter anderem Zettel, drei Arten, Grafik mit Infoblock, Bruchschreibweise, Kapitalbindung mit Tabelle in der Hilfe, Merkkasten nach Teil A, Hinweis zum Verkaufspreis, Monate in 2.6.4, keine Linien hinter Kreiszahlen, 3 % beim Gebäude, keine Kontrollzahlen. Einzige Abweichung: K5.
- **Optik:** kein Überlauf, keine Überschrift allein am Seitenende, Schreibplatz reicht. Voll, aber gut lesbar sind S. 14, 16, 21, 23, 25 und 26.
