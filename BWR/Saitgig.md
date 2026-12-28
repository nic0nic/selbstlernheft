# Saitgig: Stammdaten für BwR

Unternehmen, Personen, Produkte, Geschäftspartner und Regeln gelten für alle Jahrgangsstufen. „Ausgangslage“ und „Gemeinsame Vorhaben“ sind die Zahlen und Fälle der 9. Klasse, die der 10. Klasse stehen im letzten Abschnitt. Was fehlt oder abweichen soll, steht begründet im `Konzept.md` des Lernbereichs und im Bericht. Diese Datei ändert nur die Organisation.

Grundlage ist `assets/unternehmen.json` im Skill `bwr-ressourcen` (Adressen, IBAN, Logos). Alle Namen sind erfunden.

## Unternehmen

| | |
|---|---|
| Firma | Jakob Seite Saitgig e. K., kurz „Saitgig“ (Kürzel `saitgig`) |
| Inhaber | Jakob Seite, 43 Jahre, leitet das Unternehmen selbst und haftet mit seinem Privatvermögen |
| Rechtsform | Einzelunternehmen |
| Sitz | Kupfergasse 9, 93047 Regensburg, eigenes Gebäude auf eigenem Grundstück (**keine Miete**) |
| Zweck | Herstellung von E-Gitarren, Akustikgitarren und E-Bässen |
| Beschäftigte | 12, darunter 2 in Teilzeit und 1 Auszubildender |
| Geschäftsjahr | 1. Januar bis 31. Dezember |
| Laufendes Geschäftsjahr | `{{GJ}}`, Abschlussarbeiten zum 31.12.{{GJ}}. Nie eine feste Jahreszahl schreiben (Regel in `CLAUDE.md`) |
| Hausbank | Donau-Kreditbank AG (`donaubank`), Kreditlinie auf dem Geschäftskonto 70.000,00 € |

**Rolle der Schüler:** Sie arbeiten als Mitarbeiterin oder Mitarbeiter bei Saitgig und bearbeiten Aufgaben für Jakob, wie in der AP. In der Zahl der Beschäftigten und im Organigramm sind sie nicht mitgezählt. Anrede ist immer „du“.

## Personen

| Name | Aufgabe |
|---|---|
| Jakob Seite | Inhaber und Unternehmensleitung |
| Miriam Furt | Leitung Verwaltung (Buchhaltung, Personal) |
| Goran Moor | Leitung Fertigung |
| Theresa Weimut | Leitung Einkauf und Lager |
| Emil Klapp | Leitung Verkauf und Marketing |
| Aylin Kurt | Buchhaltung |
| Ben Hierl | Auszubildender |

Namen von Führungskräften spielen auf Musikerinnen und Musiker an Gitarre oder Bass an: Jakob Seite (Jimmy Page), Miriam Furt (Mary Ford), Goran Moor (Gary Moore), Theresa Weimut (Tina Weymouth), Emil Klapp (Eric Clapton), Carola Kain (Carol Kaye, Leiterin eines Musikladens in LB 01), dazu Paul Kartner (Paul McCartney), Susi Vierer (Suzi Quatro) Abteilungsleiter Hendrich (Jimi Hendrix) der Gründer Markus Knopf (Mark Knopfler) in Übungen und Talia Wilkens (Tal Wilkenfeld, stellvertretende Leitung Fertigung) in der Prüfung von LB 01.

Die übrigen sechs arbeiten in der Fertigung und bleiben namenlos („eine Gitarrenbauerin“). Jakobs Familie: Ehefrau Nora, Tochter Lotte (14).

## Produkte

| Produkt | Nettopreis je Stück | Absatz im Jahr | Umsatz |
|---|---:|---:|---:|
| E-Gitarre „Riff One“ | 640,00 € | 1.100 | 704.000,00 € |
| Akustikgitarre „Lagerfeuer“ | 380,00 € | 900 | 342.000,00 € |
| E-Bass „Tiefgang“ | 720,00 € | 400 | 288.000,00 € |
| **Summe** | | **2.400** | **1.334.000,00 €** |

## Ausgangslage (Jahrgangsstufe 9)

**Bilanz zum 01.01.{{GJ}} (in €)**

| Aktiva | | Passiva | |
|---|---:|---|---:|
| 0500 GR | 80.000,00 | 3000 EK | 312.000,00 |
| 0530 BVG | 340.000,00 | 4250 LBKV | 520.000,00 |
| 0700 MA | 260.000,00 | 4200 KBKV | 89.000,00 |
| 0840 FP | 60.000,00 | 4400 VE | 119.000,00 |
| 0860 BM | 12.000,00 | | |
| 0870 BGA | 28.000,00 | | |
| 2000 R | 60.000,00 | | |
| 2010 F | 20.000,00 | | |
| 2020 H | 5.000,00 | | |
| Fertigerzeugnisse | 10.000,00 | | |
| 2400 FO | 119.000,00 | | |
| 2800 BK | 39.000,00 | | |
| 2880 KA | 7.000,00 | | |
| **Summe** | **1.040.000,00** | **Summe** | **1.040.000,00** |

