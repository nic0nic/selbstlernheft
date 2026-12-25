# LB 03: Vollkostenrechnung

Ca. 30 Stunden, der größte Lernbereich. In jeder AP 2023 bis 2025, zusammen 48 Punkte.

## Das Wichtigste in fünf Sätzen

1. Die Buchhaltung (Rechnungskreis I) zeigt den Gesamterfolg nach außen, die Kosten- und Leistungsrechnung (Rechnungskreis II) dient der Planung im Betrieb.
2. **Einzelkosten** gehören direkt zu einem Produkt, **Gemeinkosten** betreffen mehrere oder alle Produkte.
3. Der Betriebsabrechnungsbogen (BAB) verteilt die Gemeinkosten auf vier Kostenstellen.
4. Daraus entstehen **Zuschlagssätze**.
5. Mit ihnen berechnet man die Selbstkosten: für einen Zeitraum (Gesamtrechnung) oder für ein Stück.

## Kernstoff

**Drei Fragen, drei Teile:** Kostenarten (welche Kosten?), Kostenstellen (wo?), Kostenträger (wofür?).

**Vom Aufwand zu den Kosten**

| Begriff | Bedeutung | Beispiel |
|---|---|---|
| Ausgabe, Einnahme | Geld fließt ab oder zu | Kunde überweist |
| Aufwand, Ertrag | Werte werden verbraucht oder fließen zu | Forderungsausfall |
| Kosten, Leistungen | betrieblicher Aufwand oder Ertrag | Holzverbrauch, Gitarrenverkauf |
| neutraler Aufwand, neutraler Ertrag | betriebsfremd, periodenfremd oder außergewöhnlich | `7460 VAWP`, `6990 PFAW` |
| Anderskosten | in der KLR mit anderem Betrag | kalkulatorische Abschreibung (vom Wiederbeschaffungswert) |
| Zusatzkosten | nur in der KLR, kein Aufwand | kalkulatorischer Unternehmerlohn |

- Betriebsergebnis = Leistungen – Kosten
- Gesamtergebnis = Betriebsergebnis + neutrales Ergebnis. Das stimmt nur **ohne** kalkulatorische Kosten. Mit ihnen kommt das Ergebnis der kostenrechnerischen Korrekturen dazu.
- Konten mit **Stern** im Kontenplan gehen in die KLR ein. Ohne Stern sind z. B. `5400 EMP`, `5490 PFE`, `6950 ABFO`, `6990 PFAW`, `7460 VAWP`.

**Kostenarten**

| Art | Beispiele |
|---|---|
| Einzelkosten | Fertigungsmaterial (Holz, Tonabnehmer), Fertigungslöhne |
| Sondereinzelkosten der Fertigung | Lizenz, Schablone, Modell, Spezialwerkzeug |
| Gemeinkosten | Gehälter, Strom, Abschreibung, Hilfsstoffe wie Schrauben |

**Verteilung im BAB:** direkt nach Belegen oder Zählern, sonst mit einem Schlüssel. Rechenweg: Betrag durch Summe der Anteile, dann mal Anteil der Kostenstelle.

| Schlüssel | Maßstab | Beispiele |
|---|---|---|
| Mengenschlüssel | m², kWh, Beschäftigte | Miete, Heizung, Strom |
| Zeitschlüssel | Arbeits- oder Maschinenstunden | Hilfslöhne, Reparaturen |
| Wertschlüssel | Wert der Anlagen | Abschreibung, Zinsen |

Feste Prozentsätze gibt es auch, z. B. beim Unternehmerlohn. Die AP fragte nur nach dem Maßstab für Miete (m²), nicht nach den drei Namen.

**Zuschlagssätze** (Gemeinkosten · 100 : Zuschlagsgrundlage)

| Kostenstelle | Zuschlagsgrundlage |
|---|---|
| Material | Fertigungsmaterial |
| Fertigung | Fertigungslöhne |
| Verwaltung, Vertrieb | Herstellkosten des Umsatzes, deshalb auch gemeinsamer Satz möglich |

**Das zentrale Schema**, abgestimmt auf die Jahreszahlen in `Saitgig.md` (Vorschlag)

