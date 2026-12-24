# Abgleich der fünf Konzepte (Helene)

Stand 24.12.2026, abgeschlossen. Geprüft: CLAUDE, PROMPT, STAND, Saitgig, Lehrplan und alle fünf Konzepte. Summen, Reihenfolgen, IDs und Konten liefen per Skript, dazu über 100 Fallzahlen aus allen LB. AP-Aufgaben wurden im Skill nachgelesen: für LB 01 alle, für LB 02 bis 05 die ganzen Aufgaben und eine Auswahl der Teilaufgaben.

**Ergebnis:** Kein offener Befund „muss“, 1 „sollte“, 9 „kann“. Alle 43 IDs existieren, es gibt keine Zirkel.

## 1. Gesamttabelle der Abschnitte

E und Ü sind Seiten, „gedruckt“ = E + Ü ohne Zusammenfassung. „Pflicht“ löst eine Warnung aus, „hilfreich“ nicht.

| ID | Bereich | E | Ü | gedruckt | Min. | Pflichtvoraussetzungen | hilfreich |
|---|---|---:|---:|---:|---:|---|---|
| **LB 01** | | | | | | | |
| `9.1-fuehrungsaufgaben` | Führung | 1,25 | 0,5 | 1,75 | 40 | – | – |
| `9.1-leitungssysteme` | Führung | 2,75 | 1,5 | 4,25 | 90 | – | – |
| `9.1-fuehrungsstile` | Führung | 2 | 1 | 3 | 55 | – | – |
| `9.1-fuehrungstechniken` | Führung | 1 | 0,5 | 1,5 | 35 | – | `9.1-fuehrungsstile` |
| `9.1-unternehmerlohn` | Geld des Unternehmers | 2 | 1 | 3 | 60 | – | – |
| `9.1-privatkonto` | Geld des Unternehmers | 2,5 | 1,5 | 4 | 80 | – | `9.1-unternehmerlohn` |
| `9.1-privatabschluss` | Geld des Unternehmers | 3,5 | 2 | 5,5 | 110 | `9.1-privatkonto` | – |
| **LB 02** | | | | | | | |
| `9.2-investition` | Vor dem Kauf | 2 | 1 | 3 | 50 | – | – |
| `9.2-anschaffungskosten` | Vor dem Kauf | 1,5 | 1,5 | 3 | 60 | – | – |
| `9.2-abschreibung-linear` | Vor dem Kauf | 2 | 1 | 3 | 65 | – | `9.2-anschaffungskosten` |
| `9.2-investitionsrechnung` | Vor dem Kauf | 3 | 2 | 5 | 115 | `9.2-abschreibung-linear` | `9.2-investition` |
| `9.2-kauf-buchen` | Kauf und Jahresende | 1,5 | 1,5 | 3 | 60 | `9.2-anschaffungskosten` | – |
| `9.2-zeitanteilig` | Kauf und Jahresende | 1,5 | 1,5 | 3 | 65 | `9.2-abschreibung-linear` | – |
| `9.2-abschreibung-buchen` | Kauf und Jahresende | 2 | 1 | 3 | 65 | `9.2-kauf-buchen`, `9.2-zeitanteilig` | – |
| `9.2-gwg` | Kauf und Jahresende | 1,5 | 1,5 | 3 | 65 | `9.2-kauf-buchen`, `9.2-abschreibung-buchen` | – |
| `9.2-immobilie` | Rund um die Anlagen | 2,5 | 1,5 | 4 | 85 | `9.2-anschaffungskosten`, `9.2-kauf-buchen`, `9.2-zeitanteilig`, `9.2-abschreibung-buchen` | – |
| `9.2-kreislauf` | Rund um die Anlagen | 1,5 | 0,5 | 2 | 45 | `9.2-abschreibung-linear` | – |
| `9.2-laufende-kosten` | Rund um die Anlagen | 1 | 1 | 2 | 40 | `9.2-kauf-buchen` | – |
| `9.2-gemischt` | (Abschluss, ohne Bereich) | 0 | 2 | 2 | 60 | `9.2-investition`, `9.2-anschaffungskosten`, `9.2-investitionsrechnung`, `9.2-kauf-buchen`, `9.2-zeitanteilig`, `9.2-abschreibung-buchen` | – |
| **LB 03** | | | | | | | |
| `9.3-finanzierungsregel` | A Kapital und Eigenfinanzierung | 2,5 | 0,5 | 3 | 70 | – | `9.2-anschaffungskosten` |
| `9.3-eigenkapitalquote` | A Kapital und Eigenfinanzierung | 1,5 | 0,5 | 2 | 40 | – | `9.3-finanzierungsregel` |
| `9.3-eigenfinanzierung` | A Kapital und Eigenfinanzierung | 2 | 1 | 3 | 60 | – | `9.3-eigenkapitalquote`, `9.1-privatkonto` |
| `9.3-zinsrechnung` | B Bankkredit | 2 | 1,5 | 3,5 | 90 | – | – |
| `9.3-darlehensarten` | B Bankkredit | 2,5 | 1 | 3,5 | 75 | – | `9.3-zinsrechnung` |
| `9.3-effektivzins` | B Bankkredit | 3 | 2 | 5 | 110 | `9.3-zinsrechnung` | `9.3-darlehensarten` |
| `9.3-kredite-buchen` | B Bankkredit | 1,5 | 1,5 | 3 | 70 | `9.3-darlehensarten` | `9.3-effektivzins` |
| `9.3-kontokorrent` | C Kurzfristige Kredite | 2 | 1 | 3 | 65 | – | `9.3-zinsrechnung`, `9.3-kredite-buchen` |
| `9.3-lieferantenkredit` | C Kurzfristige Kredite | 2 | 2 | 4 | 80 | `9.3-zinsrechnung`, `9.3-kontokorrent` | – |
| `9.3-alternativen` | D Alternativen und Entscheidung | 2 | 1 | 3 | 55 | – | `9.3-darlehensarten`, `9.3-kontokorrent` |
| `9.3-entscheidung` | D Alternativen und Entscheidung | 2 | 2 | 4 | 80 | `9.3-finanzierungsregel`, `9.3-eigenfinanzierung`, `9.3-darlehensarten`, `9.3-alternativen` | `9.3-eigenkapitalquote`, `9.3-kontokorrent`, `9.3-effektivzins`, `9.3-kredite-buchen`, `9.3-lieferantenkredit` |
| **LB 04** | | | | | | | |
| `9.4-magisches-dreieck` | A Geld anlegen | 4 | 1,5 | 5,5 | 100 | – | – |
| `9.4-zinsertraege` | A Geld anlegen | 2 | 1,5 | 3,5 | 75 | – | `9.3-zinsrechnung`, `9.4-magisches-dreieck` |
| `9.4-sachwerte` | A Geld anlegen | 2 | 1 | 3 | 50 | – | `9.4-magisches-dreieck`, `9.2-immobilie` |
| `9.4-boerse` | B Börse und Streuung | 4 | 2 | 6 | 105 | – | `9.4-magisches-dreieck`, `9.3-eigenfinanzierung` |
| `9.4-aktienkauf` | C Aktien rechnen und buchen | 4,5 | 2 | 6,5 | 115 | – | `9.4-boerse`, `9.2-kauf-buchen` |
| `9.4-aktienverkauf` | C Aktien rechnen und buchen | 4,5 | 2 | 6,5 | 125 | `9.4-aktienkauf` | – |
| `9.4-entscheidung` | C Aktien rechnen und buchen | 1,5 | 1,5 | 3 | 90 | `9.4-magisches-dreieck`, `9.4-zinsertraege`, `9.4-sachwerte`, `9.4-boerse`, `9.4-aktienkauf`, `9.4-aktienverkauf` | – |
| **LB 05** | | | | | | | |
| `9.5-zahlungsverzug` | A Vom Verzug zum Ausfall | 2,5 | 1 | 3,5 | 80 | `9.3-zinsrechnung` | – |
| `9.5-zweifelhaft` | A Vom Verzug zum Ausfall | 4,5 | 1,5 | 6 | 115 | – | `9.5-zahlungsverzug` |
| `9.5-ausfall` | A Vom Verzug zum Ausfall | 4,5 | 2 | 6,5 | 135 | `9.5-zweifelhaft` | – |
| `9.5-wertberichtigung` | B Jahresende und Vorsorge | 3,5 | 2 | 5,5 | 105 | `9.5-zweifelhaft`, `9.5-ausfall` | – |
| `9.5-factoring` | B Jahresende und Vorsorge | 1 | 0,5 | 1,5 | 35 | – | `9.5-ausfall`, `9.3-alternativen` |
| `9.5-kompass` | B Jahresende und Vorsorge | 1,5 | 1,5 | 3 | 60 | `9.5-zahlungsverzug`, `9.5-zweifelhaft`, `9.5-ausfall`, `9.5-wertberichtigung` | `9.5-factoring` |

