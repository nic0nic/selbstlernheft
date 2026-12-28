# Abgleich der fünf Konzepte (Helene)

Stand 24.12.2026, abgeschlossen. Geprüft: CLAUDE, PROMPT, STAND, Saitgig, Lehrplan und alle fünf Konzepte. Summen, Reihenfolgen, IDs und Konten liefen per Skript, dazu über 100 Fallzahlen aus allen LB. AP-Aufgaben wurden im Skill nachgelesen: für LB 01 alle, für LB 02 bis 05 die ganzen Aufgaben und eine Auswahl der Teilaufgaben.

**Nachtrag 24.12.2026:** LB 02 bis 05 sind an die erste Rückmeldung der Lehrkraft angepasst, die Kann-Punkte sind dabei erledigt.

**Ergebnis:** Kein offener Befund „muss“, 1 „sollte“, 0 „kann“. Alle 43 IDs existieren, es gibt keine Zirkel.

## 1. Gesamttabelle der Abschnitte

E und Ü sind Seiten, „gedruckt“ = E + Ü ohne Zusammenfassung. „Pflicht“ löst eine Warnung aus, „hilfreich“ nicht.

| ID | Bereich | E | Ü | gedruckt | Min. | Pflichtvoraussetzungen | hilfreich |
|---|---|---:|---:|---:|---:|---|---|
| **LB 01** | | | | | | | |
| `9.1.1-fuehrungsaufgaben` | Führung | 1,25 | 0,5 | 1,75 | 40 | – | – |
| `9.1.2-leitungssysteme` | Führung | 2,75 | 1,5 | 4,25 | 90 | – | – |
| `9.1.3-fuehrungsstile` | Führung | 2 | 1 | 3 | 55 | – | – |
| `9.1.4-fuehrungstechniken` | Führung | 1 | 0,5 | 1,5 | 35 | – | `9.1.3-fuehrungsstile` |
| `9.1.5-unternehmerlohn` | Geld des Unternehmers | 2 | 1 | 3 | 60 | – | – |
| `9.1.6-privatkonto` | Geld des Unternehmers | 2,5 | 1,5 | 4 | 80 | – | `9.1.5-unternehmerlohn` |
| `9.1.7-privatabschluss` | Geld des Unternehmers | 3,5 | 2 | 5,5 | 110 | `9.1.6-privatkonto` | – |
| **LB 02** | | | | | | | |
| `9.2.01-investition` | Vor dem Kauf | 2 | 1 | 3 | 50 | – | – |
| `9.2.02-anschaffungskosten` | Vor dem Kauf | 1,5 | 1,5 | 3 | 60 | – | – |
| `9.2.03-abschreibung-linear` | Vor dem Kauf | 2 | 1 | 3 | 65 | – | `9.2.02-anschaffungskosten` |
| `9.2.04-investitionsrechnung` | Vor dem Kauf | 3 | 2 | 5 | 115 | `9.2.03-abschreibung-linear` | `9.2.01-investition` |
| `9.2.05-kauf-buchen` | Kauf und Jahresende | 1,5 | 1,5 | 3 | 60 | `9.2.02-anschaffungskosten` | – |
| `9.2.06-zeitanteilig` | Kauf und Jahresende | 1,5 | 1,5 | 3 | 65 | `9.2.03-abschreibung-linear` | – |
| `9.2.07-abschreibung-buchen` | Kauf und Jahresende | 2 | 1 | 3 | 65 | `9.2.05-kauf-buchen`, `9.2.06-zeitanteilig` | – |
| `9.2.08-gwg` | Kauf und Jahresende | 1,5 | 1,5 | 3 | 65 | `9.2.05-kauf-buchen`, `9.2.07-abschreibung-buchen` | – |
| `9.2.09-immobilie` | Rund um die Anlagen | 2,5 | 1,5 | 4 | 85 | `9.2.02-anschaffungskosten`, `9.2.05-kauf-buchen`, `9.2.06-zeitanteilig`, `9.2.07-abschreibung-buchen` | – |
| `9.2.10-kreislauf` | Rund um die Anlagen | 1,5 | 0,5 | 2 | 45 | `9.2.03-abschreibung-linear` | – |
| `9.2.11-laufende-kosten` | Rund um die Anlagen | 1 | 1 | 2 | 40 | `9.2.05-kauf-buchen` | – |
| `9.2.12-gemischt` | Rund um die Anlagen | 0 | 2 | 2 | 60 | `9.2.01-investition`, `9.2.02-anschaffungskosten`, `9.2.04-investitionsrechnung`, `9.2.05-kauf-buchen`, `9.2.06-zeitanteilig`, `9.2.07-abschreibung-buchen` | – |
| **LB 03** | | | | | | | |
| `9.3.01-finanzierungsregel` | A Kapital und Eigenfinanzierung | 2,5 | 0,5 | 3 | 70 | – | `9.2.02-anschaffungskosten` |
| `9.3.02-eigenkapitalquote` | A Kapital und Eigenfinanzierung | 1,5 | 0,5 | 2 | 40 | – | `9.3.01-finanzierungsregel` |
| `9.3.03-eigenfinanzierung` | A Kapital und Eigenfinanzierung | 2 | 1 | 3 | 60 | – | `9.3.02-eigenkapitalquote`, `9.1.6-privatkonto` |
| `9.3.04-zinsrechnung` | B Bankkredit | 2 | 1,5 | 3,5 | 90 | – | – |
| `9.3.05-darlehensarten` | B Bankkredit | 2,5 | 1 | 3,5 | 75 | – | `9.3.04-zinsrechnung` |
| `9.3.06-effektivzins` | B Bankkredit | 3 | 2 | 5 | 110 | `9.3.04-zinsrechnung` | `9.3.05-darlehensarten` |
| `9.3.07-kredite-buchen` | B Bankkredit | 1,5 | 1,5 | 3 | 70 | `9.3.05-darlehensarten` | `9.3.06-effektivzins` |
| `9.3.08-kontokorrent` | C Kurzfristige Kredite | 2 | 1 | 3 | 65 | – | `9.3.04-zinsrechnung`, `9.3.07-kredite-buchen` |
| `9.3.09-lieferantenkredit` | C Kurzfristige Kredite | 2 | 2 | 4 | 80 | `9.3.04-zinsrechnung`, `9.3.08-kontokorrent` | – |
| `9.3.10-alternativen` | D Alternativen und Entscheidung | 2 | 1 | 3 | 55 | – | `9.3.05-darlehensarten`, `9.3.08-kontokorrent` |
| `9.3.11-entscheidung` | D Alternativen und Entscheidung | 2 | 2 | 4 | 80 | `9.3.01-finanzierungsregel`, `9.3.03-eigenfinanzierung`, `9.3.05-darlehensarten`, `9.3.10-alternativen` | `9.3.02-eigenkapitalquote`, `9.3.08-kontokorrent`, `9.3.06-effektivzins`, `9.3.07-kredite-buchen`, `9.3.09-lieferantenkredit` |
| **LB 04** | | | | | | | |
| `9.4.1-magisches-dreieck` | A Geld anlegen | 4 | 1,5 | 5,5 | 100 | – | – |
| `9.4.2-zinsertraege` | A Geld anlegen | 2 | 1,5 | 3,5 | 75 | – | `9.3.04-zinsrechnung`, `9.4.1-magisches-dreieck` |
| `9.4.3-sachwerte` | A Geld anlegen | 2 | 1 | 3 | 50 | – | `9.4.1-magisches-dreieck`, `9.2.09-immobilie` |
| `9.4.4-boerse` | B Börse und Streuung | 4 | 2 | 6 | 105 | – | `9.4.1-magisches-dreieck`, `9.3.03-eigenfinanzierung` |
| `9.4.5-aktienkauf` | C Aktien rechnen und buchen | 4,5 | 2 | 6,5 | 115 | – | `9.4.4-boerse`, `9.2.05-kauf-buchen` |
| `9.4.6-aktienverkauf` | C Aktien rechnen und buchen | 4,5 | 2 | 6,5 | 125 | `9.4.5-aktienkauf` | – |
| `9.4.7-entscheidung` | C Aktien rechnen und buchen | 1,5 | 1,5 | 3 | 90 | `9.4.1-magisches-dreieck`, `9.4.2-zinsertraege`, `9.4.4-boerse`, `9.4.5-aktienkauf`, `9.4.6-aktienverkauf` | `9.4.3-sachwerte` |
| **LB 05** | | | | | | | |
| `9.5.1-zahlungsverzug` | A Vom Verzug zum Ausfall | 2,5 | 1 | 3,5 | 80 | `9.3.04-zinsrechnung` | – |
| `9.5.2-zweifelhaft` | A Vom Verzug zum Ausfall | 4,5 | 1,5 | 6 | 115 | – | `9.5.1-zahlungsverzug` |
| `9.5.3-ausfall` | A Vom Verzug zum Ausfall | 4,5 | 2 | 6,5 | 135 | `9.5.2-zweifelhaft` | – |
| `9.5.4-wertberichtigung` | B Jahresende und Vorsorge | 3,5 | 2 | 5,5 | 105 | `9.5.2-zweifelhaft`, `9.5.3-ausfall` | – |
| `9.5.5-factoring` | B Jahresende und Vorsorge | 1 | 0,5 | 1,5 | 35 | – | `9.5.3-ausfall`, `9.3.10-alternativen` |
| `9.5.6-kompass` | B Jahresende und Vorsorge | 1,5 | 1,5 | 3 | 60 | `9.5.1-zahlungsverzug`, `9.5.2-zweifelhaft`, `9.5.3-ausfall`, `9.5.4-wertberichtigung` | `9.5.5-factoring` |

