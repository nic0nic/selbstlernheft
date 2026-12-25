# Verlauf bis 24.12.2026 (Archiv, nur bei Bedarf lesen; aktuell ist STAND.md)

**Zuletzt:** 23.12.2026

## Erledigt
- `CLAUDE.md` und `PROMPT.md` angelegt, Grundsatzfragen geklärt (Antworten sind in `CLAUDE.md` eingearbeitet).
- BwR-Lehrpläne als Markdown in `BWR/Lehrplan/` (7–10 II, 7–8 IIIa; in 9 und 10 gibt es kein BwR in IIIa). Hinweise zu Pflicht und Auswahl stehen dort in der `README.md`.
- Lizenzen festgelegt: CC BY-SA 4.0 für Hefte, GPL-3.0-or-later für Code.
- `BWR/9II/Saitgig.md` mit Stammdaten, Bilanz, Geschäftspartnern und gemeinsamen Vorhaben, von der Lehrkraft freigegeben.
- Geschäftsjahr ist eine Variable `{{GJ}}` und wird erst in der HTML-Auswahl eingesetzt.

## Nächster Schritt
- Phase 1 läuft: Konzepte für LB 01 bis LB 03, danach LB 04 und LB 05, dann Kritik.

## Fortschritt

| LB | Thema | Konzept | Kritik | Freigabe | Heft |
|---|---|---|---|---|---|
| 01 | Unternehmensführung und Einkommen des Unternehmers | fertig (Jonas), 25 S. | eingearbeitet | Konzept am 23.12.2026 | „Geld des Unternehmers“ gebaut, wartet auf Durchsicht |
| 02 | Anlagenbereich | fertig (Greta), 39 S. | eingearbeitet | – | – |
| 03 | Möglichkeiten der Finanzierung | überarbeitet (Felix), 41 S. | eingearbeitet | – | – |
| 04 | Kapitalanlage | fertig (Clara), 37 S. | eingearbeitet | – | – |
| 05 | Ausfall und Bewertung von Forderungen | fertig (Anton), 28 S. | eingearbeitet | – | – |

## Entscheidungen der Lehrkraft (23.12.2026)
- **LB 05:** Eine Forderung gilt nach wiederholter Mahnung als zweifelhaft (wie AK9). Umsatzsteuerkorrektur bei Insolvenz wie in der AP, ohne Hinweis auf das abweichende Steuerrecht. Dass Saitgig selbst zu spät zahlt, kommt nur als Randkasten vor.
- **Umfang:** Lösungen zählen nicht mit und liegen digital bei. Zusammenfassung je Bereich.
- **Bau:** kein Prototyp vor einem fertigen, freigegebenen Lernbereich. Dann zuerst ein Bereich, danach gemeinsam anpassen.
- **LB 01:** Unternehmerlohn und Risikoprämie trennen. Alle drei Management-by-Konzepte knapp, dazu in der Übung ein Scherzkonzept („Management by Ping-Pong“, Mitarbeiter spotten): Schüler empfehlen ein besseres.
- **LB 02:** Degressive Abschreibung nur beschreiben. Skonto beim Anlagenkauf nicht buchen (AK9 nennt es nur im Schema, Conto nennt nur Rabatte).
- **LB 03:** Factoring aufteilen (LB 03 Liquidität, LB 05 Ausfallrisiko). Die drei umgestellten Zinsformeln (K, p, t) nebeneinander, damit die Parallelen sichtbar werden. In Übungen verschiedene Größen suchen lassen, Schwerpunkt wie in der AP.
- **LB 04:** Mieterträge mit 19 % Umsatzsteuer wie im Schulbuch, Fall ist ein Stellplatz (AP 2024 NT 7.1.2 nennt nur eine „Nettomiete“, keinen Steuersatz), steuerfreie Vermietung nur als Hinweis im Kasten. Tagesgeld zählt zu den Sichteinlagen. Ergebnis des Aktienfalls (152 € statt 715 €) bleibt.
- **LB 01:** Stabliniensystem kompakt als drittes System (Organigramm, Merkmal, je ein Vor- und Nachteil, eine Aufgabe, etwa eine Drittelseite), dafür an anderer Stelle kürzen. In der AP 2023–2025 kam es nicht vor, AK9 behandelt es.
- **LB 03:** Aufnahme eines stillen Gesellschafters = Beteiligungsfinanzierung. Der Konflikt mit AK9 steht in `BWR/9II/Abweichungen.md`.
- **LB 03:** Beide Reihenfolgen (kurzfristige Kredite oder Alternativen zuerst) sind möglich. Die Reihenfolge im Unterricht hatte nur mit einer Ex zu tun. Es bleibt beim Konzept: Kredite zuerst.
- **Praxisorientierte Maßnahme** (Lehrplan, z. B. Erkundung eines Kreditinstituts): kommt nicht ins Heft, auch kein „Bank-Check“ in LB 04.

