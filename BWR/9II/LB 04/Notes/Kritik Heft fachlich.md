# Kritik Heft LB 04, fachlich

Viktor, Fachprüfer, 24.12.2026. Geprüft: 4.1 bis 4.7 komplett (Erarbeitungen, Übungen, Hilfen, Lösungen, drei Zusammenfassungen, `bereiche.json`, beide PDFs). Am Heft ist nichts geändert. Dateien liegen unter `LB 04/Heft/`.

**Urteil:** Alle Beträge, Prozente, Diagrammwerte und Buchungssätze stimmen. **1 Fehler, 6 Sollte, 10 Kleinigkeiten.**

## Fehler (muss geändert werden)

**F1. 4.4.9 Bens Rechnung: falscher Fachbegriff, und die Berichtigung von Satz 2 fehlt in der Lösung**

- `9.4.4-boerse/uebungen.md`, Zeile 42: „Ben irrt sich beim **Prozentwert**“. Ben nimmt die falschen 100 %, also den falschen **Grundwert**. Der Prozentwert (30,00 €) stimmt bei ihm.
- `9.4.4-boerse/uebungen-hilfen-loesungen.md`, Zeilen 76 und 77: Die Aufgabe verlangt, Satz 2 zu berichtigen. Die Lösung zeigt nur, dass 60 % falsch sind (32,00 €). Der richtige Wert fehlt: 30,00 · 100 : 80,00 = 37,5 %. Wer ihn berechnet, kann sich nicht kontrollieren.

Ersatz Aufgabe, Zeile 42:

> 9. Ben nimmt in beiden Sätzen den falschen Kurs als 100 %. Berichtige beide Sätze mit einer Rechnung. **(Hilfe)**

Ersatz Lösung, Zeilen 73 bis 77:

> **Satz 1:** 100 % ist der alte Kurs von 50,00 €.\
> 30,00 · 100 : 50,00 = [[60]] %. Der Kurs ist um 60 % gestiegen.
>
> **Satz 2:** Jetzt sind 80,00 € die 100 %.\
> 30,00 · 100 : 80,00 = [[37,5]] %. Fällt der Kurs um 37,5 %, steht er wieder bei 50,00 €.
>
> **Probe:** 60 % von 80,00 € sind 48,00 €. Dann stünde der Kurs nur noch bei 32,00 €.

## Sollte

**S1. 4.4.7 C: Verschiedene Branchen kommen vor der Aufgabe nicht vor**
`9.4.4-boerse/erarbeitung.md`, Zeile 73. Der Merkkasten sagt nur „auf verschiedene Anlagen“. Fünf Autoaktien sind verschiedene Anlagen, Satz C wäre damit richtig. Dass es auf die Branche ankommt, steht erst in Hilfe, Lösung und Zusammenfassung. Ersatz für den ersten Satz:

> Wer sein Geld auf verschiedene Anlagen verteilt, am besten auf Unternehmen aus verschiedenen Branchen (zum Beispiel Autos, Strom, Medizin), senkt das Risiko.

**S2. „Speichenwerk AG“: Es gibt eine echte „Speichenwerk Cycles GmbH“**
Im österreichischen Firmenbuch steht die **Speichenwerk Cycles GmbH**, Pirching am Traubenberg (FN 436537t, eingetragen, evi.gv.at/f/436537t). Eine AG dieses Namens habe ich nicht gefunden. Ähnlich klingt die Speicherwerke AG in München. Regel in `CLAUDE.md`: keine echten Firmen. Ersatz an allen vier Stellen: **„Tretlinger Fahrrad AG“** (eine Websuche, kein Treffer mit diesem Namen).

- `9.4.4-boerse/uebungen.md`, Zeile 13
- `9.4.5-aktienkauf/uebungen.md`, Zeilen 6 und 19
- `9.4.6-aktienverkauf/uebungen.md`, Zeile 13

**S3. 4.5.12: Dividende und Depotgebühr, bevor Saitgig Aktien hat**
`9.4.5-aktienkauf/uebungen.md`, Zeile 16: „Mai {{GJ}}“. Nach 4.5 kauft Jakob erst im Oktober {{GJ}} „die ersten Aktien“, und nach `Saitgig.md` gibt es am 01.01.{{GJ}} keine Wertpapiere. Ersatz:

> `datum: Mai {{GJ+1}}`

**S4. Hilfe 4.5.15 nennt zu jeder Buchung den Fehler**
`9.4.5-aktienkauf/uebungen-hilfen-loesungen.md`, Zeile 13. „Vorzeichen der Spesen“, „Konto für die Erträge“ und „mehr wert“ sind schon die Antworten auf „Beschreibe den Fehler“. Ersatz:

> Rechne bei 1 den Betrag mit dem Schema nach. Vergleiche 2 und 3 mit dem Kasten „Aktien kaufen und behalten“: Was für ein Geld ist das, und wofür zahlt man?

