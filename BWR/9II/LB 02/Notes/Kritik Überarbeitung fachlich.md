# Kritik Überarbeitung LB 02, fachlich

Viktor, Fachprüfer, 25.12.2026. Geprüft: Commit 8f9bf49 gegen die 37 Kommentare der Lehrkraft, Heft (40 S.), Hilfen und Lösungen (33 S.), dazu die Quellen der Prüfung 2.13 (sie ist nicht im PDF). 2.5 ist ausgenommen, Lukas ändert es gerade. Pfade ab `BWR/9II/LB 02/Heft/`. Am Heft ist nichts geändert.

**Urteil:** Alle 37 Kommentare sind bearbeitet und beantwortet, die Zahlen stimmen. **2 Muss, 8 Sollte, 7 Kann.** Die Muss-Punkte sind Stellen, an denen die Lehrkraft denselben Fehler noch einmal findet.

## So wurde geprüft

- 177 Rechnungen und Buchungssätze per Skript: kein Fehler (zwei Meldungen waren Lesefehler bei Brüchen). Tabellen, T-Konten und „Typische Fehler“ der geänderten Aufgaben von Hand.
- Aufgabennummern in Verweisen, Hilfe-Knöpfe und Lösungen per Skript: Jede Aufgabe hat eine Lösung, jeder Knopf eine Hilfe, kein Verweis geht ins Leere.
- Gebäude: Volltexte aller sechs AP selbst durchsucht. Es stimmt, dass kein Gebäude abgeschrieben wird. Handreichung S. 38: 3 %. AK9: 30 Jahre.

## Abweichungen von der Rückmeldung

Nicht genannte Kommentare sind so umgesetzt, wie sie gemeint sind, und die Antwort stimmt.

| Kommentar | Abweichung | Punkt |
|---|---|---|
| 2.8.4 „nicht rechts links. Todsünde“ | in 2.5 bis 2.13 behoben, steht aber noch auf Seite 1 des Hefts | M1 |
| 2.7.7 „FP Abschluss nein. gibt nicht nur ein Auto“ | bei Fahrzeugen behoben, bei Maschinen (2.7.3, 2.7.4) weiter so | M2 |
| 2.4.7 „Wieso bleiben Abschreibungen im Betrieb“ | erklärt, aber der Zeitpunkt passt nicht zum Fall | S1 |
| 2.2.4 Listenpreis nie gleich Anschaffungskosten | in 2.2 behoben, in 2.3 sind es wieder 80.000,00 € | S2 |
| 2.2, S. 6 „ausfüllen“ (Rabattzeile) | in 2.2 behoben, im Angebot von 2.12 noch leer | S3 |
| 2.1, S. 5 „Rechnung als Bruch“ | Bruch steht da, die Gleichung stimmt mit „%“ nicht ganz | S4 |
| 2.3.2 „AK ausschreiben“ | in 2.2 bis 2.4 behoben, in 2.6 bis 2.9 noch in Aufgaben | S5 |
| 2.12.3 „Weg“ | gelöscht, derselbe Satz steht noch vor 2.4.12 | S7 |

## Muss

**M1. Seite 1 umschreibt Soll und Haben mit links und rechts.**

- Stelle: `werkzeuge/kurz-erinnert.md`, Kasten „Buchen“ (gilt für alle Lernbereiche).
- Beleg: „**Soll** (links)“, „**Haben** (rechts)“ und „Links und rechts steht zusammen gleich viel.“ Die Lehrkraft nennt das eine Todsünde, CLAUDE.md verbietet es.
- Ersatz: „(links)“ und „(rechts)“ streichen. Satz: „Im Soll und im Haben steht zusammen gleich viel.“

**M2. 2.7.3 und 2.7.4 schließen `0700 MA` mit nur einer Maschine ab.**

- Stelle: `9.2.07-abschreibung-buchen/erarbeitung.md` (Fall, 2.7.3, 2.7.4), Lösungen dazu, `zusammenfassung-jahresende.md` (2.7).
- Beleg: Die neue Regel sagt „nicht mit nur einer Anlage abschließen“. Der Zusatz „vereinfacht nur mit der CNC-Fräse“ entschuldigt den Verstoß nur. Außerdem widerspricht sich der Abschnitt: In 2.7.5 steht die alte Fräse mit 1,00 € in den Büchern, fehlt aber auf dem Konto. `6520 ABSA` wird in 2.7.4 mit 12.000,00 € und in 2.7.7 zum selben Tag mit 90.000,00 € abgeschlossen.
- Ersatz mit Zahlen aus `Saitgig.md`, übrige Werte vorgedruckt, nur ①, die Salden und die Summen trägt der Schüler ein:

| Konto | Soll | Haben |
|---|---|---|
| `0700 MA` | AB 260.000,00 und `4400 VE` 80.000,00 | `6520 ABSA` ① 12.000,00, `6520 ABSA` (übrige Maschinen) 48.000,00, `8010 SBK` ② **280.000,00** |
| `6520 ABSA` | `0700 MA` ① 12.000,00, `0700 MA` (übrige Maschinen) 48.000,00, andere Anlagen 30.000,00 | `8020 GUV` **90.000,00** |

- Probe: 260.000 + 80.000 – 12.000 – 48.000 = 280.000. 12.000 + 48.000 + 30.000 = 90.000, das ist der Wert aus 2.7.7 und 2.10.1.
- Folgen: 2.7.4 a) 90.000,00 €, b) 280.000,00 €. ② heißt dann „Saldo“ und nicht „Restbuchwert der Fräse“. „AB“ (Anfangsbestand) kurz erklären. Typischer Fehler in 2.7.4: 68.000,00 €, das ist nur die CNC-Fräse. In der Zusammenfassung 12.000,00 € bei „Abschluss Aufwand“ und 68.000,00 € durch die neuen Beträge ersetzen und „Im Beispiel steht nur die CNC-Fräse“ streichen. In 2.7.7 b) genügt dann `0840 FP`.

## Sollte

**S1. 2.4.6 b): „dieses Jahr“ passt nicht zum Fall.**

- Stelle: `9.2.04-investitionsrechnung/erarbeitung.md`, 2.4.6 b).
- Beleg: Die Fräse sei „schon seit dem Kauf bezahlt“. In 2.4.9 will Jakob sie aber erst „heute bestellen“. Im Jahr des Kaufs fließen 80.000,00 € ab. Außerdem stimmt „kein Geld fließt ab“ nur, wenn Jakob eigenes Geld nimmt. Bei einem Darlehen (LB 03) zahlt er Zinsen und Tilgung. Sonst ist die Begründung in 2.4.6 und 2.4.7 richtig.
- Ersatz: „Stell dir ein Jahr nach dem Kauf vor. Die Fräse ist schon bezahlt, und zwar mit eigenem Geld. Einen Teil des Geldes der Kunden gibt Saitgig in diesem Jahr wieder aus, zum Beispiel für Strom. Male alle Teile an, für die in diesem Jahr **kein** Geld abfließt.“ Der Satz mit den drei Gründen kann weg, er steht vor 2.4.7. So verrät die Aufgabe ihre Lösung nicht, die Hilfe reicht.

**S2. Listenpreis und Anschaffungskosten sind zusammen wieder 80.000,00 €.**

- Stelle: 2.2 (Listenpreis 80.000,00 €), 2.3 (Montage 2.000,00 € billiger, Anschaffungskosten 80.000,00 €).
- Beleg: Wer 2.2 und 2.3 nacheinander liest, sieht zweimal denselben Betrag. Die Verhandlung gibt es nur, um auf 80.000,00 € zu kommen.
- Ersatz: Listenpreis **82.000,00 €**, Fracht **1.200,00 €**, Montage **900,00 €**. Mit 5 % Rabatt (4.100,00 €) sind es 80.000,00 €, mit 10 % (8.200,00 €) 75.900,00 €. Angebotspreis 95.200,00 €, davon 15.200,00 € Umsatzsteuer, also genau die Rechnung aus 2.5. Der Satz mit der Verhandlung entfällt.
- Folgen in 2.2: Ben nennt 80.000,00 €, Jakob 95.200,00 €. Typische Fehler: 80.900,00 €, 79.895,00 €, 77.900,00 €. In 2.5 die Einzelposten angleichen (Preis nach Rabatt 77.900,00 €, Fracht 1.200,00 €, Montage 900,00 €; Weg 1 in 2.5.2 dann 78.800,00 € und 1.200,00 €), ebenso `Saitgig.md` und `Konzept.md`.
- Bleibt es bei der jetzigen Lösung, ist sie rechnerisch in Ordnung und passt zum neuen Stand von 2.5 (76.000,00 + 1.500,00 + 2.500,00).