## Noch zu beantworten
Zurzeit nichts.

## Festlegungen der Organisation (24.12.2026)
- Aufgabennummern: Lernbereich.Abschnitt.Aufgabe (z. B. 1.5.1), fest vergeben, ändern sich beim Abwählen nicht.
- Bausteine liegen unter `LB 0N/Heft/<ID>/` als `erarbeitung.md`, `uebungen.md` und Hilfen/Lösungen. Bauskript in `LB 0N/Heft/`.

## Als Nächstes
1. Erarbeitungen für „Geld des Unternehmers“ (Mara): fertig, 8 Seiten. Bauen: `python3 werkzeuge/bauen.py --lb 1`.
2. Bereich „Geld des Unternehmers“ komplett: Heft 13 Seiten, Hilfen und Lösungen 12, 35 Aufgaben. Kritik von Viktor und Emma eingearbeitet (`LB 01/Notes/`). Erste Rückmeldung der Lehrkraft steht als Regel in `CLAUDE.md`, **Mara arbeitet sie ein**. Vorher keinen weiteren Bereich beginnen. Ihre Rückmeldung als Regel in `CLAUDE.md` übernehmen.
3. LB 02 bis 05 der Lehrkraft zur Freigabe vorlegen. Der Abgleich ist fertig (`BWR/9II/Abgleich.md`), ohne offene Muss-Punkte.
4. Offen aus dem Abgleich: neun Kann-Punkte und eine Regel, was in der Zusammenfassung entfällt, wenn ein Abschnitt abgewählt ist. Vor der HTML-Auswahl klären.
5. Vor dem Bau von LB 03: Kaufpreis der Fräse in AP 2023 NT 3.2.5 im Original ansehen (77.610,00 € ist auch der Auszahlungsbetrag des Darlehens).
6. Vor dem Bau von LB 04: Beleg „Wertpapierabrechnung“ anlegen, Kursdiagramm zu AP 2024 NT 2.4 und 2.5 im Original prüfen.
7. **Online-Lösungen mit QR-Code** (Wunsch der Lehrkraft): Quelle und Bau nur hier im Repo, fertige Dateien kopiert ein Skript nach `vibe-learning/pb_public/` (Vorbild: `scripts/pockettype/nach-vibe-learning.sh`). Dort nie von Hand ändern, Lizenzhinweis CC BY-SA mitliefern. Feste Adressen je Aufgabe, zuerst „Hilfe“ und „Lösung“ als Knöpfe, ein QR-Code je Aufgabenblock (`qrencode`), abschaltbar. **Fertig und in `vibe-learning` auf `main` committet**, derzeit LB 01 komplett (1.1 bis 1.7). Neue Abschnitte nach der fachlichen Prüfung in `werkzeuge/einstellungen.py` unter `ONLINE` eintragen, committen, dann `werkzeuge/nach-vibe-learning.sh` laufen lassen und dort committen. **Adresse festgelegt (24.12.2026):** `https://vl.nimals.de/heft/bwr9/#1.5.3`, also `pb_public/heft/bwr9/`. Sie steht gedruckt auf Papier: nie ändern, veröffentlichte Aufgabennummern nicht neu vergeben. Bis zur Freigabe tragen Heft und Seite „Beta“, solange dürfen sich Nummern noch ändern. **Branches:** In `selbstlernheft` wird auf `beta` gearbeitet, nach Freigabe durch die Lehrkraft kommt der Stand auf `main`. In `vibe-learning` liegt die Lösungsseite direkt auf `main`. Online geht sie erst mit `git push origin main:live`, das macht die Lehrkraft.
8. **Bereich „Führung“ (LB 01):** von der Lehrkraft am 24.12.2026 zum Bau freigegeben, nach den neuen Regeln in `CLAUDE.md`. Erarbeitungen fertig (Mara, 8 Seiten mit Vorspann). Übungen und Zusammenfassung fertig (Paula), Heft LB 01 komplett mit 25 Seiten, kein Puffer. Viktor: 1 Muss, 6 Sollte (`LB 01/Notes/Kritik Heft Führung fachlich.md`). Emma: allein gut zu schaffen, fünf Stellen. Von Paula eingearbeitet, weiter 25 Seiten (`LB 01/Notes/Antwort auf Kritik Heft Führung.md`). Nachprüfung durch Viktor: druckreif. 1.1 bis 1.4 sind online freigegeben. **LB 01 ist damit fertig**, es fehlt die Durchsicht der Lehrkraft.
9. **LB 02 bis 05:** Die Lehrkraft ist am 24.12.2026 mit den geänderten Reihenfolgen einverstanden, solange sie im Heft Sinn ergeben (Vorlage `BWR/9II/Freigabe LB 02-05.md`). Erarbeitungen zu LB 02, Bereich „Vor dem Kauf“ (Simon): fertig, 9 statt 8,5 Seiten. Übungen und Zusammenfassung fertig (Lukas), Bereich komplett mit 15 Seiten samt Vorspann. Viktor: 0 Muss, 4 Sollte, 3 Kann, alle Zahlen richtig (`LB 02/Notes/Kritik Heft Vor dem Kauf fachlich.md`), noch nicht eingearbeitet und seine zwei Wortkorrekturen noch nicht gebaut. Als Nächstes Emma (zuerst 2.4), dann alles in einem Durchgang korrigieren.
10. **WR-Inhalte:** entschieden am 24.12.2026 (oben in `LB 04/Konzept.md`): Fonds und ETF nur als kurzer Kasten, Orderbuch nach WR, Inflation ein Satz. **LB 04 kann gebaut werden.**
11. **LB 03, Bereich „Kapital und Eigenfinanzierung“** (3.1 bis 3.3): komplett (Mara, Paula), 9 Seiten, mit Vorspann 10, Kasten zur zweiten Ungleichung eingebaut. Noch ungeprüft. Bei der Kritik beachten: Ohne Vorspann steht der Merkkasten 3.1 direkt unter 3.1.4. Der Kasten „Daraus folgt“ berührt in Merkkasten 3.1 die Zeile darunter, dort Abstand schaffen. Prüfen, ob die fremden Betriebe in 3.1.5 bis 3.1.7 nötig sind oder Saitgig reicht.
12. **Gemeinsames Bauskript** fertig (Simon): `python3 werkzeuge/bauen.py --lb N`, dazu `werkzeuge/heft.css` und `werkzeuge/vorspann.md`. Inhalt je Lernbereich steht in `LB 0N/Heft/bereiche.json`. Offen: Bei `--nur` steht „Es fehlt nichts“ auch dann im Vorspann, wenn eine Voraussetzung fehlt.
13. **LB 03, Bereich „Bankkredit“**: 3.4 Zinsrechnung fertig (Mara, 2 Seiten). Es fehlen 3.5 bis 3.7, Übungen und Zusammenfassung. Plan und Hinweise: `LB 03/Notes/Übergabe Bankkredit.md`.