**Summen**

| LB | E | Ü | Z | gedruckt | Obergrenze | Min. Abschnitte | Min. Zusammenfassungen | gesamt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 | 15 | 8 | 2 | 25 | 25 | 470 | 20 | 490 |
| 02 | 20 | 16 | 3 | 39 | 39 | 775 | 45 | 820 |
| 03 | 23 | 14 | 4 | 41 | 41 | 795 | 40 | 835 |
| 04 | 22,5 | 11,5 | 3 | 37 | 39 | 660 | 30 | 690 |
| 05 | 17,5 | 8,5 | 2 | 28 | 28 | 530 | 20 | 550 |
| **Summe** | **98** | **58** | **14** | **170** | **172** | **3.230** | **155** | **3.385** |

**Reihenfolgen, per Skript geprüft (beide ohne Warnung)**
- Empfohlen: LB 01 bis 05, in jedem LB wie in der Tabelle.
- Lehrplan: LB 01 wie empfohlen · LB 02 abschreibung-linear, kreislauf, investition, investitionsrechnung, anschaffungskosten, kauf-buchen, zeitanteilig, abschreibung-buchen, immobilie, gwg, laufende-kosten, gemischt · LB 03 Nr. 2, 1, 3, 5, 4, 10, 6, 7, 8, 9, 11 · LB 04 Nr. 1, 3, 2, 4, 5, 6, 7 · LB 05 Nr. 2, 1, 3, 4, 5, 6.
- Einzige Pflicht über LB-Grenzen: `9.3.04-zinsrechnung` für `9.5.1-zahlungsverzug`.