**Summen**

| LB | E | Ü | Z | gedruckt | Obergrenze | Min. Abschnitte | Min. Zusammenfassungen | gesamt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 | 15 | 8 | 2 | 25 | 25 | 470 | 20 | 490 |
| 02 | 20 | 16 | 3 | 39 | 39 | 775 | 45 | 820 |
| 03 | 23 | 14 | 4 | 41 | 41 | 795 | 40 | 835 |
| 04 | 22,5 | 11,5 | 3 | 37 | 39 | 660 | nicht ausgewiesen | 660 |
| 05 | 17,5 | 8,5 | 2 | 28 | 28 | 530 | nicht ausgewiesen | 530 |
| **Summe** | **98** | **58** | **14** | **170** | **172** | **3.230** | **105** | **3.335** |

**Reihenfolgen, per Skript geprüft (beide ohne Warnung)**
- Empfohlen: LB 01 bis 05, in jedem LB wie in der Tabelle.
- Lehrplan: LB 01 wie empfohlen · LB 02 abschreibung-linear, kreislauf, investition, investitionsrechnung, anschaffungskosten, kauf-buchen, zeitanteilig, abschreibung-buchen, immobilie, gwg, laufende-kosten, gemischt · LB 03 Nr. 2, 1, 3, 5, 4, 10, 6, 7, 8, 9, 11 · LB 04 Nr. 1, 3, 2, 4, 5, 6, 7 · LB 05 Nr. 2, 1, 3, 4, 5, 6.
- Einzige Pflicht über LB-Grenzen: `9.3-zinsrechnung` für `9.5-zahlungsverzug`.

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
- **K1 Lernzeit (Clara, Anton):** LB 04 und LB 05 weisen keine Zeit für die Zusammenfassungen aus. LB 01 und LB 03 rechnen je 10 Minuten, LB 02 je 15. Vorschlag: überall 10, dann werden es 3.370 Minuten.
- **K4 Bandsäge (Greta):** AK 9.800,00 € in 7.2, aber 36.000,00 € in 7.4. Vorschlag: in 7.2 „Schleifmaschine“.
- **K5 Bezeichnung (Felix):** Nach der ersten Nennung sagt LB 02 „CNC-Fräse“, LB 03 „Fräse“. Vorschlag: überall „CNC-Fräse“, außer in Überschriften.
- **K6 Wörter und Aufbau (Organisation):** „empfohlen“ (LB 01, 02) gegen „hilfreich“; „Erzwungener Platz“ gegen „Schreibplatz“; „Aufgaben“ (LB 04) gegen „Übungen“. Der Kasten „Das ist der Fall“ steht nur in LB 03 bis 05. Vorschlag: im Heft einheitlich „hilfreich“, „Übungen“ und den Fallkasten verwenden, auch in LB 01 und 02.
- **K7 Nummern (Organisation):** „Lösung 3.2“ ist mehrdeutig, sobald mehrere LB in einem Heft stehen. Auch „Abschnitte 1 bis 5“ (LB 05, 7.6) hängt an der Reihenfolge. Vorschlag: in den Quellen ID plus Aufgabe schreiben, die Nummer vergibt der Browser.
- **K8 `9.2-gemischt` gehört zu keinem Bereich (Organisation).** Vorschlag: in der HTML-Auswahl als eigener Bereich „Abschluss“ ohne Zusammenfassung.
- **K9 Einstieg (alle):** In 18 von 43 Abschnitten behauptet jemand etwas Falsches oder zweifelt: LB 01 3, LB 02 5, LB 03 4, LB 04 5, LB 05 1. „Hat sich … verrechnet/vertan?“ steht dreimal (LB 01 6.7, LB 03 7.7, LB 04 6.5). Vorschlag: beim Bau von LB 03 und LB 04 je einen der Einstiege anders fassen, LB 01 bleibt.
- **K10 Ben (alle):** Er irrt neunmal (LB 01 2, LB 02 3, LB 03 1, LB 04 1, LB 05 2). Nur LB 02 und LB 04 begrenzen das. Vorschlag: in LB 05 einen Irrtum an Emil oder Jakob geben.
- **K11 `9.4-entscheidung` verlangt alle sechs Abschnitte (Clara).** Die Generalprobe 2025 HT 2 braucht `9.4-sachwerte` nicht. Vorschlag: nur hilfreich, Aufgaben mit Miete oder Gold dann ausblenden.