**Wochenkontingent (24.12.2026):** bei 88 % keine neuen Agenten gestartet, alle laufenden haben abgeschlossen, nichts ist halbfertig. Nach dem Reset weiter mit: Emma für LB 02 „Vor dem Kauf“ (zuerst 2.4), Kritik einarbeiten (auch: Merkkasten 2.1 verrät bei aufgeschlagenem Heft Antworten zu 2.1.2 bis 2.1.5), Prüfung LB 03 Bereich 1, Rest von LB 03 Bereich 2. Danach LB 02 und LB 03 an die neuen Regeln anpassen (Rolle „Mitarbeiter“, ohne Hilfe lösbar, Umbrüche). Vor der Freigabe von LB 02: AfA-Auszug und degressive Abschreibung an den amtlichen Quellen prüfen.

**Rückmeldung der Lehrkraft zu LB 01 (24.12.2026):** als Regeln in `CLAUDE.md`. **Läuft (nach dem Reset):** LB 01 ist überarbeitet (Nele), 24 Seiten, Umbruchregel in `werkzeuge/umbruch-regel.js` gilt für alle Hefte. Von Viktor nachgeprüft: online-reif, Lösungen übertragen. Bekannt in LB 01, im Standardheft vorerst so belassen und später in der HTML-Auswahl von Hand anpassbar: Bei 1.4 stehen die Abmachungen auf S. 9 und die Aufgabe auf S. 10 (Blättern), Lücken unten auf S. 16 und 17. LB 02 „Vor dem Kauf“ ist angepasst (Regeln, Viktor, amtliche Quellen) und von Emma ohne Hilfen durchgearbeitet: alles lösbar. Simon hat ihre fünf Stellen eingearbeitet und Bereich 2 „Kauf und Jahresende“ (2.5 bis 2.8) geschrieben, Heft LB 02 jetzt 23 Seiten. Übungen und Zusammenfassung dazu fertig (Lukas), Heft LB 02 jetzt 27 Seiten, Bereich 2 noch ungeprüft. Bereich 3 „Rund um die Anlagen“ (2.9 bis 2.12): Erarbeitungen fertig (Simon), Heft LB 02 jetzt 34 Seiten. Übungen und Zusammenfassung fertig (Lukas): **LB 02 ist komplett geschrieben, 37 Seiten, 112 Aufgaben.** Viktor zu 2.5 bis 2.12: 0 Muss, 3 Sollte, 5 Kann (`LB 02/Notes/Kritik Heft 2.5 bis 2.12 fachlich.md`), Emma: alles machbar, rund 5¼ Stunden (`… Schülersicht.md`). **Läuft:** Simon arbeitet beides ein, samt `braucht=` und Feld `lehrplan`. Danach LB 02 in die HTML-Auswahl, LB 02 und LB 03 online freigeben und nach vibe-learning übertragen. LB 03: 3.1 bis 3.7 geschrieben (Mara), Paula schreibt Übungen und Zusammenfassung zu „Bankkredit“. Danach: LB 01 kurz prüfen und online übertragen, Viktor und Emma für LB 03 Bereich 1 und 2, Lukas für LB 02 Bereich 2, Mara für LB 03 Bereich 3.