## 2. Zeitleiste

| Zeit | Vorgang | LB |
|---|---|---|
| 01.01.{{GJ}} | Bilanz: EK 312.000,00 €, BK 39.000,00 €, Forderungen 119.000,00 € | Saitgig |
| monatlich, vierteljährlich | Entnahmen, private Absicherung, Steuern | 01 |
| 01.01. bis 31.12. | Maschinenversicherung 1.200,00 € | 02 |
| 01.04. bis 25.04. | Konto 12.000,00 → –28.000,00 → –12.000,00 → 18.000,00 €, nach Zinsen und Gebühr 17.887,10 € | 03 |
| 10.04. | Lieferung der CNC-Fräse, 80.000,00 € netto auf Ziel | 02 |
| 25.04. | Rechnung Dreiklinger fällig, 14.280,00 € | 05 |
| 10.06. | Mahnung Dreiklinger, +236,35 € | 05 |
| 15.06. | Wiesgruber und Ottenhofer werden zweifelhaft (Insolvenzantrag Ottenhofer 12.06.) | 05 |
| Ende Juni | Dreiklinger zahlt | 05 |
| 20.07. | Ottenhofer fällt ganz aus, 8.000,00 € netto | 05 |
| 01.08. | Insolvenzverfahren Wiesgruber eröffnet | 05 |
| August | Kombi 36.000,00 € | 02 |
| September | 30.000,00 € frei, drei Töpfe; Festgeld für neun Monate | 04 |
| September, „Angenommen“ | Holzlager 200.000,00 € | 02 |
| Oktober | Aktienkauf 11.918,00 €; Büromöbel; Absauganlage 24.000,00 € | 04, 02 |
| 10.12. / 20.12. | Quote Wiesgruber 40 % / Ottenhofer-Inhaber zahlt 3.570,00 € | 05 |
| 31.12.{{GJ}} | EK 377.000,00 € (01) · Restbuchwert Fräse 68.000,00 € (02) · Forderungen 171.360,00 €, EWB 9.700,00 €, PWB 1.200,00 € (05) | 01, 02, 05 |
| Mai / Juni {{GJ+1}} | Dividenden 258,00 € / Festgeld fällig, Lackierkabine | 04 |
| Mai / Oktober {{GJ+2}} | Dividenden 138,00 € / Verkauf Alpenquell und Isarwerk | 04 |