**S3. Im Angebot von 2.12 ist die Rabattzeile leer.**

- Stelle: `9.2.12-gemischt/erarbeitung.md`, Beleg, `ohne: netto, rabatt, ust, brutto`.
- Beleg: „– 10 % Rabatt“ ohne Betrag. Genau das sollte in 2.2 ausgefüllt werden.
- Ersatz: `ohne: netto, ust, brutto`, dann stehen 2.500,00 € da. Die Anschaffungskosten von 24.000,00 € verrät das nicht.

**S4. Prozentgleichungen brauchen `100 %` im Zähler.**

- Stelle: Infoblock 2.1.7, Lösungen 2.1.7 d) und 2.1.8, Merkkasten 2.9 und `zusammenfassung-anlagen.md`.
- Beleg: \frac{30 · 100}{120} ist 25, nicht 25 %. Regel in CLAUDE.md: Prozentsatz mit `100 %` im Zähler, so wie jetzt in 2.3.
- Ersatz: \frac{30 · 100 %}{120} = 25 % und \frac{10 · 100 %}{50} = 20 %. In 2.9: Anteil am Kaufpreis = \frac{Preis des Grundstücks (oder Gebäudes) · 100 %}{gesamter Kaufpreis}.

**S5. „AK“ steht noch in Aufgaben.**

- Stelle: 2.6.9, 2.7.7, 2.9.3 b), 2.9.4 a), 2.9.7 a), dazu der Text vor 2.8.3 und vor 2.9.4.
- Ersatz: „Anschaffungskosten“. Bei 2.6.9: „einen Kombi. Die Anschaffungskosten betragen 36.000,00 €.“

**S6. Lösungshinweise in Aufgaben.**

- 2.6.4 b): „Rechne zuerst mal die Monate und teile dann durch 12, sonst musst du runden.“ In die Hilfe 2.6.4 verschieben, die Lösung erklärt es schon.
- 2.6.6 a): „die Monate im ersten Jahr und vier volle Jahre“ in die Hilfe 2.6.6.
- 2.9.5 a): „Im Soll stehen ① und ②. Im Haben steht, was Saitgig dem Verkäufer schuldet.“ in die Hilfe. Übrig bleibt „a) Kaufvertrag (① und ②)“.

**S7. Der Rückfluss fehlt im Merkkasten von 2.4.**

- Stelle: `9.2.04-investitionsrechnung/erarbeitung.md`, letzter Merkkasten, und `uebungen.md` vor 2.4.12.
- Beleg: Seit der „Weg“ in 2.12.3 weg ist, verweist die Hilfe auf diesen Merkkasten. Er nennt „Rückfluss im Jahr“, aber nicht seine drei Teile. Vor 2.4.12 steht noch fast derselbe Satz, den die Lehrkraft in 2.12.3 gestrichen hat.
- Ersatz im Merkkasten: „Rückfluss = Abschreibung + kalkulatorische Zinsen + zusätzlicher Gewinn“. Den Satz vor 2.4.12 streichen.

**S8. Rechnungen in einer Zeile statt als Bruch.**

- Im Heft: „Kurz erinnert: Umsatzsteuer und Prozent“ (80,00 · 5 : 100 und 4,00 · 100 : 80,00) und `zusammenfassung-jahresende.md`, 2.6 (16.000,00 · 9 : 12).
- Digital: Hilfe 2.9.3, Lösungen 2.6.4, 2.6.6, 2.6.9, 2.6.10, 2.7.6, 2.8.7, 2.9.2 bis 2.9.4, 2.9.7, 2.10.5, 2.10.7, 2.12.8 D (100 : 8 = 12,5, besser \frac{100 %}{8} = 12,5 %) und 2.13.2.
- Ersatz: `\frac{…}{…}` wie in 2.1 bis 2.4. Rechnungen in Klammern innerhalb eines Schemas können bleiben.

## Kann