**AP-Nachtermine geklärt (Volltext im Skill `bwr-ap-lehrplan-mapping`, keine PDFs nötig):** 2023 NT 3.2.5 rechnet laut Lösungsvorschlag mit 77.610,00 € (Auszahlungsbetrag), 7 Jahren und 7 Monaten = 6.467,50 €. 2024 NT 2.4: 500 Aktien zu 8,00 € + 1 % Spesen, 1500 WP an 2800 BK 4.040,00 €. 2024 NT 2.5: Belegauszug „Wertpapierabrechnung“, 2800 BK 5.073,75 € an 1500 WP 4.040,00 € und 5650 EAWP 1.033,75 €.

**HTML-Auswahl:** neue Vorgabe „Seitenumbrüche von Hand“ in `CLAUDE.md`. **Läuft:** Nils baut eine erste Fassung mit LB 01. Merkkästen der Zusammenfassung entfallen, wenn alle ihre Abschnitte abgewählt sind.

**LB 03, 3.1 bis 3.7:** Viktor: 0 Muss, 4 Sollte, 5 Kann, alle Zahlen richtig (`LB 03/Notes/Kritik Heft 3.1 bis 3.7 fachlich.md`). Umbrüche in der Lösungsdatei macht Nils, den Rest arbeitet Paula ein (neue Übung 3.7.9 zum Festdarlehen), sobald ein Platz frei ist. Danach Emma.

