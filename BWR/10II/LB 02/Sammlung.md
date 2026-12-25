# LB 02: Unternehmensabschluss und Auswertung

Ca. 17 Stunden. In jeder AP 2023 bis 2025, zusammen 45 Punkte (davon 7 für die Eigenkapitalquote aus 9.3).

## Das Wichtigste in fünf Sätzen

1. Bilanz und GUV-Rechnung bilden zusammen den Jahresabschluss (§ 242 HGB).
2. Für die Auswertung wird die Bilanz auf **sieben Posten** zusammengefasst.
3. Aus diesen Posten entstehen Kennzahlen zu Zahlungsfähigkeit, Finanzierung und Rentabilität.
4. Eine Kennzahl sagt erst etwas im **Vergleich**: mit dem Zielwert, dem Vorjahr (intern) oder der Branche (extern).
5. „Beurteilen“ heißt: Urteil **und** Begründung mit dem Vergleichswert.

## Kernstoff

**Aufbereitete Bilanz** (Zuordnung nach AK10 2.3.1, JoJo und WiKo stimmen überein)

| Posten | Konten |
|---|---|
| Anlagevermögen | alle Sachanlagen + `1500 WP` |
| Vorräte | Werkstoffe (bei Saitgig auch Fertigerzeugnisse) |
| Forderungen | `2400 FO` + `2470 ZWFO` + `2600 VORST` + `2900 ARA` **– `3670 EWB` – `3680 PWB`** |
| Flüssige Mittel | `2800 BK` + `2880 KA` |
| Eigenkapital | `3000 EK` |
| Langfristiges Fremdkapital | `4250 LBKV` |
| Kurzfristiges Fremdkapital | `3900 RST` + `4200 KBKV` + `4400 VE` + `4800 UST` + `4830 VFA` + `4840 VSV` + `4900 PRA` |

EWB und PWB stehen in der ausführlichen Bilanz auf der Passivseite. Beim Aufbereiten werden sie links abgezogen. Deshalb ist die **Bilanzsumme danach kleiner**, genau um EWB + PWB. Das ist kein Fehler, sondern eine beliebte Frage (ISB-Handreichung S. 115, JoJo S. 27).

**Aufbereitete GUV-Rechnung** (AK10 2.3.2)

| Aufwendungen | Erträge |
|---|---|
| Materialaufwand (`6000` bis `6040`, `6140 AFR`, `6160 FRI`) | Umsatzerlöse (`5000`) |
| Personalaufwand (`6200`, `6400`) | Sonstige betriebliche Erträge (`5400`, `5430`, `5490`, `5495`) |
| Abschreibungen auf Anlagevermögen (`6520`, `6540`) | Erträge aus anderen Wertpapieren (`5650`) |
| Sonstige betriebliche Aufwendungen (`6700` bis `6990`, auch `6950 ABFO`) | Zinsen und ähnliche Erträge (`5710`, `5780`) |
| Betriebliche Steuern (`7000`, `7020`, `7030`) | |
| Verluste aus Finanzanlagen (`7460`) | |
| Zinsen (`7510`) | |
| **Jahresüberschuss (Gewinn)** | |

Gebraucht wird daraus nur der Jahresüberschuss. Die Bilanz gilt für einen Zeitpunkt, die GUV-Rechnung für einen Zeitraum.

**Kennzahlen** (Formeln jeweils · 100)

| Kennzahl | Formel | Zielwert | Frage dahinter |
|---|---|---|---|
| Barliquidität | flüssige Mittel : kurzfristiges FK | 10 bis 30 % | Kann Saitgig sofort zahlen? |
| Einzugsliquidität | (flüssige Mittel + Forderungen) : kurzfristiges FK | 100 % | Reicht es, wenn die Kunden gezahlt haben? |
| Anlagendeckung I | EK : Anlagevermögen | 70 bis 100 % | Wie viel vom Anlagevermögen trägt das eigene Geld? |
| Anlagendeckung II | (EK + langfristiges FK) : Anlagevermögen | über 100 % | Ist langfristig finanziert, was lange bleibt? |
| Eigenkapitalrentabilität | Gewinn : EK **am Jahresanfang** | deutlich über Kapitalmarktzins | Lohnt es sich, das Geld im Betrieb zu lassen? |
| Eigenkapitalquote (aus 9.3) | EK : Gesamtkapital | Branche | Wie unabhängig ist Saitgig? |

**Warum „deutlich über“?** Der Gewinn muss das Eigenkapital verzinsen, den Unternehmerlohn decken und das Risiko bezahlen (AP 2024 NT 7.2.3, bekannt aus 9.1).