- **K1, 2.7.7 b):** Der Saldo von `0840 FP` ist mit 60.000,00 € genau der Bestand vom 01.01. (`Saitgig.md`), obwohl ein Kombi für 36.000,00 € dazukam. Plausibel sind 78.000,00 € (60.000 + 36.000 – 18.000 Abschreibung).
- **K2, 2.6.1:** Die Beispielanlagen verlieren 12.000,00 € im vollen Jahr. Das ist auch der Betrag der CNC-Fräse im ersten Jahr. Mit 24.000,00 € im Jahr (Tabelle: 24.000,00, 18.000,00, 2.000,00 und 8.000,00 €) gibt es keine Verwechslung.
- **K3, 2.8.2:** Einzige Tabelle mit Schreiblinien („bis ____ €“). Ohne Linie sähe sie aus wie die anderen.
- **K4, Hilfe-Knopf:** Bei 2.6.5 (S. 23) und 2.8.2 (S. 27) rutscht er in eine eigene Zeile und klebt am Tabellenkopf. 1 mm Abstand oder kürzerer Aufgabentext.
- **K5, 2.4.2 (S. 13):** Der Bruch Anschaffungskosten/2 steht allein in einer Zeile unter dem Absatz. Besser als eigene Formelzeile: „durchschnittlich gebundenes Kapital = \frac{Anschaffungskosten}{2}“.
- **K6, leere Flächen:** Auf S. 10, 14 und 28 bleibt gut ein Viertel leer, auf S. 7, 8 und 36 rund ein Fünftel. Für den Kürzungsplan vormerken.
- **K7, Antworten:** `kmy30c0yfipt` und `kmy322z1fcds` haben je eine Antwort von Simon und von Lukas. Nur eine übernehmen, die von Lukas ist genauer. Nach M1 bis S5 die betroffenen Antworten anpassen.

## Fachlich in Ordnung

- **Kalkulatorische Zinsen:** Anschaffungskosten/2 gilt bei linearer Abschreibung auf null, so steht es da. Hilfe 2.4.2: Durchschnitte 27.000 bis 3.000, Summe 75.000, geteilt durch 5 sind 15.000,00 €.
- **Degressiv:** Rest ohne Wechsel, Wechsel zu linear und Ende bei 0,00 € stimmen, ebenso 24.000, 16.800 und 11.760. Rechnerisch lohnt der Wechsel schon im dritten Jahr (13.066,67 € statt 11.760,00 €). Die Beschriftung „ohne Wechsel“ deckt das ab.
- **GWG:** Anschaffungskosten je Stück ohne Umsatzsteuer, minus Rabatt, plus Nebenkosten. 2.8.3 C 810,00 € und 2.8.9 G 815,00 € führen richtig zu `0870 BGA`.
- **Gebäude:** 3 %, gut 33 Jahre, Lösung 2.9.4 erklärt die 30 Jahre.
- **2.7.10:** „Gib unter Angabe des Kennbuchstabens an, ob …“ ist AP-Wortlaut (2023 HT 4.3.1).
- **Fräse von 2.3 bis 2.10:** 80.000,00 €, 5 Jahre, 16.000,00 €, 12.000,00 € im ersten und 4.000,00 € im letzten Jahr passen überall. Die Prüfung 2.13 hat eigene Zahlen und stimmt.
- **Optik:** Post-its, Infoblock am Diagramm, Lückenabstände und die Paare in 2.9.2, 2.10.4 und 2.11.2 sind gut lesbar. 2.12.5 steht auf S. 38.

## Ergebnis (Simon, 25.12.2026)

- **M1 abgelehnt:** „Soll (links)“ in „Kurz erinnert“ ist die Erklärung selbst und bleibt. Die Regel in `CLAUDE.md` ist entsprechend genauer gefasst.
- **M2 umgesetzt** mit den vorgeschlagenen Zahlen (`0700 MA` 280.000,00 €, `6520 ABSA` 90.000,00 €). Alles außer der CNC-Fräse ist vorgedruckt. 2.7.4 ist ein eigener Kasten.
- **S1, S3 bis S8 umgesetzt.** S8 ohne `kurz-erinnert.md`. Rechnungen in Klammern im Schema, die Lösungszeilen der Schreibfelder und die Tabelle in Lösung 2.8.3 bleiben einzeilig.
- **S2 umgesetzt von Lukas**, mit Listenpreis 82.000,00 €, Fracht 800,00 € und Montage 1.300,00 €. Die Verhandlung in 2.3 entfällt.
- **K1 bis K5 und K7 umgesetzt.** **K6** (leere Flächen) bleibt für den Kürzungsplan.
- Das Heft hat weiter 40 Seiten, Hilfen und Lösungen 34 (vorher 33).