**LB 03, Bereich „Kurzfristige Kredite und Alternativen“** (3.8 bis 3.11): Erarbeitungen fertig (Mara), Heft LB 03 jetzt 31 Seiten. Ein Bereich mit einer Zusammenfassung statt zwei wie im Konzept. Paula hat Viktors Kritik zu 3.1 bis 3.7 eingearbeitet und Übungen und Zusammenfassung geschrieben: **LB 03 ist komplett, 34 Seiten, 96 Aufgaben.** Viktor zu 3.8 bis 3.11: 0 Muss, 2 Sollte, 3 Kann (`LB 03/Notes/Kritik Heft 3.8 bis 3.11 fachlich.md`), noch nicht eingearbeitet. Emma: ohne Hilfe alles lösbar, rund 7¾ Stunden, acht Stellen (`LB 03/Notes/Kritik Heft Schülersicht.md`). Beides ist eingearbeitet (Paula), Pause-Zeilen nach 3.3, 3.5, 3.6 und 3.9. Hauptproblem in allen Heften: Merkkästen liegen offen neben Aufgaben, in denen die Regel gefunden werden soll. Lösung laut Lehrkraft: kein Satz im Vorspann, sondern in der HTML-Auswahl die Option, Merkkästen ans Ende des Abschnitts oder des Bereichs zu verschieben, auch einzeln, mit Verweis und Seitenzahl (Nils). **LB 04:** Bereich A „Geld anlegen“ (4.1 bis 4.3): Erarbeitungen fertig (Mara, 8 Seiten), **läuft:** Übungen (Lukas; ab 4.1.8, 4.2.6, 4.3.6, noch nicht geübt sind Einlagearten, Leerstand, Miete brutto/netto und mehrere Monate, Kreisdiagramm, Geschäftsfall zum Buchungssatz). **Läuft:** Mara schreibt 4.4 bis 4.7. Für die HTML-Auswahl: 3.11.5 bis 3.11.7 brauchen teils 3.6, 3.7, 3.9.

**HTML-Auswahl (24.12.2026):** erste Fassung mit LB 01 fertig (Nils): `python3 werkzeuge/auswahl.py` baut `werkzeuge/ausgabe/Heft zusammenstellen BwR 9 II.html`, enthaltene LB unter `AUSWAHL` in `einstellungen.py`. Umbrüche von Hand, Merkkästen am Platz, am Abschnittsende oder am Bereichsende, auch einzeln. Kennzeichnung in der Quelle: `> [!MERKE|zusammen|braucht=1.4.3, 1.4.4] Titel`. Noch zu tun: Kennzeichnung in LB 02 und 03, Feld `lehrplan` in `bereiche.json`, dann LB 02 und 03 aufnehmen. Nicht getestet: Druckdialog, Firefox (letzte Fassung), Edge, Safari.
LB 03 ist korrigiert (Paula) und in der HTML-Auswahl enthalten.
