# Stand

**Zuletzt:** 24.12.2026. Ausführlicher Verlauf: `STAND-Verlauf.md` (nur bei Bedarf lesen).

## Fortschritt

| LB | Heft | Stand |
|---|---|---|
| 01 Unternehmensführung | 24 S., 63 Aufgaben | fertig, geprüft, online vorbereitet. Es fehlt die Durchsicht der Lehrkraft |
| 02 Anlagenbereich | 37 S., 111 Aufgaben | fertig, geprüft, korrigiert, online vorbereitet |
| 03 Finanzierung | 34 S., 96 Aufgaben | fertig, geprüft, korrigiert, online vorbereitet |
| 04 Kapitalanlage | 30 S., 76 Aufgaben | fertig, geprüft (Viktor, Noah), korrigiert, online vorbereitet. Die Korrekturen selbst hat niemand gegengelesen |
| 05 Forderungen | – | nur Konzept (28 S., Kritik eingearbeitet) |

Obergrenzen Heftseiten: LB 01 25, LB 02 39, LB 03 41, LB 04 39 (kürzer erwünscht), LB 05 28.

## Als Nächstes (zurzeit läuft kein Agent)
1. **LB 05 Forderungen** nach `LB 05/Konzept.md` und `Abgleich.md` bauen, mit frischen Agenten: Erarbeitungen (Mara oder Simon, Opus high), dann Übungen und Zusammenfassungen (Paula oder Lukas, Sonnet medium), dann Fachprüfung und Schülersicht parallel, dann Korrektur. Ablauf und Aufträge haben sich bei LB 04 bewährt.
   - Den Prüfern sagen: Firmennamen per Websuche prüfen, Wörter und Regeln suchen, die erst nach der Aufgabe vorkommen, und Hilfen, die den Fehler schon nennen.
   - Falle: Text nach einer `Lösung:`-Zeile verschwindet im selben Aufgabenteil.
   - Danach LB 05 unter `ONLINE` und `AUSWAHL` eintragen.
2. **HTML-Auswahl mit LB 04** im Browser durchsehen: gebaut, aber nicht angesehen (Diagramme in 4.4 sind Inline-SVG).
3. Kleinigkeiten an den Werkzeugen: festes Leerzeichen vor „%“; bei `bauen.py --nur` steht „Es fehlt nichts“ auch bei fehlender Voraussetzung.

## Von der Lehrkraft offen (nicht dringend)
- AP 2024 NT 2.3: Ist das Kursdiagramm in der Prüfung abgedruckt und der Kurs 8,00 € am 16. Februar ablesbar? Wenn nicht, entfallen die Verweise auf 2.4 (bei 4.5) und 2.5 (bei 4.6).
- Pushen: `git -C /home/claude/selbstlernheft push` und `git -C /home/claude/vibe-learning push origin main main:live`.
- LB 01 durchsehen, danach kommt der Stand von `beta` auf `main`.
- QR-Code von einem Ausdruck mit dem Handy testen.
- WR-Heft: eigenes Heft oder Zusatzteil (`WR/Inhalte aus BwR.md`)?

## Token sparen (Wunsch der Lehrkraft)
Die Organisation verbraucht am meisten, weil das ganze Gespräch bei jedem Schritt neu gelesen wird. Deshalb: neue Sitzung nach jedem größeren Abschnitt, Berichte sammeln, nur bei fertigen Bereichen oder Entscheidungen melden, Seiten als eine Übersicht mit niedriger Auflösung ansehen.

## Werkzeuge
- **Bauen:** `flock <Scratchpad>/chromium.lock nice -n 19 python3 werkzeuge/bauen.py --lb N` (`--nur ID,ID`, `--ohne`, `--lehrkraft`, `-o`). Ausgabe `LB 0N/Heft/Ausgabe/`, nicht in git. Inhalt je LB in `Heft/bereiche.json`. Der Umbruch ist ein Algorithmus (`umbruch-regel.js`).
- **HTML-Auswahl:** `python3 werkzeuge/auswahl.py` baut `werkzeuge/ausgabe/Heft zusammenstellen BwR 9 II.html`, enthalten sind die LB unter `AUSWAHL` in `einstellungen.py` (1 bis 4). Umbrüche von Hand, Merkkästen am Platz, am Abschnitts- oder Bereichsende, auch einzeln am Kasten und am Verweis. PDF speichern hat die Lehrkraft getestet. Nicht getestet: Firefox (letzte Fassung), Edge, Safari.
- **Kennzeichnung:** `> [!MERKE|zusammen|braucht=1.4.3, 1.4.4] Titel`, wenn eine Aufgabe den Merkkasten davor braucht. Feld `lehrplan` in `bereiche.json` für die Lehrplan-Reihenfolge.
- **Online-Lösungen:** Adresse `https://vl.nimals.de/heft/bwr9/#1.5.3-26`, steht auf Papier: nie ändern, veröffentlichte Nummern nicht neu vergeben (in der Beta noch erlaubt). Geprüfte Abschnitte unter `ONLINE` eintragen, committen, dann aus einem sauberen Klon von `beta` `werkzeuge/nach-vibe-learning.sh /home/claude/vibe-learning` laufen lassen und dort nur `pb_public/heft` committen. Andere Dateien dort (z. B. `access_aufgaben`) gehören der Lehrkraft.
- **AP-Volltexte:** Skill `bwr-ap-lehrplan-mapping`, `scripts/show_ap.py 2023/NT 3 --ganz --loesung`.
- **Branches:** gearbeitet wird auf `beta`, nur Freigegebenes auf `main`. Commits ohne Nachfrage, Pushen macht die Lehrkraft.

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

- **24.12.2026:** LB 02 bis 05 zum Bau freigegeben, Reihenfolgen flexibel. WR-Inhalte in LB 04: siehe oben in `LB 04/Konzept.md`. Goldene Finanzierungsregel mit einer Ungleichung und Kasten zur zweiten. Kein Satz „Merkkästen abdecken“ im Vorspann, dafür die Option in der HTML-Auswahl. Aufgabennummern: Lernbereich.Abschnitt.Aufgabe, ändern sich beim Abwählen nicht.
