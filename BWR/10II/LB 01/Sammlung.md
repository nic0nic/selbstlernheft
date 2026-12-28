# LB 01: Periodenrichtige Erfolgsermittlung und Rückstellungen

Ca. 10 Stunden. In jeder AP 2023 bis 2025, zusammen 30 Punkte.

## Das Wichtigste in fünf Sätzen

1. In den Gewinn eines Jahres gehören nur Aufwendungen und Erträge, die dieses Jahr **verursacht** hat. Wann bezahlt wurde, ist egal.
2. Im Voraus **bezahlt**: Der Teil für das neue Jahr kommt auf `2900 ARA`.
3. Im Voraus **erhalten**: Der Teil für das neue Jahr kommt auf `4900 PRA`.
4. Aufwand gehört ins alte Jahr, Höhe und/oder Fälligkeit sind aber noch ungewiss: Rückstellung `3900 RST`.
5. Im neuen Jahr wird alles wieder aufgelöst: ARA und PRA gleich am 01.01., die Rückstellung erst, wenn die Rechnung kommt oder der Grund wegfällt.

## Kernstoff

**Begriffe**

| | Woran erkennt man es? | Wirkung auf den Gewinn | Nur dieses, nicht das andere |
|---|---|---|---|
| Ausgabe, Einnahme | `2800 BK` oder `2880 KA` im Haben bzw. im Soll | keine | Darlehenstilgung, Kunde zahlt offene Rechnung |
| Aufwand, Ertrag | Konto der Klasse 6 oder 7 bzw. Klasse 5 | senkt bzw. erhöht ihn | Abschreibung, Verkauf auf Ziel |

Ein Vorgang kann beides zugleich sein (Barverkauf) oder nichts davon (Barabhebung).

**Warum aufteilen?** Betriebswirtschaftlich: sonst stimmen Selbstkosten und Verkaufspreise nicht. Steuerlich: Einkommen- und Gewerbesteuer hängen vom Gewinn ab. Außerdem schreibt es das HGB vor.

**Abgrenzen in drei Schritten**
1. Betrag prüfen: Enthält er Umsatzsteuer? Dann zuerst auf netto umrechnen.
2. Zeitstrahl zeichnen, Monate vor und nach dem 31.12. zählen.
3. Nur den Teil des **neuen** Jahres buchen.

| | Zahlung im alten Jahr | 31.12. | Neues Jahr |
|---|---|---|---|
| **ARA**, Versicherung 1.440,00 € für 01.10. bis 30.09. | `6900 VBEI` an `2800 BK` 1.440,00 € | `2900 ARA` an `6900 VBEI` 1.080,00 € | `6900 VBEI` an `2900 ARA` 1.080,00 € |
| **PRA**, Miete 1.071,00 € brutto für 01.11. bis 30.04. | `2800 BK` 1.071,00 € an `5400 EMP` 900,00 €, `4800 UST` 171,00 € | `5400 EMP` an `4900 PRA` 600,00 € | `4900 PRA` an `5400 EMP` 600,00 € |

**Warum nur netto?** Umsatzsteuer und Vorsteuer sind weder Ertrag noch Aufwand. Sie werden bei der Zahlung gebucht und nicht aufgeteilt.

**Keine Rückstellung**, wenn die Rechnung am 31.12. schon vorliegt. Dann wird normal auf `4400 VE` gebucht.

**Rückstellung**, Beispiel Reparatur, Kostenvoranschlag 1.800,00 € netto:

| Zeitpunkt | Buchung |
|---|---|
| 31.12. bilden | `6160 FRI` an `3900 RST` 1.800,00 € |
| Rechnung 1.800,00 € netto (genau) | `3900 RST` 1.800,00 €, `2600 VORST` 342,00 € an `4400 VE` 2.142,00 € |
| Rechnung 1.650,00 € netto (zu viel zurückgestellt) | `3900 RST` 1.800,00 €, `2600 VORST` 313,50 € an `4400 VE` 1.963,50 €, `5490 PFE` 150,00 € |
| Rechnung 1.950,00 € netto (zu wenig zurückgestellt) | `3900 RST` 1.800,00 €, `6990 PFAW` 150,00 €, `2600 VORST` 370,50 € an `4400 VE` 2.320,50 € |

