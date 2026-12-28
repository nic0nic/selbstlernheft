# Schlussprüfung LB 03 bis 05

Ines, Fachprüferin, 25.12.2026. Stand der Hefte: Commit aece525 (seitdem in LB 03 bis 05 unverändert). Am Heft ist nichts geändert. Pfade ab `BWR/9II/`.

**Urteil:** Kein Rechenfehler, kein falscher Buchungssatz, keine fachlich falsche Aussage gefunden. **0 Fehler, 0 Sollte, 2 Kleinigkeiten.**

## Fehler

Keine gefunden.

## Sollte

Keine gefunden.

## Klein

**K1. „Zahlen im Kreis“: Das Beispiel passt nicht zum Bereich**

`LB 03/Heft/bereich-kurzfristig.md`, Zeile 6 (Kasten „Für diesen Bereich“, betrifft 3.8 und 3.9). Neu seit aece525.

Alt:
> - **Zahlen im Kreis:** Steht im selben Abschnitt wieder ①, ist dieselbe Größe gemeint, zum Beispiel immer die Zinsen für die ganze Laufzeit. Bei einem anderen Angebot ist der Betrag ein anderer.

In diesem Bereich steht ① nie für Zinsen. In 3.8 ist ① die Kreditlinie, in 3.9 der Überweisungsbetrag, die Zinsen sind dort ③. Das Beispiel gehört zu 3.6 im Bereich „Bankkredit“. Falsch rechnen wird deshalb niemand, weil jede Kreiszahl in der Aufgabe beschriftet ist. Wer den Kasten ernst nimmt, sucht aber vergeblich.

Neu:
> - **Zahlen im Kreis:** ① meint im selben Abschnitt immer dieselbe Größe, in 3.9 zum Beispiel den Überweisungsbetrag. In einem anderen Abschnitt steht ① für etwas anderes.

**K2. Gebautes Lösungsheft LB 04 ist einen Satz älter als die Quelle**

`LB 04/Heft/Ausgabe/html/LB 04 Hilfen und Lösungen.html` (und das PDF daneben), Hilfe 4.2.6. Die Quelle `9.4.2-zinsertraege/uebungen-hilfen-loesungen.md` wurde 24.12., 19:13:00 Uhr gespeichert, gebaut wurde um 19:12:37 Uhr.

Im gebauten Heft steht:
> Bei C zählst du zuerst die Zinstage: Jeder Monat hat 30 Tage, der Tag der Einzahlung zählt nicht mit.

In der Quelle steht richtig:
> Bei C zählst du zuerst die Zinstage: Jeder Monat hat 30 Tage, der erste Tag zählt nicht, der letzte zählt.

Beides führt zum selben Ergebnis (180 Tage, 150,00 €). Kein Text zu ändern, nur LB 04 vor dem Drucken neu bauen.

## Vollständig geprüft

- **Gelesen:** alle Erarbeitungen, Übungen, Hilfen, Lösungen, Bereichsvorspänne und Zusammenfassungen von LB 03, 04 und 05, dazu alle Änderungen aus aece525.
- **Zahlen, mit Python nachgerechnet:** 190 Werte aus den Angaben neu berechnet (Zinsen und Zinstage 30/360, Effektivzinsen, Tilgungspläne X und Y, Übungsplan 36.000,00 €, Skonto gegen Kontokorrent, Aktienkäufe und -verkäufe, Verzugszinsen, Ausfälle, EWB, PWB). Dazu 354 ausgeschriebene Gleichungen und 75 Summenzeilen in Tabellen automatisch geprüft. Sieben Meldungen einzeln angesehen: keine Heftfehler, sondern mitgelesene Aufgabennummern und Doppelpunkte im Text sowie ein absichtlich falsches Beispiel (–0,50 + 9 = 9,50 als „Typischer Fehler“).
- **Buchungssätze:** alle 111 Blöcke, Soll gleich Haben, Kontonummer und Kürzel gegen den Kontenplan. Konto und Seite passend zum Fall beim Lesen.
- **Aufgabe gegen Lösung:** Jede Aufgabe hat eine Lösung, jede Marke „(Hilfe)“ eine Hilfe und umgekehrt. Lücken im Heft und in der Lösung stimmen überein, Abweichungen gibt es nur in der Formulierung.
- **Merkkästen:** Alle Angaben `braucht=` zeigen auf vorhandene Aufgaben, die den Kasten auch wirklich benötigen.
- **AP-Verweise in `bereiche.json`:** alle Angaben in der Prüfung nachgeschlagen, sie passen zum jeweiligen Abschnitt. Lösung 5.6.6 (2023 HT 7 und 2025 HT 6) Punkt für Punkt mit dem Lösungsvorschlag verglichen: stimmt. Ebenso der Hinweis zu 2023 NT 3.1 C in 3.3.

## Nur stichprobenartig oder nicht geprüft

- **Grafiken:** Beschriftungen aller SVGs gelesen. Die Lage der Linien und Säulen nur bei `konto-april.svg` und `darlehen-saeulen.svg` nachgerechnet, sonst nur auf Stimmigkeit angesehen.
- **Gebaute Hefte:** nur der Text der HTML-Fassung mit der Quelle verglichen. Layout, Seitenumbrüche und PDFs nicht angesehen.
- **AP-Lösungsvorschläge:** außer zu 5.6.6 nur bei einem Teil der Verweise gelesen.
- **Nicht geprüft:** HTML-Auswahl mit Einstellungsrad, Online-Lösungen, QR-Codes, neue Prüfungen als Option. Bei abgewählten Abschnitten nur überlegt, nicht ausprobiert, ob etwas fehlt.