**Eigenkapital am Jahresanfang:** ein Schema, von unten nach oben gerechnet (so auch AP und ISB)

```
  Eigenkapital am 01.01.    312.000,00 €   ← gesucht
+ Gewinn                    100.000,00 €
+ Privateinlagen             24.500,00 €
– Privatentnahmen            59.500,00 €
= Eigenkapital am 31.12.    377.000,00 €
```

**Kennzahlen verbessern**

| Maßnahme | verbessert |
|---|---|
| kurzfristige Kredite in langfristige umschulden | Bar- und Einzugsliquidität, Anlagendeckung II |
| nicht benötigte Anlagen verkaufen | Liquidität, Anlagendeckung I und II |
| Privateinlage auf das Bankkonto | alle außer der Rentabilität |
| Kunden kürzeres Ziel oder mehr Skonto geben | Barliquidität |

**Interner Vergleich** = Zeitvergleich im eigenen Betrieb. **Externer Vergleich** = andere Betriebe derselben Branche. Grenzen des externen: andere Betriebsgröße, keine einheitlichen Formeln, Einzelunternehmen müssen nichts veröffentlichen.

**Durchgerechnet mit Saitgig** (in €). Das Vorjahr ist die Bilanz aus `Saitgig.md`. Das laufende Jahr ist ein Vorschlag, Eigenkapital und Privatkonto passen zu 9.1.

| | 31.12.{{GJ-1}} | 31.12.{{GJ}} |
|---|---:|---:|
| Anlagevermögen | 780.000 | 770.000 |
| Vorräte | 95.000 | 98.500 |
| Forderungen | 119.000 | 120.100 |
| Flüssige Mittel | 46.000 | 41.000 |
| Eigenkapital | 312.000 | 377.000 |
| Langfristiges FK | 520.000 | 460.000 |
| Kurzfristiges FK | 208.000 | 192.600 |
| **Bilanzsumme** | **1.040.000** | **1.029.600** |
| Barliquidität | 22,12 % | 21,29 % |
| Einzugsliquidität | 79,33 % | 83,64 % |
| Anlagendeckung I | 40,00 % | 48,96 % |
| Anlagendeckung II | 106,67 % | 108,70 % |
| Eigenkapitalrentabilität | – | 32,05 % |

- Forderungen: FO 107.100 + ZWFO 11.900 + VORST 6.000 + ARA 1.000 – EWB 5.000 – PWB 900.
- Kurzfristiges FK: RST 4.000 + KBKV 70.000 + VE 95.000 + UST 14.000 + VFA 5.000 + VSV 4.000 + PRA 600.
- Ausführliche Bilanzsumme: 1.035.500.

Drei Werte sind gut, Einzugsliquidität und Anlagendeckung I liegen unter dem Ziel, werden aber besser. Mit dem falschen Eigenkapital (31.12.) kämen 26,53 % Rentabilität heraus.

## Der Geschäftsgang

- Der **Lehrplan** verlangt ihn als Weg zur Bilanz. In der **AP** kam nie ein ganzer vor, nur einzelne Abschlussbuchungen: `3000 EK` an `8010 SBK` (2023 HT 5.2.1, 2 P), Privatkonto (2025 HT 5.2.1, 3 P).
- AK10 2.2 und WiKo 2.2 zeigen nur den Ablauf. JoJo macht daraus eine große Wiederholung aus 7 bis 10.
- **Vorschlag fürs Heft:** ein einziger, kurzer, geführter Geschäftsgang mit etwa zehn Konten, vier laufenden Buchungen und fünf Abschlussbuchungen (Abschreibung, PWB, ARA, Rückstellung, Privatkonto). Er endet in der aufbereiteten Bilanz. Etwa 3 bis 4 Stunden. Mehr nur als freiwilliges Training.
- **Reihenfolge:** 1. vorbereitende Abschlussbuchungen, 2. Erfolgskonten → `8020 GUV`, 3. `8020 GUV` → `3000 EK`, 4. Bestandskonten → `8010 SBK`.

## So fragt die AP