| Posten | Satz | Jahr in € | eine „Riff One“ in € |
|---|---:|---:|---:|
| Fertigungsmaterial | | 420.000,00 | 215,00 |
| + Materialgemeinkosten | 10 % | 42.000,00 | 21,50 |
| **Materialkosten** | | **462.000,00** | **236,50** |
| Fertigungslöhne | | 200.000,00 | 90,00 |
| + Fertigungsgemeinkosten | 165 % | 330.000,00 | 148,50 |
| + Sondereinzelkosten der Fertigung | | 8.000,00 | 0,00 |
| **Fertigungskosten** | | **538.000,00** | **238,50** |
| **Herstellkosten der Erzeugung** (je Stück nur „Herstellkosten“) | | **1.000.000,00** | **475,00** |
| – Mehrbestand, + Minderbestand | | 0,00 | entfällt |
| **Herstellkosten des Umsatzes** | | **1.000.000,00** | entfällt |
| + Verwaltungsgemeinkosten | 18 % | 180.000,00 | 85,50 |
| + Vertriebsgemeinkosten | 12 % | 120.000,00 | 57,00 |
| **Selbstkosten** (gesamt: des Umsatzes, Gesamtkosten) | | **1.300.000,00** | **617,50** |

- Links ist es die Kostenträgerzeitrechnung, rechts die Kostenträgerstückrechnung.
- **Probe:** Aufwand 1.234.000,00 € + Unternehmerlohn 66.000,00 € (aus 9.1) = 1.300.000,00 €. Betriebsergebnis also 34.000,00 € statt 100.000,00 € Gewinn. Vereinfacht: keine neutralen Posten, kalkulatorische gleich bilanzielle Abschreibung.
- **Alle Produkte zusammen** ergeben genau die Jahressummen:

| Produkt | Material | Löhne | Sondereinzelkosten | Selbstkosten | Gewinn je Stück |
|---|---:|---:|---:|---:|---:|
| Riff One | 215,00 € | 90,00 € | – | 617,50 € | 22,50 € (3,64 %) |
| Lagerfeuer | 95,00 € | 70,00 € | – | 377,00 € | 3,00 € |
| Tiefgang | 245,00 € | 95,00 € | 20,00 € (Lizenz) | 703,63 € | 16,37 € |

- Die 588,00 € aus dem ersten Entwurf passten nicht: Die beiden anderen Produkte hätten zusammen 23.200,00 € Verlust gemacht.
- **Angebotspreis:** Danach geht es mit dem Schema aus 8.4 weiter. Bei 20 % Rabatt ohne Skonto wird aus 640,00 € ein Listenverkaufspreis von 800,00 €.

**Was wird bei der Preiskalkulation verlangt?**

| Art | Lehrplan | AP 2023–2025 | im Heft |
|---|---|---|---|
| Vorwärts (Selbstkosten → Listenpreis) | 8.4, Angebotspreis in 10.3 | 2024 NT 3.2.1 (4), 2025 HT 8.5 (1) | ja |
| Differenz (Gewinn gesucht) | 8.4 | 2023 NT 4.2.1 (5), 2024 HT 3.2.2 (5), 2025 NT 1.5 (3) | ja, kurz auffrischen |
| Rückwärts vom Listenpreis bis zum Fertigungsmaterial | nein | nie | höchstens freiwilliges Training |

Kurze Rückwärtsschritte im selben Schema lohnen sich aber: von Materialkosten auf Fertigungsmaterial (vermehrter Grundwert) oder von den Selbstkosten auf die Herstellkosten des Umsatzes. Beides zeigt die ISB-Handreichung (S. 88 und 93).

## So fragt die AP

| Inhalt | Aufgaben (Punkte) |
|---|---|
| **Selbstkosten des Umsatzes** | 2023 HT 6.2 (6), 2024 HT 3.1.5 (5), 2024 NT 3.1.2 (5), 2025 NT 5.3 (3) |
| Herstellkosten | 2025 HT 8.4 (5, je Stück, mit Obergrenze), 2025 NT 5.1.4 (4) |
| Selbstkosten je Stück | 2023 NT 4.1.2 (3) |
| Zuschlagssatz | 2023 HT 6.1.3, 2024 HT 3.1.4, 2025 NT 5.1.1 (je 1) |
| Zuschlagsgrundlage, Verteilungsgrundlage nennen | 2023 NT 4.1.1, 2024 HT 3.1.1 (je 1) |
| Einzel- und Gemeinkosten unterscheiden | 2023 HT 6.3 (2) |
| Sondereinzelkosten, Beispiel | 2024 NT 3.1.1, 2025 NT 5.1.2 (je 1) |
| Zusatzkosten, betriebliche Steuern | 2024 HT 3.1.3, 3.1.2 (je 1) |
| Falsche Aussage berichtigen | 2025 NT 5.1.3 (2) |
| Kosten steigen oder senken: Prozent, Grund, Beispiel | 2023 HT 6.1.1 (2), 6.1.2 (1), 2023 NT 4.1.3 (1) |