Ohne Datum: Finanzierung der Fräse mit 39.000,00 € auf dem Konto (LB 03, 7.1), Zupfinger 47.600,00 € mit 90 Tagen Ziel (LB 03, LB 05).

**Bewertung:** Der knappe April und das freie Geld im September widersprechen sich nicht. EK 377.000,00 € rechnet mit dem Gewinn eines normalen Jahres, ohne Ausfälle aus LB 05 und ohne Fräse. Das deckt die Regel in Saitgig.md, dass die Bilanz nicht fortgeschrieben wird.

## 3. LB 01 (für den Bau von „Geld des Unternehmers“)

- Personen, Preise, Absatz, Gewinn und EK stimmen mit Saitgig.md überein. Alle Beträge in Kapitel 5 und 6.3 bis 6.7 sind nachgerechnet.
- Innere Probe: 2.250,00 + 1.750,00 + 900,00 = 4.900,00 € im Monat. Die Entnahmen passen also genau zur Existenzsicherung.
- Alle 14 AP-Verweise und die Punkte (25) stimmen. Jede Aufgabe ist mit dem Stoff ihres Abschnitts lösbar.
- **Kein Hindernis für den Bau.** Geändert wurde nur die Zeile zur Reihenfolge „Lehrplan“.

## 4. Offene Befunde

### Muss
Keiner. (M1 Wiesgruber wurde am 23.12. von der Organisation behoben.)

### Sollte
- **S8 Zusammenfassungen bei abgewählten Abschnitten (Organisation).** Nur LB 01 regelt, dass ein Block entfällt, wenn sein Abschnitt fehlt. Vorschlag: Regel für alle LB in CLAUDE.md, jeder Block der Zusammenfassung trägt die ID seines Abschnitts.