- Rechenweg: Rückstellung minus tatsächlicher Aufwand (**netto**). Rest übrig: PFE im Haben. Reicht nicht: PFAW im Soll. Nie beide zugleich.
- Die Vorsteuer kommt immer aus der Rechnung, nie aus der Schätzung.
- Vierter Fall, der Grund fällt ganz weg (Prozess gewonnen, Garantie): `3900 RST` an `5490 PFE`, ohne Vorsteuer.
- Rechtsgrundlage ist § 249 HGB: ungewisse Verbindlichkeiten, dazu Instandhaltung, die innerhalb von drei Monaten nachgeholt wird.

**Prozesskosten:** Aufwandskonto `6770 RBK`. Gebildet wird netto wie bei der Reparatur. Bei der Auflösung zählt, wer die Rechnung schreibt:

| Rechnung von | Umsatzsteuer | Buchung, Rückstellung war genau |
|---|---|---|
| Anwältin, 2.000,00 € netto | 19 % | `3900 RST` 2.000,00 €, `2600 VORST` 380,00 € an `4400 VE` 2.380,00 € |
| Gericht, 500,00 € | keine | `3900 RST` an `4400 VE` 500,00 € |

**Merkhilfe**

| Frage | ARA | PRA | Rückstellung |
|---|---|---|---|
| Geld schon geflossen? | ja, raus | ja, rein | nein |
| Betrag sicher? | ja | ja | nein |
| Seite der Bilanz | Aktiva | Passiva | Passiva |

## So fragt die AP

| Aufgabe | Inhalt | P |
|---|---|---:|
| 2023 HT 5.1.1 | ARA Versicherung | 3 |
| 2023 NT 7.1.1 | ARA Kfz-Steuer | 3 |
| 2024 HT 5.1.1, 5.1.2 | Rückstellung mit Gesetzestext begründen, dann bilden | 1 + 2 |
| 2024 HT 5.2.1 | ARA Darlehenszinsen | 3 |
| 2024 NT 7.1.2 | PRA Parkplatzmiete, netto angegeben | 3 |
| 2025 HT 7.3 | ARA Miete aus Kontoauszug, **brutto** | 4 |
| 2025 NT 2.1.1, 2.1.2 | Aussage zu Rückstellungen beurteilen, Rechnung mit Auflösung (PFE) buchen | 2 + 5 |
| 2025 NT 7.1.2 | ARA Werbung aus Kontoauszug, **brutto** | 4 |

- **ARA kam in fünf von sechs Prüfungen, PRA nur einmal.** Die ARA hat Vorrang beim Üben.
- Nicht geprüft wurden bisher die Auflösung von ARA und PRA, `6990 PFAW` und Rückstellungen für Prozesskosten. Alle stehen im Lehrplan, PFAW auch als Beispiel in der ISB-Handreichung (5 P).
- Punkte beim Abgrenzen: 1 für den Betrag, 2 für den Buchungssatz, 1 mehr für brutto → netto. Beim Auflösen: 1 für die Differenz, 1 je Konto mit Betrag.
- Der Zeitstrahl oder die Rechnung gehört zur Lösung. Ohne Rechenweg fehlt der Punkt.
- Auf dem Kontoauszug steht bei Miete und Werbung nicht „brutto“ dabei. Das muss man selbst erkennen.

**Weitere Aufgabentypen** (JoJo, für Übungen geeignet)
- Vom T-Konto zurück: Buchungen und Geschäftsfall zu den Einträgen angeben, Konto über `8020 GUV` abschließen.
- Falsche Aussagen verbessern.
- Kostenvoranschlag **brutto** gegeben, Rückstellung netto bilden.
- Gemischte Fälle: Abgrenzung, Rückstellung oder normale Buchung? Fehlt in AK10 und WiKo, ist für das Selbstlernen aber am wichtigsten.