**S5. Merkkasten „Ein Schema für Kauf und Verkauf“ ist nicht als nötig gekennzeichnet**
`9.4.6-aktienverkauf/erarbeitung.md`, Zeile 30. Nur hier wird „Kurserfolg“ erklärt. 4.6.3 c) und 4.6.5 c) verwenden das Wort. Stellt die Lehrkraft alle Merkkästen ans Ende, fehlt die Erklärung vor der Aufgabe. Ersatz:

> `> [!MERKE|zusammen|braucht=4.6.3, 4.6.5] Ein Schema für Kauf und Verkauf`

**S6. 4.1.10 und die Generalprobe AP 2025 HT 2.3.1 führen zu verschiedenen Antworten**
`9.4.1-magisches-dreieck/uebungen-hilfen-loesungen.md`, Zeile 44. Nach der Hilfe zählt man die Teile zusammen, die dasselbe Ziel erreichen. In der AP (Tagesgelder 64,7 %, Spareinlagen 24,5 %, Aktien 10,8 %) ergibt das **Sicherheit** mit 89,2 %. Der Lösungsvorschlag nennt „z. B.“ **Liquidität**. Die AP fragt nach „einem möglichen“ Kriterium, beides ist begründbar. Das weiß ein Schüler ohne Lehrkraft nicht. Außerdem ist die Angabe „neun Monate“ für Helgas Festgeld nirgends genannt. Ersatz für den typischen Fehler:

> **Typischer Fehler:** „Liquidität“, weil Tagesgeld vorkommt. Der größte Teil liegt aber im Festgeld, und da kommt Helga erst nach der festen Zeit heran.
>
> **Für die Prüfung:** Manchmal passen zwei Ziele. Liegt das meiste Geld auf Tagesgeldkonten, kannst du Liquidität **oder** Sicherheit nennen. Es zählt die Begründung mit dem Diagramm.

## Kleinigkeiten

**K1. DAX in der Zusammenfassung ungenau** (`zusammenfassung-boerse.md`, Zeile 9): „der größten deutschen Aktiengesellschaften“. Im DAX sind auch Unternehmen mit Sitz im Ausland (z. B. Airbus) und andere Rechtsformen. Die Erarbeitung sagt es richtig. Ersatz: „der größten Unternehmen an der deutschen Börse (seit 2021 sind es 40)“.

**K2. Beispiel in der Zusammenfassung ist Aufgabe 4.4.6 b)** (`zusammenfassung-boerse.md`, Zeile 14): beide Male 40,00 € auf 50,00 €, +25 %. Ersatz: „Beispiel: von 20,00 € auf 23,00 € sind 3,00 · 100 : 20,00 = +15 %.“

**K3. 4.4.3 b) zu allgemein** (`9.4.4-boerse/erarbeitung.md`, Zeile 52, und `hilfen-loesungen.md`, Zeile 64): „Ein Verlust … **wird** durch die anderen ausgeglichen.“ In 4.4.8 klappt das gerade nicht. Ersatz: „Ein Verlust bei einer Aktie kann durch die anderen ausgeglichen werden.“

**K4. 4.4.5: Jahresende {{GJ}} liegt in der Zukunft** (`9.4.4-boerse/uebungen.md`, Zeile 4). Der Fall spielt im Herbst {{GJ}}. Ersatz: „wie viele Depots sie jeweils **Ende Juni** geführt hat“.

**K5. 4.2.10: „Rate dann“ kann „schätze“ heißen** (`9.4.2-zinsertraege/uebungen.md`, Zeile 28). Ersatz: „Empfiehl dem Laden, was er mit seinem Tagesgeld tun soll, und begründe mit beiden Beträgen.“

**K6. 4.5.5: Fracht bei einer Maschine** (`9.4.5-aktienkauf/erarbeitung.md`, Zeile 79). Das ist Stoff aus LB 02, der hier nur „hilfreich“ ist. Erklärt wird es erst in der Hilfe. Ersatz für den letzten Satz: „Zum Vergleich: Die Fracht für eine Maschine gehört zu ihren Anschaffungskosten.“

**K7. 4.6.12: zweimal „an“ in Emils Buchungssatz** (`9.4.6-aktienverkauf/uebungen.md`, Zeile 32). Überall sonst steht „an“ nur einmal. Hier sucht man Fehler und könnte das für einen halten. Ersatz: `an <code>1500 WP</code> 2.929,00 €<br><code>5650 EAWP</code> 371,00 €`. In der Lösung (`uebungen-hilfen-loesungen.md`, Zeile 89) klarer: „Auf dem Konto kommen nur 3.267,00 € an, die Spesen sind schon abgezogen.“

**K8. Wörter, die in LB 04 nicht erklärt sind**