### Kann
Keiner mehr offen. Erledigt am 24.12.2026:
- **K1** LB 04 und LB 05 rechnen 10 Minuten je Zusammenfassung. LB 02 bleibt bei 15.
- **K4** In LB 02, 7.2 heißt das zweite Beispiel jetzt „Schleifmaschine“ statt „Bandsäge“.
- **K5** LB 03 sagt überall „CNC-Fräse“, außer in Überschriften.
- **K6** LB 02 bis 05 verwenden dieselben Wörter: hilfreich, Übungen, Schreibplatz, Kasten „Das ist der Fall“. Das Konzept LB 01 ist freigegeben und bleibt, wie es ist.
- **K7** Aufgabennummern sind Lernbereich.Abschnitt.Aufgabe und werden nie neu vergeben.
- **K8** `9.2.12-gemischt` gehört zum Bereich „Rund um die Anlagen“ und steht vor dessen Zusammenfassung.
- **K9** Sechs Einstiege sind ausgetauscht. Mit Irrtum oder Zweifel beginnen noch 12 von 43 Abschnitten (LB 01 3, LB 02 3, LB 03 2, LB 04 3, LB 05 1).
- **K10** Ben irrt noch sechsmal statt neunmal.
- **K11** `9.4.3-sachwerte` ist für `9.4.7-entscheidung` nur noch hilfreich.

## 5. Geprüft, stimmt überein

- **Fakten:** CNC-Fräse 80.000,00 €, 5 Jahre · Kreditlinie 70.000,00 € · Kontokorrentzins 9 % · Isarwerk: junge Aktien 24,00 € (LB 03), Kurs 25,00 € (LB 04) · Zupfinger 47.600,00 €, 90 Tage, 3 %, 1.428,00 €, 46.172,00 € (LB 03, LB 05).
- **Doppelungen:** Die Zinsrechnung wird nur in LB 03 entwickelt, LB 04 hat eine Werkzeugkarte, LB 05 einen Erinnerungskasten. Factoring ist wie entschieden geteilt. Zinstage überall 30/360, Starttag zählt nicht.
- **Konten:** Alle Nummern und Kürzel stehen so in `kontenplan.md`.
- **Lehrplan:** Zwischen den LB fällt nichts durch. Die praxisorientierte Maßnahme kommt auf Entscheidung der Lehrkraft nicht ins Heft (S7 geschlossen).
- **AP doppelt:** Jede Teilaufgabe steht in genau einem Abschnitt. Gewollt doppelt sind nur ganze Aufgaben zum Training: 2023 NT 3, 2024 HT 4, 2025 NT 4 in `9.3.11-entscheidung` und 2023 HT 7, 2025 HT 6 in `9.5.6-kompass`. 2025 HT 2 steht ganz in `9.4.7-entscheidung`, davor nur 2.4 in `9.4.2-zinsertraege`.
- **AP-Zahl in LB 02** (früher K10): 2023 HT 6.4 zählt im Skill zu einem anderen LB, 2023 NT 3.2.5 steht mit Absicht in keinem Heft (Entscheidung 24.12.2026): Der Lösungsvorschlag nimmt den Auszahlungsbetrag des Darlehens als Anschaffungskosten. Kein Fehler.
- **Entscheidungen der Lehrkraft:** alle umgesetzt.

## 6. Protokoll meiner Änderungen (24.12.2026)