## Hier hakt es

- **Umsatzsteuer:** Versicherung, Kfz-Steuer, Grundsteuer, Zinsen und Gerichtskosten enthalten keine. Miete (wenn mit Umsatzsteuer vermietet), Werbung und Anwalt schon. Wer beim Kontoauszug nicht umrechnet, grenzt zu viel ab.
- **Falscher Teil:** Der Teil des alten Jahres wird abgegrenzt statt der des neuen.
- **Seiten vertauscht:** Beide Punkte für den Buchungssatz sind weg, nur der für die Rechnung bleibt. Hilfe: Der Aufwand muss kleiner werden, also steht er im Haben.
- **Zu viel gebucht:** Die Zahlung im alten Jahr noch einmal hinzuschreiben, kostet einen Punkt, wenn kein Datum dabeisteht.
- **Auflösung statt Bildung** gebucht: Am 31.12. und am 01.01. stehen dieselben Konten, nur vertauscht. Datum davorschreiben.
- **Rückstellung mit Vorsteuer gebildet:** Es gibt noch keine Rechnung, also noch keine Vorsteuer.
- **PFE und PFAW** verwechselt, oder die Differenz aus brutto und netto gerechnet.
- **Rückstellung und Rücklage** verwechselt.

## Nötiges Vorwissen

Buchungssatz, Aufwands- und Ertragskonten, brutto → netto, Monate zählen. Das zeitanteilige Rechnen kennen sie aus der Abschreibung (`9.2.06-zeitanteilig`).

## Ideen für das Heft

- **Einstieg:** Saitgig bezahlt im Oktober die Versicherung für ein ganzes Jahr. Der Gewinn bricht ein, obwohl im Betrieb nichts passiert ist. Stimmt der Gewinn?
- **Passende Fälle:** Versicherung bei der Isarschild Versicherung AG, Kfz-Steuer, Grundsteuer (eigenes Gebäude), Werbung, Darlehenszinsen. Saitgig zahlt keine Miete für sein Gebäude. Für Mietaufwand braucht es einen Zusatzfall, etwa ein angemietetes Außenlager.
- **PRA:** Eine Nachbarfirma mietet Stellplätze oder einen Lagerraum. Besser nicht eine private Band: Raummiete ist nur dann mit Umsatzsteuer möglich, wenn der Mieter Unternehmer ist und selbst Vorsteuer abziehen darf (§ 9 UStG).
- **Zeiträume** nicht Ende Februar enden lassen (Schaltjahr, Regel zum Geschäftsjahr).
- **Rückstellung:** Die CNC-Fräse ist im Dezember defekt, `kolbinger` schickt einen Kostenvoranschlag und kommt erst im Januar.
- **Selbst erschließen:** Zeitstrahl und Aufteilung gelingen allein. Die Konten ARA und PRA muss man zeigen.
- **Reihenfolge:** Begriffe, Aufteilen ohne Buchung, ARA ohne Umsatzsteuer, ARA brutto, PRA, Rückstellung bilden, auflösen, gemischte Fälle.

## Weglassen oder kurz halten

- Aufwand oder Ertrag des alten Jahres, der erst im neuen bezahlt wird (sonstige Forderungen und Verbindlichkeiten): steht nicht im Lehrplan.
- Weitere Rückstellungsarten (Pensionen, Garantie) höchstens nennen. „u. a.“ im Lehrplan lässt hier Spielraum.
- § 253 HGB und drohende Verluste (WiKo) weglassen.

## Material dazu