- **Die Selbstkosten des Umsatzes sind der Schwerpunkt:** 19 der 48 Punkte.
- Die Zahlen stehen in Diagrammen, in einem unvollständigen BAB oder in Kärtchen. Das Heraussuchen ist die eigentliche Hürde.
- Ein ganzer BAB musste nie ausgefüllt werden, nur gelesen.
- ISB (S. 80/81): ein Punkt je Block, einer für das Schema mit Fachbegriffen. Regelfall 6 Punkte für die Gesamtrechnung, 5 je Stück.

## Hier hakt es

- **Bestandsveränderung mit falschem Vorzeichen.** Mehrbestand: hergestellt, aber nicht verkauft, also abziehen. Minderbestand: zusätzlich aus dem Lager verkauft, also dazu.
- **Unfertige und fertige Erzeugnisse** können sich gegenläufig verändern. Beide einzeln aus Anfangs- und Schlussbestand berechnen.
- **Falsche Grundlage** für Verwaltung und Vertrieb: Herstellkosten des Umsatzes, nicht der Erzeugung. Beide Sätze gelten von demselben Betrag, nicht nacheinander.
- **Zuschlagsgrundlage im BAB** nicht als Fertigungsmaterial oder Fertigungslöhne erkannt.
- **Sondereinzelkosten** vor dem Zuschlag addiert: Die Fertigungsgemeinkosten rechnet man nur von den Löhnen.
- **Kostenstelle und Kostenträger** verwechselt (2025 NT 5.1.3).
- **Einzelkosten = variabel, Gemeinkosten = fix?** Stimmt nicht immer. Strom für Maschinen ist variabel und trotzdem Gemeinkosten. Wichtig für LB 04.

## Nötiges Vorwissen

Prozentrechnung mit vermehrtem und vermindertem Grundwert, Dreisatz. Verkaufskalkulation (8.4), Unternehmerlohn (9.1), Abschreibung (9.2). Bestandsveränderung kennen sie aus 8.2 nur bei Werkstoffen.

## Ideen für das Heft

- **Einstieg:** Emil will die „Riff One“ für 560,00 € anbieten. Holz und Tonabnehmer kosten doch viel weniger. Antwort am Ende: 57,50 € unter den Selbstkosten. LB 04 greift den Fall wieder auf.
- **Zweites Rätsel:** 100.000,00 € Gewinn, aber nur 34.000,00 € Betriebsergebnis. Wo ist der Rest?
- **Selbst erschließen:** Kosten sortieren, Schlüssel vorschlagen, Vorzeichen am Lager überlegen. Das Schema selbst besser vormachen.
- **Kostenstellen passen zu den Personen:** Theresa (Material), Goran (Fertigung), Miriam (Verwaltung), Emil (Vertrieb).
- **Keine Miete:** Saitgig hat ein eigenes Gebäude. Für m² Heizung nehmen, Miete nur in einer Übung.
- **Sondereinzelkosten** erst beim zweiten Beispiel, dem „Tiefgang“.
- **Aufgabentypen:** fehlerhafte Tabelle prüfen, Werte aus Diagrammen holen, Aussagen berichtigen, Materialpreis steigt.
- **Bereiche:** A Kosten verstehen, B Kosten verteilen, C Selbstkosten gesamt, D Selbstkosten je Stück und Angebotspreis.

## Weglassen oder kurz halten

- **Ergebnistabelle:** Der Lehrplan nennt die beiden Rechnungskreise und die drei Ergebnisse, aber weder Tabelle noch Abgrenzungsrechnung. Die AP fragte nichts davon. Vorschlag: eine kleine Tabelle mit etwa sechs Konten, einmal geführt. Die Spalten für Korrekturen nur zeigen.
- **Sondereinzelkosten des Vertriebs:** Nur WiKo hat sie. Lehrplan, AP und ISB kennen nur die der Fertigung.
- **Unternehmen, Betrieb, Firma:** steht nicht in 10.3.
- Kostenstelleneinzelkosten, mehrstufiger BAB, Über- und Unterdeckung: weder Lehrplan noch AP.

## Material dazu