| Datei | Stelle | vorher | nachher |
|---|---|---|---|
| LB 01 | Kapitel 3 | – | Zeile: Reihenfolge „Lehrplan“ = 1 bis 7 (K2) |
| LB 02 | Kapitel 4 | kauf-buchen → immobilie → zeitanteilig → abschreibung-buchen → gwg, „Warnungen bei immobilie“ | kauf-buchen → zeitanteilig → abschreibung-buchen → immobilie → gwg, „löst keine Warnung aus“ (S5) |
| LB 02 | 7.9 | Saitgig kauft im September … | „Angenommen, Saitgig kauft im September …“ (S4) |
| LB 02 | Kapitel 9 | Nur in diesem Abschnitt, Ausgangsbilanz unberührt | dazu „als Annahme“ und Hinweis auf LB 04 (S4) |
| LB 02 | 7.10 | Begriffe Substanzerhaltung und Selbstfinanzierung. | dazu ein Satz zur anderen Bedeutung (S2) |
| LB 02 | 7.11 | Stellplatzmiete | Standmiete auf einer Messe (S3) |
| LB 03 | 7.8, Überschrift | „Vorschlag für den Prototyp“ | gestrichen (S1) |
| LB 03 | 7.3 | – | ein Satz zu Selbstfinanzierung bei Abschreibungen (S2) |
| LB 03 | 7.11, AP | „LB 02“, „Jgst. 8“ ohne IDs | genaue IDs je Teilaufgabe für 2023 NT 3, 2024 HT 4, 2025 NT 4 (S6) |
| LB 03 | Kapitel 1 | stiller Gesellschafter „vorläufig festgelegt“ | „Entscheidung der Lehrkraft“, Verweis auf Abweichungen.md |
| LB 03 | Kapitel 9 | Reihenfolge als offene Frage, Gesellschafter „noch änderbar“ | beides als entschieden, „Offene Fragen: keine“ |
| LB 04 | Kapitel 4 | „Der Entwurf LB 03 trägt es als Voraussetzung ein …“ | „LB 03 gibt das ebenso an.“ (K3) |
| LB 04 | Kapitel 7 | Hinweis zu veraltetem Wortlaut in STAND.md | gestrichen, erledigt (K3) |

**Nach der Rückmeldung der Lehrkraft (24.12.2026)**

| LB | Art | Änderung |
|---|---|---|
| 02 bis 05 | Regeln | je ein Satz zu Aufgabennummern, Lücken, Kreiszahlen und „Saitgig nicht erneut vorstellen“; Wörter vereinheitlicht |
| 02 | Lücken | Lückensatz zum Abschreibungssatz → Auftrag; Weg der 37,50 € → Stationen nummerieren; Textlücken nach AP-Form 2025 bleiben, die Antworten stehen in der Grafik |
| 02 | Kreiszahlen | 7.4, 7.5, 7.7, 7.9 |
| 02 | Einstiege | 7.5 und 7.9 ohne Irrtum von Ben |
| 02 | Aufbau | 7.12 vor Zusammenfassung 3, Bereich 3 jetzt 5 + 5 + 1 Seiten, Schleifmaschine |
| 03 | Lücken | Tilgungspläne: Jahr 1 vorgerechnet, Jahr 2 als Rechenauftrag; Wortspeicher zur Merkmalstabelle und zum Formelgerüst |
| 03 | Ein Schema | Goldene Finanzierungsregel mit einer Ungleichung statt zwei; Effektivzins nur als Formel mit Tagen. Die drei Zinsformeln K, p, t bleiben |
| 03 | Kreiszahlen | 7.6, 7.7, 7.9 |
| 03 | Einstiege | 7.7 und 7.9 ohne Irrtum, „CNC-Fräse“ überall |
| 04 | Ein Schema | Aktienkauf, Aktienverkauf und Rückwärtsrechnung mit demselben Schema; gesichert wird nur die Tageszinsformel |
| 04 | Kreiszahlen | 6.5, 6.6 |
| 04 | Einstiege | 6.2 und 6.5 ohne Irrtum, neue Überschrift „Woher kommen die 36,00 €?“ |
| 04 | Auswahl, Zeit | `9.4.3-sachwerte` nur hilfreich, 30 min für Zusammenfassungen |
| 05 | Lücken | Schaubild zur Insolvenz fertig beschriftet, dazu drei Wege einzeichnen; Entscheidungsbaum bleibt, die Antworten stehen direkt darüber |
| 05 | Ein Schema | vollständiger und teilweiser Ausfall mit demselben Schema; Kurzfassung des Baums gestrichen |
| 05 | Kreiszahlen | 7.1, 7.3 |
| 05 | Figuren, Zeit | Emil statt Ben in 7.3 b, 20 min für Zusammenfassungen |

## 7. Fragen an die Lehrkraft

Keine.
