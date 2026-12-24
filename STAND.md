# Stand

**Zuletzt:** 24.12.2026. Ausführlicher Verlauf: `STAND-Verlauf.md` (nur bei Bedarf lesen).

## Fortschritt

| LB | Heft | Stand |
|---|---|---|
| 01 Unternehmensführung | 24 S., 63 Aufgaben | fertig, geprüft, online vorbereitet. Es fehlt die Durchsicht der Lehrkraft |
| 02 Anlagenbereich | 37 S., 111 Aufgaben | Kritik von Viktor und Emma eingearbeitet (Simon). Die dabei neu geschriebenen Aufgaben sind noch ungeprüft |
| 03 Finanzierung | 34 S., 96 Aufgaben | fertig, geprüft, korrigiert, online vorbereitet |
| 04 Kapitalanlage | 24 S. | Erarbeitungen 4.1 bis 4.7 fertig (Mara), Übungen und Zusammenfassung nur zu 4.1 bis 4.3 (Lukas). Ungeprüft |
| 05 Forderungen | – | nur Konzept (28 S., Kritik eingearbeitet) |

Obergrenzen Heftseiten: LB 01 25, LB 02 39, LB 03 41, LB 04 39 (kürzer erwünscht), LB 05 28.

## Als Nächstes (zurzeit läuft kein Agent)
1. **Übungen und Zusammenfassungen LB 04, 4.4 bis 4.7** (Aufgabenentwickler/in): erste Nummern 4.4.5, 4.5.10, 4.6.8, 4.7.6. Dateien `zusammenfassung-boerse.md`, `zusammenfassung-aktien.md`.
   - Noch nicht geübt: Diagramme lesen, Text zu ETF auswerten (nur falls ohne eigene Fonds-Aufgabe sinnvoll, siehe Entscheidung im Konzept), Stückdividende aus der Gutschrift, Kette Kauf, Dividende, Verkauf mit gesuchtem altem Wert, Geschäftsfall formulieren, Schülerfehler finden, gemischtes Journal.
   - Verbrauchte Zahlen: 4.4 Kurse 18,00 → 18,90, 25,00 → 24,00, 80,00 → 81,60 €, Einbruch 20 % und 25 % zurück. 4.5: 100 zu 45,00, 200 zu 18,00, 200 zu 25,00, 40 zu 80,00 €, rückwärts 2.828,00 €, Dividende 0,45 €, Depotgebühr 36,00 €. 4.6: 200 Alpenquell zu 25,00, Isarwerk zu 18,00 €. 4.7: Theresa.
   - Falle: Text nach einer `Lösung:`-Zeile verschwindet im selben Aufgabenteil.
2. **Fachprüfung (Viktor oder Ines):** in LB 02 nur die neuen Aufgaben 2.5.1, 2.5.3, 2.5.5, 2.8.5, 2.9.8, 2.10.4, 2.10.6, 2.11.2, 2.11.4, 2.11.5, 2.12.3 (`LB 02/Notes/Antwort auf Kritik Heft 2.5 bis 2.12.md`). Danach LB 02 unter `ONLINE` freigeben und übertragen. Dann LB 04 ganz.
   - LB 04: AP 2024 NT 2.4 und 2.5 brauchen ein Kursdiagramm, das im Skill fehlt. Klären, ob es in der Prüfung steht, sonst Verweise streichen.
3. **Schülersicht LB 04** (Emma oder Noah), dann Korrektur. LB 04 danach unter `AUSWAHL` und `ONLINE` eintragen.
4. **LB 05** nach Konzept und `Abgleich.md`: Erarbeitungen, Übungen, Kritik wie bei den anderen. Dafür frische Agenten starten.
5. Kleinigkeiten an den Werkzeugen: festes Leerzeichen vor „%“; bei `bauen.py --nur` steht „Es fehlt nichts“ auch bei fehlender Voraussetzung.

## Von der Lehrkraft offen (nicht dringend)
- Pushen: `git -C /home/claude/selbstlernheft push` und `git -C /home/claude/vibe-learning push origin main main:live`.
- LB 01 durchsehen, danach kommt der Stand von `beta` auf `main`.
- QR-Code von einem Ausdruck mit dem Handy testen.
- WR-Heft: eigenes Heft oder Zusatzteil (`WR/Inhalte aus BwR.md`)?

## Token sparen (Wunsch der Lehrkraft)
Die Organisation verbraucht am meisten, weil das ganze Gespräch bei jedem Schritt neu gelesen wird. Deshalb: neue Sitzung nach jedem größeren Abschnitt, Berichte sammeln, nur bei fertigen Bereichen oder Entscheidungen melden, Seiten als eine Übersicht mit niedriger Auflösung ansehen.

## Werkzeuge
- **Bauen:** `flock <Scratchpad>/chromium.lock nice -n 19 python3 werkzeuge/bauen.py --lb N` (`--nur ID,ID`, `--ohne`, `--lehrkraft`, `-o`). Ausgabe `LB 0N/Heft/Ausgabe/`, nicht in git. Inhalt je LB in `Heft/bereiche.json`. Der Umbruch ist ein Algorithmus (`umbruch-regel.js`).
- **HTML-Auswahl:** `python3 werkzeuge/auswahl.py` baut `werkzeuge/ausgabe/Heft zusammenstellen BwR 9 II.html`, enthalten sind die LB unter `AUSWAHL` in `einstellungen.py` (1 bis 3). Umbrüche von Hand, Merkkästen am Platz, am Abschnitts- oder Bereichsende, auch einzeln am Kasten und am Verweis. PDF speichern hat die Lehrkraft getestet. Nicht getestet: Firefox (letzte Fassung), Edge, Safari.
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