| Kennzahl | Aufgaben (Punkte) |
|---|---|
| Anlagendeckung II | 2023 HT 5.3.1 (4), 2024 HT 5.3.1 (4), 2025 HT 5.2.2 (4), 2025 NT 7.3.2 (2) |
| Barliquidität | 2023 HT 5.3.2 (1), 2023 NT 7.2.1 (3), 2024 NT 7.2.2 (3), 2025 NT 7.3.1 (3) |
| Eigenkapitalrentabilität | 2023 HT 5.2.2 (3), 2024 NT 7.2.3 (2, zwei Gründe nennen), 2025 HT 5.2.3 (3, EK zurückrechnen) |
| Einzugsliquidität | 2024 HT 5.3.2 (4), 2025 HT 5.3.2 (1, interner Vergleich) |
| Eigenkapitalquote | 2023 NT 7.2.2 (2), 7.2.3 (1), 2025 HT 5.3.1 (1), 2025 NT 7.3.3 bis 7.3.5 (je 1) |

- **Meist „berechnen und beurteilen“**, also leicht zu trainieren.
- **Punkte (ISB):** Rechnung 1, Summe im Zähler +1, Eigenkapital zurückrechnen +2, Beurteilen 2 (Urteil und Vergleichswert).
- Anlagendeckung I wurde nie berechnet, sie stand nur einmal in einer Tabelle (2024 NT 7.2).
- Selbst aufbereiten musste man die Bilanz nie. Die sieben Posten stehen als Bilanz oder Tabellenblatt da, das Eigenkapital auch als Konto.
- Textfragen: Vorteil einer hohen oder Nachteil einer gesunkenen Eigenkapitalquote, Ursache für mehr langfristiges Fremdkapital (2024 NT 7.2.1, 1 P).
- 2025 HT 5.1 (2 P, § 242 HGB) ist Stoff der 7. Klasse und nicht mitgezählt, ebenso die Abschlussbuchungen.

## Hier hakt es

- **Falsches Eigenkapital:** Bei der Rentabilität zählt der Anfangsbestand. In der Bilanz zum 31.12. steht der Schlussbestand.
- **Vorzeichen beim Zurückrechnen:** Von unten nach oben dreht sich jedes Zeichen um.
- **EWB und PWB** zum Fremdkapital gezählt statt von den Forderungen abgezogen.
- **Beurteilung ohne Vergleichswert:** „Das ist gut“ allein bringt nur einen Teil der Punkte.
- **Bar- und Einzugsliquidität** verwechselt, Vorräte mitgezählt.
- **Langfristiges Fremdkapital vergessen** bei der Anlagendeckung II.
- **Mehr ist nicht immer besser:** Sehr viel Liquidität heißt auch, dass Geld ungenutzt herumliegt („totes Kapital“).

## Nötiges Vorwissen

Bilanz und GUV, Abschlussbuchungen, Prozentsatz berechnen, Privatkonto und Unternehmerlohn (9.1), kurz- und langfristiges Kapital (9.3), EWB und PWB (9.5), ARA, PRA und Rückstellungen (LB 01). Die Anlagendeckung II ist die Goldene Finanzierungsregel als Prozentzahl.

## Ideen für das Heft

- **Einstieg:** Die Donau-Kreditbank AG will vor dem nächsten Darlehen wissen, wie es Saitgig geht. 100.000,00 € Gewinn allein reichen ihr als Antwort nicht.
- **Eine Bilanz, alle Kennzahlen:** Die Tabelle oben reicht für Erarbeitung und internen Vergleich. Extern: erfundene Branche.
- **Selbst erschließen:** Einzugsliquidität aus der Barliquidität, Anlagendeckung II aus der Finanzierungsregel, die kleinere Bilanzsumme aus dem Vergleich beider Bilanzen.
- **Aufgabentypen:** Fehler in einer aufbereiteten Bilanz finden, Kennzahl an der Beurteilung erkennen, Wirkung eines Geschäftsfalls auf eine Kennzahl (auch ISB S. 118), Kreditentscheidung der Bank.
- **Training:** Karten mit fertigen Kennzahlen, nur beurteilen.

## Weglassen oder kurz halten

- Umsatzrentabilität, Gesamtkapitalrentabilität, Verschuldungsgrad, Anlagenintensität: stehen im Vokabelheft, aber weder im Lehrplan noch in der AP.
- Aufbereitete GUV-Rechnung: im Lehrplan, in der AP nie gefragt. Einmal ausfüllen reicht.
- Funktionen des Jahresabschlusses, Pflichten nach Rechtsform, Aufbewahrung (zehn Jahre): höchstens ein kleiner Kasten.

## Material dazu