| Quelle | Inhalt | Brauchbar für |
|---|---|---|
| AK10 1.1.1 | vier Begriffe, zwei Gründe | Begriffe (Mischfälle fehlen) |
| AK10 1.1.3 | ARA an der Kfz-Steuer, Beleg, Zeitstrahl, beide Buchungen | geführtes erstes Beispiel |
| AK10 1.1.4 | PRA an einer Pacht, Beleg mit netto und Umsatzsteuer | Regel „nur netto abgrenzen“ |
| AK10 1.2.1, 1.2.2 | Rückstellung aus Kostenvoranschlag, drei Fälle der Auflösung | derselbe Fall mit drei Rechnungen, gut zum Vergleichen |
| WiKo 1.1 bis 1.4 | alles mit Text, Zeitstrecken, HGB, vier Fälle, Zusammenfassungen | Nachlesen, nur mit Korrekturen |
| JoJo S. 4 bis 14 | Übungen je Thema, ab S. 11 gemischt | Aufgabentypen |
| JoJo S. 155 bis 158 | AP-Vorbereitung, Anwaltsrechnung, Kontoauszüge | Prüfungsteil |

**AK10-Reihenfolge:** taugt für das Selbstlernen. Es fehlen ein Blatt zu 1.1.2 (Aufteilen ohne Buchung), eine ARA mit Umsatzsteuer (zuletzt zweimal in der AP) und Übungen: Je Thema gibt es nur ein Beispiel.

## Achtung: Widersprüche und Fehler im Material

**Nachgerechnete Fehler**

| Fundstelle | Fehler | Richtig |
|---|---|---|
| WiKo 1.2, Fall 1 (Lagerhalle) | 16 % Umsatzsteuer: 720,00 € und 5.220,00 € | 19 %: 855,00 € und 5.355,00 €. Abgrenzung 3.750,00 € stimmt |
| WiKo 1.2, Fall 2 (Büroraum) | 16 %: 240,00 € und 1.740,00 € | 19 %: 285,00 € und 1.785,00 €. Abgrenzung 500,00 € stimmt |
| WiKo 1.3, Prozess | Aufwandskonto `6160 FRI` | `6770 RBK` |
| WiKo 1.4, Fall 2 | PFAW **und** PFE je 300,00 €. Soll 3.332,00 €, Haben 3.632,00 € | nur `6990 PFAW` im Soll |
| WiKo 1.4, Fall 3 | Vorsteuer 408,30 € im Buchungssatz | 408,50 € wie in der Rechnung |
| JoJo Lösung zu Aufg. 7 (S. 6), 1.2 | `2900 ARA` mit 228,00 € | 800,00 € |
| JoJo Lösung zu Aufg. 12.7 (S. 157) | Vorsteuer 351,00 € | 351,50 € |
| AK10 1.1.4 | Überschrift „Aufteilung des Aufwands“ bei einer Pachteinnahme | Aufteilung des Ertrags |

Die übrigen Zahlen in AK10 LB 1, WiKo 1 und den genannten JoJo-Seiten stimmen.

**Unterschiedliche Regeln**

| Punkt | Quellen | Vorschlag für das Heft |
|---|---|---|
| Umsatzsteuer bei Prozesskosten | AK10: Gerichtskosten sind umsatzsteuerfrei, Anwalt nicht erwähnt. WiKo: beides zusammen „netto“, Rechnung dazu fehlt. JoJo: nur Anwaltsrechnung, durchgehend 19 % (Aufg. 12.2) | Gericht ohne, Anwalt mit 19 %. Im Heft als getrennte Rechnungen, Schwerpunkt Anwalt |
| Was ist ungewiss? | AK10: Höhe **und/oder** Fälligkeit. JoJo (Aufg. 11, 12.4) und WiKo: beides. Vokabelheft: oder | „und/oder“. Keine Richtig-falsch-Aufgabe, die davon abhängt |
| Warum netto zurückstellen? | WiKo: weil die Höhe noch nicht feststeht | Besser: Vorsteuer gibt es erst mit der Rechnung, und sie ist kein Aufwand |
| „periodenfremd“ | JoJo nennt so auch den Teil des neuen Jahres bei ARA und PRA | nur für `5490 PFE` und `6990 PFAW` verwenden |
| Name der Buchung | JoJo und ISB auch „Vorabschlussbuchung (VAB)“, AP und AK10 „vorbereitende Abschlussbuchung“ | AP-Begriff, VAB einmal erwähnen |