| Thema | AK10 | JoJo (Seite) | WiKo |
|---|---|---|---|
| Rechnungskreise, Begriffe | 3.1.2–3.1.4 | 44–45 | 3.1–3.3 |
| Ergebnistabelle | 3.1.5 | 46 (mit Korrekturen) | 3.4, gute Übersicht |
| Kalkulatorische Kosten | 3.1.6 | 45 | 3.5, Erklärung der Abschreibung |
| Kostenarten, Kostenstellen | 3.2.1, 3.2.2 | 47 | 3.6.1 |
| BAB, Schlüssel | 3.2.2, sehr gut | 48–49, 57, 60–61 | 3.6.2 |
| Zuschlagssätze, Gesamtrechnung | 3.2.2 (I–V), 3.2.3 | 50–54, 58, 60, 64 | 3.6.2, nur mit Korrektur |
| Stückrechnung | 3.2.3 | 55–56, 61, 66 | 3.6.3 |
| Preiskalkulation | 3.2.4 | 56, 59, 62 | 3.6.3 |
| AP-nahe Übungen | – | 168–174, beste Quelle | – |

**Reihenfolge in AK10:** Der Ablauf Arten, Stellen, Träger taugt, und das durchgehende Zahlenbeispiel ist stark. Für das Selbstlernen kommt aber zu viel Theorie vor der ersten Rechnung. Außerdem braucht man die Herstellkosten des Umsatzes schon mitten im BAB. Besser: mit Einzel- und Gemeinkosten beginnen, Rechnungskreise kürzen. Dann BAB, Sätze für Material und Fertigung, Herstellkosten, Bestandsveränderung und erst danach die Sätze für Verwaltung und Vertrieb.

## Achtung: Widersprüche und Fehler im Material

**Nachgerechnete Fehler**

| Fundstelle | Fehler | Richtig |
|---|---|---|
| AK10 3.2.4 Angebotskalkulation | Barverkaufspreis 2.949,69 € | 2.949,96 € (Rest stimmt) |
| AK10 3.2.4 Differenzkalkulation | Angabe: Material 630, Löhne 300. Lösung rechnet mit 700 und 400 | mit der Angabe 326,73 € Gewinn (23,02 %), mit den Lösungswerten 41,26 € (2,42 %) |
| dieselbe Lösung | Prozentspalte 12 % Rabatt | 10 %, der Betrag 200,00 € stimmt |
| AK10 3.1.2 | „Verluste bei Aktienkauf“ | Aktienverkauf |
| WiKo 3.6.2, BAB | Fertigungslöhne 71.500 € | 51.700 € |
| WiKo 3.6.2, Zuschlagssätze | Verwaltung 11.940 €, Vertrieb 9.940 € | 9.940 € und 6.970 € (Sätze und Summe stimmen) |
| WiKo 3.6.3, Listenverkaufspreis | rechnet mit 3.424,12 € statt der eben ermittelten 3.454,12 € | 4.584,65 € statt 4.544,84 € |
| WiKo 3.3 | Privatkonto mit Nummer 3000 | `3001 P` |
| WiKo 3.5 | alle kalkulatorischen Kosten seien Aufwendungen aus der Buchhaltung | gilt nicht für Zusatzkosten |
| JoJo Nr. 102 (S. 50) | Angaben widersprechen sich: 132.300 – 57.300 = 75.000 €, angegeben sind 85.544 € Materialkosten | Herstellkosten müssten 142.844 € sein |
| JoJo Lösung Nr. 108 | fertige und unfertige Erzeugnisse vertauscht | Ergebnis stimmt |
| JoJo Lösung Nr. 120 | Antwortsatz 180.800 € und 10,24 € | 181.100 € und 10,23 % |
| JoJo Lösung 15.13 Nr. 5 | Prozentspalte 109,92 % | 106,87 % |

**Verschiedene Regeln**

| Frage | Quellen | Im Heft |
|---|---|---|
| Verteilung nach Belegen | AK10: direkt, ohne Schlüssel. JoJo Nr. 116: Wertschlüssel | direkte Verteilung |
| Gehälter | JoJo Nr. 96: Zeitschlüssel. AK10: Zahl der Beschäftigten, also Menge | Maßstab immer angeben, nicht danach fragen |
| Entwicklungskosten | JoJo: Sondereinzelkosten. AK10: Kostenstelle Fertigung | als Beispiel meiden |
| Teile der Kostenrechnung | WiKo: vier (mit Kontrolle). Sonst drei | drei |

## Fragen an die Lehrkraft

1. Reicht die Ergebnistabelle in klein, oder sollen die Schüler sie wie in JoJo mit Korrekturspalten ganz ausfüllen?
2. Soll die Rückwärtskalkulation bis zum Fertigungsmaterial (AK10 3.2.4) als freiwilliges Training ins Heft?
3. Zählen Fremdbauteile wie Tonabnehmer bei dir zum Fertigungsmaterial? AK10 und Kontenplan nennen dort nur Rohstoffe. Die Zahlen oben rechnen sie mit.