Daraus folgt: Anlagevermögen 780.000,00 €, Umlaufvermögen 260.000,00 €, Eigenkapitalquote 30 %, Goldene Finanzierungsregel eingehalten (780.000,00 ≤ 832.000,00). Durchschnitt der Branche für die Eigenkapitalquote: 38 % (erfunden). Wertpapiere besitzt Saitgig am Anfang nicht.

**Erfolg eines normalen Jahres (gerundet, in €)**

| Aufwendungen | | Erträge | |
|---|---:|---|---:|
| Werkstoffe | 470.000,00 | Umsatzerlöse | 1.334.000,00 |
| Personal | 480.000,00 | | |
| Abschreibungen | 90.000,00 | | |
| Zinsen | 28.000,00 | | |
| Übrige | 166.000,00 | | |
| **Gewinn** | **100.000,00** | | |

## Geschäftspartner

Aus dem Skill (Kürzel verwenden):

- Rohstoffe: `tonholz` (Ahorn, Fichte, Mahagoni)
- Fremdbauteile: `klangdraht` (Saiten, Mechaniken), `pickup-pegel` (Tonabnehmer, Elektronik)
- Hilfsstoffe: `farbquell`, `schraubfix`
- Verpackung: `kartonia`
- Maschinen und Reparaturen: `kolbinger`
- Büro: `klecks-klammer`
- Speditionen: `fernweg`, `sausewind`, `bergauf`
- Gemeinde: `musterau` (nur für Bescheide, bei denen der Sitz Regensburg nicht stört)

Neu für dieses Heft (nicht im Skill, im Beleg als freier Name angeben):

| Name | Anschrift | Rolle |
|---|---|---|
| Musikhaus Notenschlüssel OHG (`notenschluessel`, im Skill vorhanden) | 97070 Würzburg | Stammkunde, zahlt pünktlich |
| Musikhaus Dreiklinger GmbH | Lindenplatz 5, 84028 Landshut | Kunde, zahlt oft zu spät (Zahlungsverzug) |
| Gitarrenstube Wiesgruber e. K. | Marktgasse 18, 94032 Passau | Kunde, wird zahlungsunfähig, Teil der Forderung geht ein |
| Bandwerk Ottenhofer KG | Industriestraße 40, 90441 Nürnberg | Kunde, Forderung fällt ganz aus, später überraschende Zahlung |
| Musikversand Zupfinger GmbH | Am Güterbahnhof 2, 86150 Augsburg | Großkunde mit langem Zahlungsziel (Factoring) |
| Eulenried Leasing GmbH | Eulenried 1, 85049 Ingolstadt | Leasinggesellschaft |
| Eulenried Factoring GmbH | Eulenried 1, 85049 Ingolstadt | Factor |
| Autohaus Reginger GmbH | Ringstraße 77, 93053 Regensburg | Fuhrpark |
| Isarschild Versicherung AG | Isarufer 12, 84034 Landshut | Versicherungen |
| Pressenbau Zwingenbichler GmbH | Schmiedgasse 21, 84453 Mühldorf | Lieferer der Leimpresse (nur Prüfung LB 02) |
| Plektrum Zwiesler GmbH | Kornweg 3, 94315 Straubing | Kunde, wird insolvent (nur Prüfung LB 05) |
| Holzhandel Ferchlinger GmbH | Sägmühlweg 14, 94234 Viechtach | Lieferer für Ahornholz (nur Prüfung LB 03) |
| Werbewerkstatt Loderhofer GmbH | Färbergasse 6, 93047 Regensburg | Werbeagentur (nur Prüfung LB 04) |
| Naabtal Solar AG | | Aktiengesellschaft, Aktien bei Saitgig (nur Prüfung LB 04) |
| Helga Brandner | | mögliche stille Gesellschafterin |

Aktiengesellschaften für die Kapitalanlage: Alpenquell Energie AG (Ökostrom), Isarwerk Automation AG (Maschinenbau), Donautal Medizintechnik AG. Kurse legt LB 04 fest.

## Gemeinsame Vorhaben (Jahrgangsstufe 9)

Diese Fälle ziehen sich durch mehrere Lernbereiche. Die Eckwerte sind fest.

**CNC-Fräse (LB 02 und LB 03), Lieferer `kolbinger`**