| Thema | AK10 | JoJo (Seite) | WiKo |
|---|---|---|---|
| Pflicht, Funktionen | 2.1.1, 2.1.2 | – | 2.1 |
| Geschäftsgang, Abschluss | 2.2 (nur Übersicht) | 15 bis 25, 33 bis 37, 159 bis 162 | 2.2 (Reihenfolge) |
| Aufbereitete Bilanz | 2.3.1, **beste Quelle** | 27, 37, 163, 164, 167 (Fehlersuche) | 2.3, fehlerhaft |
| Aufbereitete GUV-Rechnung | 2.3.2 | 26 | 2.4, fehlerhaft |
| Liquidität | 2.4.1, 2.4.2 | 28, 29 | 2.5.1, 2.5.2 (Ursachen, Maßnahmen) |
| Anlagendeckung | 2.4.3 | 30 | 2.5.3 |
| Eigenkapitalrentabilität | 2.4.4 | 31, 32, 41 | 2.5.4, fehlerhaft |
| Vergleich, gemischt | 2.5 | 33, 38 bis 43, 164 bis 167 | 2.6 |

**Reihenfolge von AK10:** taugt mit einer Änderung. Der Vergleich (2.5) gehört vor die erste Beurteilung, nicht ans Ende. AK10 rechnet jede Kennzahl nur einmal, Übungen fehlen. Dafür ist JoJo das Vorbild.

## Achtung: Widersprüche und Fehler im Material

**Rechenfehler (nachgerechnet)**

| Fundstelle | Fehler | Richtig |
|---|---|---|
| WiKo 2.3 | kurzfristiges FK 449.000, Rückstellungen vergessen. Die Passivseite ergibt 3.359.000 statt 3.365.000 | 455.000 |
| WiKo 2.3 | im farbig markierten SBK fehlen `2000 R` und `4800 UST` | Zeilen ergänzen |
| WiKo 2.5.1 | Barliquidität 42,98 % (Folgefehler) | 42,42 % |
| WiKo 2.5.2 | Einzugsliquidität 124,72 % (Folgefehler) | 123,08 % |
| WiKo 2.5.3 | Anlagendeckung I 97,07 % | 97,70 % |
| WiKo 2.5.4 | EK am Jahresanfang 2.080.000, Rentabilität 8,65 % | 2.006.000 und 8,97 % |
| WiKo 2.4, GUV-Rechnung | Aufwandsseite ergibt 1.178.000 statt 1.180.000 | 2.000 fehlen |
| WiKo 2.4, Konto GUV | Verpackungsmaterial fehlt, Gewerbesteuer 6.230 statt 8.000, PFAW mit Nummer 6900 | `6990 PFAW` |
| JoJo S. 165, 14.6 | GUV-Seiten ungleich: 1.168.000 und 1.318.000 | Angabe nicht verwenden |
| JoJo-Lösung zu 71.3 | Gebäudeversicherung auf `6700 AWMP` | `6900 VBEI` |
| JoJo-Lösung zu 58 und 85.5 | Name der Kennzahl vertauscht | Anlagendeckung II, Barliquidität |
| JoJo-Lösung zu 14.8 | Barliquidität 27,97 % gilt als schlecht | im Zielbereich |

Die Rechnungen in AK10 stimmen.

**Unterschiedliche Regeln**

| Thema | Quellen | Vorschlag fürs Heft |
|---|---|---|
| Barliquidität | AK10, WiKo, AP 2023 NT: 20 %. JoJo-Lösungen: meist 20 bis 30 %. ISB, AP 2024 NT und 2025 NT: 10 bis 30 % | **10 bis 30 %** |
| Eigenkapitalrentabilität | AK10, WiKo, JoJo: 10 bis 20 %. ISB, AP 2023 HT: über Kapitalmarktzins | **deutlich über Kapitalmarktzins**, Zins in der Aufgabe angeben. 10 bis 20 % nur als Orientierung |
| Eigenkapitalquote | JoJo: 30 %. ISB: Branchenvergleich | **Branche**, Wert angeben |
| Werte über dem Ziel | AK10 lobt 44 % Barliquidität und tadelt 126 % Einzugsliquidität. ISB und AP: „gut“ oder „sehr gut“ | „gut, aber Geld liegt ungenutzt“, beides gelten lassen |
| GUV-Schema | JoJo hat zusätzlich „Aufwendungen für bezogene Leistungen“, aber keine Posten für Wertpapiere | **AK10** |
| Pflicht zum Abschluss | AK10, WiKo: jedes Unternehmen | Kleine Einzelkaufleute sind befreit (§§ 241a, 242 Abs. 4 HGB: bis 800.000 € Umsatz und 80.000 € Jahresüberschuss, Stand 12/2026). Saitgig liegt darüber |