- `9.4.7-entscheidung/uebungen-hilfen-loesungen.md`, Zeile 13: „Tageszinsformel“. Ersatz: „mit der Zinsformel für einzelne Tage aus 4.2“.
- `zusammenfassung-aktien.md`, Zeile 27: „bei Insolvenz meist wertlos“. Ersatz: „bei einer Pleite (Insolvenz) meist wertlos“.
- `9.4.7-entscheidung/uebungen.md`, Zeile 9: „Noras Eltern“. Dass Nora Jakobs Frau ist, steht nicht in LB 04. Ersatz: „Lottes Großeltern“.

**K9. Überschriften passen nicht zur Aufgabe**

- 4.2.6 (`9.4.2-zinsertraege/uebungen.md`, Zeile 3): „Vier Felder, drei Rechnungen“, vier Felder gibt es nicht. Ersatz: „Drei Rechnungen“.
- 4.3.6 (`9.4.3-sachwerte/uebungen.md`, Zeile 3): „Vom Kontoauszug zur Miete“, ein Kontoauszug fehlt. Ersatz: „Von der Überweisung zur Miete“.

**K10. 4.3.7: Lagerraum ohne „Angenommen“** (`9.4.3-sachwerte/uebungen.md`, Zeile 5). Saitgig vermietet nach den Stammdaten nichts, in 4.3.5 steht deshalb „Angenommen“. Ersatz: „Angenommen, Saitgig vermietet außerdem einen Lagerraum …“

## AP-Verweise

| Abschnitt | Aufgabe | Mit dem Heft lösbar? |
|---|---|---|
| 4.1 | 2023 HT 2.2.1, 2024 NT 2.1 | ja |
| 4.2 | 2025 HT 2.4 | ja |
| 4.3 | 2023 HT 2.1 | ja |
| 4.4 | 2024 NT 2.2.3 | **ja, der Fondskasten reicht.** Verlangt ist ein Vorteil (1 P): Streuung auf viele Aktien senkt das Verlustrisiko. Das steht dort im ersten Punkt und noch einmal in der Zusammenfassung |
| 4.5 | 2023 HT 2.2.2 und 2.3, 2024 NT 2.3.1 und 2.3.2 | ja. Bei 2.3.2 steht der Grund in den Unternehmensdaten der Aufgabe, „der Kurs kann steigen“ kennt man aus 4.5.1 |
| 4.6 | 2023 HT 2.4 | ja, der alte Wert kommt aus 2.2.2 |
| 4.7 | 2025 HT 2 ganz | ja, zu 2.3.1 siehe S6. Für 2.5 steht alles im Artikel der Prüfung und im Fondskasten |
| 4.5, 4.6 | 2024 NT 2.4 und 2.5 | nicht beurteilt, klärt die Lehrkraft (Kursdiagramm) |

## Geprüft, ohne Befund

- **Zahlen:** Rechnungen und Tabellen per Skript und von Hand, alle Zinsen, 14 Käufe und 10 Verkäufe aus dem Heft. Alle 42 Buchungssätze in `buchung`-Blöcken haben Soll gleich Haben.
- **Diagramme:** Säulen (3.200, 4.000, 4.400, 5.200) maßstäblich, Kurslinie (42, 46, 40, 44, 50, 48 €) passt zu Text und Lösung, Kreis 55 / 25 / 20 %.
- **Konten:** Nummern und Kürzel nach Kontenplan, Spesen beim Kauf auf `1500 WP`, beim Verkauf nicht gebucht, wie in der AP.
- **Fachlich:** Einlagen und Schutz bis 100.000 €, Termin- und Spareinlage, Gold, Mieterträge und Umsatzsteuer, Kursbildung, Index, ETF, Dividende, Depotgebühr.
- **Lehrplan:** alle Inhalte von LB 4 sind da, nichts Überflüssiges. 4.4.7 E ist eine Zeile zu ETF, keine eigene Fonds-Aufgabe.
- **Saitgig.md:** 30.000,00 €, Personen und Aktiengesellschaften stimmen, außer S3 und K10.
- **Nummern und Voraussetzungen:** 4.1.1 bis 4.7.8 lückenlos, Verweise und `bereiche.json` stimmen. Kein Text ist nach einer `Lösung:`-Zeile verschwunden.
- **Umfang:** 30 Seiten, Obergrenze 39.
- **Firmennamen:** zu Alpenquell Energie AG, Isarwerk Automation AG, Donautal Medizintechnik AG und Donau-Kreditbank kein gleichnamiger Treffer in der Websuche.

## Nicht geprüft

- AP 2024 NT 2.4 und 2.5 (siehe oben).
- Firmennamen im deutschen Handelsregister, nur Websuche.
- Rechtsstand (EinSiG, UStG) nicht neu nachgeschlagen, sondern mit `Notes/Recherche.md` verglichen.
- HTML-Auswahl, Online-Lösungen und QR-Codes. Das Layout habe ich nur in einer kleinen Übersicht gesehen.