| | |
|---|---:|
| Listenpreis netto | 82.000,00 € |
| – 5 % Rabatt | 4.100,00 € |
| = Zieleinkaufspreis | 77.900,00 € |
| + Fracht netto | 800,00 € |
| + Montage netto | 1.300,00 € |
| **= Anschaffungskosten** | **80.000,00 €** |

LB 02 behandelt Kauf und Abschreibung, LB 03 die Frage, wie Jakob 80.000,00 € finanziert. Ohne Umsatzsteuer gerechnet, weil Saitgig die Vorsteuer zurückbekommt. Nutzungsdauer: **5 Jahre**, also 16.000,00 € Abschreibung im Jahr (vorläufig, Begründung in `LB 02/Notes/Recherche.md`).

**Freies Geld anlegen (LB 04):** Saitgig hat vorübergehend 30.000,00 € übrig. Jakob überlegt, wie er sie anlegt.

**Forderungen (LB 05):** Ausgangspunkt sind die vier Kunden oben. Beträge so wählen, dass der Nettobetrag glatt ist (z. B. 11.900,00 € brutto).

**Privates (LB 01):** Privatentnahmen und Unternehmerlohn legt LB 01 fest. Rahmen: Gewinn 100.000,00 € im Jahr.

## Regeln

- **Jeder Abschnitt steht für sich.** Abschnitte sind einzeln wählbar und die Reihenfolge ist änderbar. Deshalb nennt jeder Abschnitt alle Zahlen, die er braucht, und setzt keinen Kontostand aus einem anderen voraus.
- Die Ausgangsbilanz wird nicht fortgeschrieben. Übungen dürfen eigene, klar benannte Zahlen verwenden („Angenommen, …“), aber keine Stammdaten ändern.
- **Abweichen ist erlaubt**, wenn es der Erarbeitung hilft (z. B. andere Beträge, eine zusätzliche Person, ein anderer Kunde). Die Abweichung und ihr Grund stehen dann im `Konzept.md` des Lernbereichs.
- Umsatzsteuer 19 %. Andere gesetzliche Werte recherchieren und mit Stand notieren.
- Zahlen aus dem alten Beispielheft (Bilanz, Fräse) gelten nicht mehr, wo sie abweichen.

## Jahrgangsstufe 10 II

Hier steht nur, was für LB 01 bis 04 zusammenpassen muss. Klasse 10 spielt ein Schuljahr später, `{{GJ}}` ist dann ein anderes Jahr. Abweichungen sind erlaubt, wenn sie der Erarbeitung helfen, und werden im `Konzept.md` begründet.

### Abgrenzung und Rückstellung am 31.12.{{GJ}} (LB 01, Bestände in LB 02)

| Fall | Rechnung | Bestand |
|---|---|---:|
| Versicherung bei der Isarschild Versicherung AG, 1.200,00 € am 01.11. für 12 Monate | 10 Monate neues Jahr | ARA 1.000,00 € |
| Vermieteter Stellplatz, 1.071,00 € brutto am 01.11. für 6 Monate (900,00 € netto) | 4 Monate neues Jahr | PRA 600,00 € |
| CNC-Fräse defekt, Kostenvoranschlag `kolbinger` netto | | RST 1.800,00 € |
| Rechtsstreit: Anwältin 1.700,00 € netto, Gericht 500,00 € ohne Umsatzsteuer | | RST 2.200,00 € |

- **CNC-Fräse:** steht seit 20.12.{{GJ}}, Kostenvoranschlag vom 28.12., Reparatur am 10.02.{{GJ+1}}, Rechnung vom 24.02. über 1.650,00 € netto.
- **Rechtsstreit:** immer zwei Buchungen (1.700,00 und 500,00 €), weil zwei Rechnungen kommen. Rechnung der Anwältin im neuen Jahr 1.900,00 € netto, Gericht 500,00 €.

Weitere Fälle in LB 01 sind möglich, wenn sie als eigene Übung erkennbar sind („Angenommen, …“).

### Abschluss (LB 02, in €)

| | 31.12.{{GJ-1}} | 31.12.{{GJ}} |
|---|---:|---:|
| Anlagevermögen | 780.000 | 770.000 |
| Vorräte | 95.000 | 98.500 |
| Forderungen (nach Abzug von EWB und PWB) | 119.000 | 120.100 |
| Flüssige Mittel | 46.000 | 41.000 |
| Eigenkapital | 312.000 | 377.000 |
| Langfristiges Fremdkapital | 520.000 | 460.000 |
| Kurzfristiges Fremdkapital | 208.000 | 192.600 |
| **Summe** | **1.040.000** | **1.029.600** |