## 5. Geprüft, stimmt überein

- **Fakten:** CNC-Fräse 80.000,00 €, 5 Jahre · Kreditlinie 70.000,00 € · Kontokorrentzins 9 % · Isarwerk: junge Aktien 24,00 € (LB 03), Kurs 25,00 € (LB 04) · Zupfinger 47.600,00 €, 90 Tage, 3 %, 1.428,00 €, 46.172,00 € (LB 03, LB 05).
- **Doppelungen:** Die Zinsrechnung wird nur in LB 03 entwickelt, LB 04 hat eine Werkzeugkarte, LB 05 einen Erinnerungskasten. Factoring ist wie entschieden geteilt. Zinstage überall 30/360, Starttag zählt nicht.
- **Konten:** Alle Nummern und Kürzel stehen so in `kontenplan.md`.
- **Lehrplan:** Zwischen den LB fällt nichts durch. Die praxisorientierte Maßnahme kommt auf Entscheidung der Lehrkraft nicht ins Heft (S7 geschlossen).
- **AP doppelt:** Jede Teilaufgabe steht in genau einem Abschnitt. Gewollt doppelt sind nur ganze Aufgaben zum Training: 2023 NT 3, 2024 HT 4, 2025 NT 4 in `9.3-entscheidung` und 2023 HT 7, 2025 HT 6 in `9.5-kompass`. 2025 HT 2 steht ganz in `9.4-entscheidung`, davor nur 2.4 in `9.4-zinsertraege`.
- **AP-Zahl in LB 02** (früher K10): 2023 HT 6.4 zählt im Skill zu einem anderen LB, 2023 NT 3.2.5 steht mit Absicht in LB 03. Kein Fehler.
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

## 7. Fragen an die Lehrkraft

Keine.