- Forderungen: FO 107.100, ZWFO 11.900, VORST 6.000, ARA 1.000, EWB 5.000, PWB 900.
- Kurzfristiges Fremdkapital: RST 4.000, KBKV 70.000, VE 95.000, UST 14.000, VFA 5.000, VSV 4.000, PRA 600.
- Eigenkapital: 312.000 + Gewinn 100.000 + Einlagen 24.500 – Entnahmen 59.500 = 377.000 (wie 9.1).
- **Erfolg im Jahr:** Umsatzerlöse 1.334.000 und Mieterträge `5400 EMP` 300 (Stellplatz, November und Dezember). Aufwendungen 1.234.300: Werkstoffe 470.000, Personal 480.000, Abschreibungen 90.000, Zinsen 28.000, übrige 166.300. Gewinn 100.000.
- **Aufteilung nach Konten (LB 02 und BAB in LB 03):** Werkstoffe: AWR 230.000, AWF 190.000, AWH 28.000, AWB 22.000 (Strom 12.000, Heizung 10.000). Übrige: AFR 40.000, FRI 14.000, RBK 17.000 (davon 8.000 Lizenz „Tiefgang“), BMK 34.400, WER 20.000, VBEI 14.000, ABFO 5.900, GWST 13.000, GRST 8.000.
- **Vergleichswerte:** Kapitalmarktzins 4 % (wie 9.1), Eigenkapitalquote der Branche 38 % (wie 9.3).
- **Für die KLR (LB 03):** Neutral sind 300 Mietertrag und 5.900 Abschreibungen auf Forderungen (`6950 ABFO`, EWB 5.000 + PWB 900, in den übrigen Aufwendungen enthalten). Neutrales Ergebnis – 5.600. Die kalkulatorische Abschreibung beträgt 95.600 statt 90.000 (Wiederbeschaffungswerte sind höher, Anderskosten).
  Kosten: 1.234.300 – 5.900 + 5.600 + Unternehmerlohn 66.000 = 1.300.000. Betriebsergebnis 34.000.
  Brücke: 34.000 – 5.600 + 71.600 (Korrekturen: Unternehmerlohn 66.000, Abschreibung 5.600) = 100.000.
- **Vor den Abschlussbuchungen aus LB 01** beträgt der vorläufige Gewinn 103.600: + ARA 1.000, – PRA 600, – RST 4.000 = 100.000.
- Die offenen Forderungen weichen von 9.5 ab. Das ist Absicht: Klasse 10 spielt ein Schuljahr später, `{{GJ}}` ist dann ein anderes Jahr.

### Kosten (LB 03 und LB 04)

| | Riff One | Lagerfeuer | Tiefgang | Jahr gesamt |
|---|---:|---:|---:|---:|
| Absatz = Produktion (Stück) | 1.100 | 900 | 400 | 2.400 |
| Nettoverkaufspreis | 640,00 € | 380,00 € | 720,00 € | 1.334.000,00 € |
| Fertigungsmaterial (mit Fremdbauteilen) | 215,00 € | 95,00 € | 245,00 € | 420.000,00 € |
| Fertigungslöhne | 90,00 € | 70,00 € | 95,00 € | 200.000,00 € |
| Sondereinzelkosten der Fertigung | – | – | 20,00 € | 8.000,00 € |
| Selbstkosten | 617,50 € | 377,00 € | 703,63 € | 1.300.000,00 € |
| Variable Kosten | 340,00 € | 200,00 € | 380,00 € | 706.000,00 € |
| Deckungsbeitrag | 300,00 € | 180,00 € | 340,00 € | 628.000,00 € |

- Gemeinkosten: Material 42.000 (10 %), Fertigung 330.000 (165 %), Verwaltung 180.000 (18 %), Vertrieb 120.000 (12 %).
- **Variable Gemeinkosten 78.000:** Hilfsstoffe 28.000, Strom der Fertigung 10.000, Versand (Fracht, Karton) 40.000. Das sind je Stück 35,00 € („Riff One“, „Lagerfeuer“) und 20,00 € („Tiefgang“). Mit den Einzelkosten von 628.000 ergeben sie die variablen Kosten von 706.000. Im Heft wird nur die „Riff One“ so aufgeschlüsselt (LB 04), LB 03 nennt keine variablen Kosten.
- Fixkosten im Jahr 594.000,00 €. Betriebsgewinn 34.000,00 €, weil der Unternehmerlohn von 66.000,00 € dazukommt.
- Kapazität: 3.000 Instrumente im Jahr, also 80 % Auslastung (neu festgelegt).
- **Gemeinsamer Fall:** Emil will die „Riff One“ für 560,00 € anbieten. In LB 03 liegt das unter den Selbstkosten. In LB 04 ist es für alle Stücke ein Verlust (54.000,00 €), als Zusatzauftrag über 40 Stück ein Gewinn (+ 8.800,00 €).
