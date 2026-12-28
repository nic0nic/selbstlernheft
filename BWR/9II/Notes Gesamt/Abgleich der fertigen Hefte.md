# Abgleich der fertigen Hefte

Helene, 24.12.2026. Alle fünf Hefte nacheinander gelesen wie ein Schüler, der sie der Reihe nach bearbeitet. Geprüft ist nur, was über einen Lernbereich hinausgeht. Am Heft ist nichts geändert. Pfade ab `BWR/9II/`.

**Urteil:** Fachlich passen die Hefte zusammen, der Lehrplan ist vollständig. **3 Fehler, 9 Sollte, 6 Kleinigkeiten**, 2 Fragen an die Lehrkraft. Kein Vorschlag ändert eine Aufgabennummer.

## Fehler

**F1. Entnahmen, Gewinn und Absauganlage in 3.3.6 widersprechen LB 01 und LB 02**

- `LB 03/Heft/9.3.03-eigenfinanzierung/uebungen.md`, 3.3.6: im Jahr `{{GJ-1}}` 100.000,00 € Gewinn und 59.500,00 € Entnahmen, Absauganlage für 38.000,00 € „im neuen Jahr“
- `LB 01/Heft/9.1.7-privatabschluss/uebungen.md`, 1.7.11 a: im selben Jahr 46.300,00 € Entnahmen. Die 59.500,00 € gehören zu `{{GJ}}` (1.7.2 bis 1.7.9). Auch der Gewinn passt nicht: Aus 1.7.12 und 1.7.11 folgen für `{{GJ-1}}` 61.800,00 €.
- `LB 02/Heft/9.2.12-gemischt/erarbeitung.md`, 2.12: Die Absauganlage kommt schon im Oktober `{{GJ}}` und kostet 24.000,00 €.

Alt:
> Saitgig hat im Geschäftsjahr {{GJ-1}} einen Gewinn von 100.000,00 € erzielt, Jakob hat davon 59.500,00 € entnommen. Im neuen Jahr soll eine Absauganlage für 38.000,00 € gekauft werden.

Neu (gleiche Zahlen, Zettel D aus 2.1):
> Saitgig hat im Geschäftsjahr {{GJ}} einen Gewinn von 100.000,00 € erzielt, Jakob hat davon 59.500,00 € entnommen. Im neuen Jahr soll ein Zuschnittautomat für 38.000,00 € gekauft werden.

Dazu in `uebungen-hilfen-loesungen.md` die Überschriften „Hilfe 3.3.6“ und „Lösung 3.3.6“: „Absauganlage“ → „Zuschnittautomat“, im Lösungssatz „Die Absauganlage kann also“ → „Der Zuschnittautomat kann also“.

**F2. Dasselbe Konto ist an denselben Tagen im Plus und im Minus**

| Stelle | Zeit | Konto |
|---|---|---|
| LB 01, 1.6 (Fall) | 07. und 08.04. | 41.300,00 € → 39.500,00 € |
| LB 03, 3.8.1 | 05. bis 15.04. | –28.000,00 € |
| LB 03, 3.8.1 | 25. bis 30.04. | +18.000,00 € |
| LB 05, 5.1 (Fall) | 25.04. bis 10.06. | überzogen |
| LB 01, 1.6.7 | 02. bis 12.06. | 38.700,00 € → 37.748,00 € |

Am einfachsten wandern die beiden Auszüge in LB 01 nach vorn, und LB 05 bekommt ein „Angenommen“. Kein Betrag ändert sich, auch die Lösungen nicht. Der 10. März ist ebenfalls ein Steuertermin.

`LB 01/Heft/9.1.6-privatkonto/erarbeitung.md`, Fall:
> Alt: `datum: 08.04.{{GJ}}` und `buchung: 07.04. | …`
> Neu: `datum: 10.02.{{GJ}}` und `buchung: 09.02. | …`

`LB 01/Heft/9.1.6-privatkonto/uebungen.md`, 1.6.7:
> Alt: `datum: 12.06.{{GJ}}`, Buchungen 02.06., 02.06., 05.06., 09.06., 10.06., 10.06.
> Neu: `datum: 12.03.{{GJ}}`, Buchungen 02.03., 02.03., 05.03., 09.03., 10.03., 10.03.

`LB 05/Heft/9.5.1-zahlungsverzug/erarbeitung.md`, Fall:
> Alt: Weil genau dieses Geld fehlt, muss Jakob sein Geschäftskonto überziehen. Die Bank verlangt dafür 9 % Zinsen im Jahr.
> Neu: Angenommen, Jakob muss für genau diesen Betrag so lange sein Geschäftskonto überziehen. Die Bank verlangt dafür 9 % Zinsen im Jahr.

**F3. Die CNC-Fräse ist gekauft und fällig, bevor das Darlehen kommt**

- `LB 02/Heft/9.2.05-kauf-buchen/erarbeitung.md`, 2.5 (Fall): Rechnung und Lieferung 10.04., zahlbar in 30 Tagen, also bis 10.05.
- `LB 03/Heft/9.3.07-kredite-buchen/erarbeitung.md`, 3.7 (Fall): Auszahlung des Darlehens für dieselbe Fräse erst am 01.07.

Dazu kommt: Wer LB 02 hinter sich hat, liest in LB 03 in fast jedem Fall, dass Saitgig die CNC-Fräse erst noch braucht (3.1, 3.2, 3.3, 3.5, 3.10, 3.11), ohne dass jemand den Rückblick erklärt.

3.7, Kontoauszug:
> Alt: `datum: 02.07.{{GJ}}` und `buchung: 01.07. | …`
> Neu: `datum: 05.05.{{GJ}}` und `buchung: 04.05. | …`

Der Rückblick gehört in den Kasten „Für diesen Bereich“, Text bei S1.

## Sollte

**S1. Zahlen im Kreis: in LB 02 erklärt, in LB 03 bis 05 nicht und dort anders gebraucht**

- `LB 02/Heft/bereich-kauf.md`, `bereich-jahresende.md`, `bereich-anlagen.md`: „Überall, wo im selben Abschnitt wieder ① steht, gehört derselbe Betrag hin.“ LB 01 sagt es in 1.5.2 ebenso.
- LB 03 bis 05 verwenden Kreiszahlen ohne Erklärung. Dort steht ① oft für dieselbe **Größe** mit anderem Betrag: 3.6.2 und 3.6.5 (Zinsen von drei Banken), 4.6.1 und 4.6.5 (Bankgutschrift 4.950,00 € und 3.564,00 €). Nach der Regel aus LB 02 trägt man den falschen Betrag ein.

Neu in `LB 03/Heft/bereich-kapital.md`, nach der Überschrift:
> [!FÜR DIESEN BEREICH]
> - Lege zusätzlich Bleistift und Lineal bereit.
> - **CNC-Fräse:** In Lernbereich 2 hat Saitgig sie schon gekauft. Hier geht es einen Schritt zurück: Woher kommt das Geld dafür?
> - **Zahlen im Kreis:** Steht im selben Abschnitt wieder ①, ist dieselbe Größe gemeint, zum Beispiel immer die Zinsen für die ganze Laufzeit. Bei einem anderen Angebot ist der Betrag ein anderer.

Neu in `bereich-bankkredit.md` und `bereich-kurzfristig.md`: die Punkte „CNC-Fräse“ und „Zahlen im Kreis“, bei „kurzfristig“ auch Bleistift und Lineal (3.8.1).

Neu in `LB 04/Heft/bereich-aktien.md`, `LB 05/Heft/bereich-ausfall.md` und `bereich-jahresende.md`:
> [!FÜR DIESEN BEREICH]
> - **Zahlen im Kreis:** Steht im selben Abschnitt wieder ①, ist dieselbe Größe gemeint. Bei einem anderen Fall ist der Betrag ein anderer.

Nach dem Bauen den Umbruch prüfen. Alle drei Hefte liegen unter ihrer Obergrenze.

**S2. „Buche …“ und „Bilde den Buchungssatz“ für dieselbe Aufgabe**

LB 01 und 02 schreiben durchgehend „Bilde den Buchungssatz“. LB 03 bis 05 wechseln zu „Buche“. Im Operatorenkatalog der Lehrkraft heißt „buchen“: in T-Konten eintragen.

| Aufgabe | Alt | Neu |
|---|---|---|
| 3.7.2 | Buche die Auszahlung. | Bereite die Buchung der Auszahlung vor und bilde den Buchungssatz. |
| 3.8.4 | Buche drei Vorgänge vom April. | Bilde die Buchungssätze zu drei Vorgängen vom April. |
| 4.2.5 | Buche die Zinsen (ohne Steuern). | Bilde den Buchungssatz für die Zinsen (ohne Steuern). |
| 4.2.7 | Buche die Gutschrift der Zinsen (ohne Steuern). | Bilde den Buchungssatz für die Gutschrift der Zinsen (ohne Steuern). |
| 4.5.6 | Buche die beiden Käufe. | Bilde die Buchungssätze für die beiden Käufe. |
| 4.5.7 c | … Ertragskonto und buche. | … Ertragskonto und bilde den Buchungssatz. |
| 4.5.8 | Buche die Depotgebühr. | Bilde den Buchungssatz für die Depotgebühr. |
| 5.1.6 | Buche die Beträge ① und ② der Mahnung. | Bilde den Buchungssatz für die Beträge ① und ② der Mahnung. |
| 5.1.7 | Buche den Zahlungseingang. | Bilde den Buchungssatz für den Zahlungseingang. |
| 5.1.8 | Prüfe die Mahnung und buche sie. | Prüfe die Mahnung und bilde den Buchungssatz. |
| 5.3.3 | Buche den Ausfall der Forderung … | Bilde den Buchungssatz für den Ausfall der Forderung … |
| 5.3.6 | Buche beides in einem Buchungssatz. | Bilde dafür einen einzigen Buchungssatz. |
| 5.4.4 | Buche die Einzelwertberichtigung ① … | Bilde den Buchungssatz für die Einzelwertberichtigung ① … |
| 5.4.7 | Buche die Pauschalwertberichtigung ②. | Bilde den Buchungssatz für die Pauschalwertberichtigung ②. |

4.6.6 („Buche den Verkauf der Isarwerk-Aktien“) bleibt: Dort wird wirklich in T-Konten gebucht.

**S3. LB 04 fragt, LB 01 bis 03 geben Arbeitsaufträge**

Regel in `CLAUDE.md`: Aufgaben mit Operatoren. In LB 01 bis 03 steht fast immer einer (z. B. 1.5.4, 2.4.3, 3.6.2), in LB 04 fehlt er oft. Alle Stellen in `LB 04/Heft/9.4-…/erarbeitung.md`, die letzte in LB 05.

| Aufgabe | Alt | Neu |
|---|---|---|
| 4.1.3 a | Gibt es eine Anlage, die dreimal „gut“ hat? | Gib an, ob eine Anlage dreimal „gut“ hat. |
| 4.1.3 c | Was muss man also in Kauf nehmen, wenn man mehr verdienen will? Antworte in einem Satz. | Beschreibe in einem Satz, was man in Kauf nehmen muss, wenn man mehr verdienen will. |
| 4.1.5 a | Zu welchem Kriterium passen die Angaben? | Ordne jeder Gesellschaft das Kriterium zu, zu dem die Angaben passen. |
| 4.1.7 a | Welches Ziel verspricht die App jeweils? Schreibe das Fachwort dazu. | Gib mit dem Fachwort an, welches Ziel die App jeweils verspricht. |
| 4.2.2 | Welches Angebot soll Jakob nehmen? Entscheide und begründe. | Entscheide, welches Angebot Jakob nehmen soll, und begründe. |
| 4.3.3 a | Wie viel Geld muss man für den Kauf insgesamt einsetzen? | Berechne, wie viel Geld man für den Kauf insgesamt einsetzen muss. |
| 4.3.3 b | Wie viel bleibt in einem Jahr von der Miete übrig? | Berechne, wie viel in einem Jahr von der Miete übrig bleibt. |
| 4.3.5 c | Wie viel verdient Saitgig in diesem Monat an der Miete? | Gib an, wie viel Saitgig in diesem Monat an der Miete verdient. |
| 4.4.1 | Wie ändert sich der Kurs der Aktie nach diesen Nachrichten? Kreuze an. | Kreuze an, wie sich der Kurs der Aktie nach diesen Nachrichten ändert. |
| 4.4.3 b | Was spricht dafür, das Geld aufzuteilen? Und worauf verzichtet man dabei? | Nenne einen Grund, das Geld aufzuteilen, und gib an, worauf man dabei verzichtet. |
| 4.5.1 | Was spricht für Aktien, was dagegen? Kreuze an. | Kreuze an, was für Aktien spricht und was dagegen. |
| 4.6.7 | Was machen die Spesen mit einem Gewinn, was mit einem Verlust? | Beschreibe, wie die Spesen einen Gewinn und wie sie einen Verlust verändern. |
| 4.7.2 | Was hätten die 11.918,00 € in zwei Jahren gebracht? | Berechne, was die 11.918,00 € in zwei Jahren gebracht hätten. |
| 4.7.3 b | Was hätte sein Risiko kleiner gemacht? | Nenne außerdem, was sein Risiko kleiner gemacht hätte. |
| 4.7.5 | Was empfiehlst du ihr? | Empfiehl ihr eine Möglichkeit. |
| 5.1.3 c | Reicht das, um die Zinsen der Bank aus Aufgabe 5.1.1 zu bezahlen? | Prüfe, ob das reicht, um die Zinsen der Bank aus Aufgabe 5.1.1 zu bezahlen. |

**S4. „Liquidität“ bedeutet in LB 03 und LB 04 zweierlei, ohne Hinweis**

- `LB 03/Heft/9.3.01-finanzierungsregel/erarbeitung.md`, 3.1, Neues Wort: Zahlungsfähigkeit des Unternehmens
- `LB 04/Heft/9.4.1-magisches-dreieck/erarbeitung.md`, vor 4.1.6: wie schnell eine Anlage wieder Geld wird

Bei „Selbstfinanzierung“ (2.10 und 3.3) sagen beide Hefte, dass es zwei Bedeutungen gibt. Hier fehlt das.

Alt (4.1):
> - **Liquidität:** Wie schnell wird aus der Anlage wieder Geld auf dem Konto?

Neu:
> - **Liquidität:** Wie schnell wird aus der Anlage wieder Geld auf dem Konto? (Bei einem Unternehmen heißt Liquidität: Es kann alle fälligen Zahlungen pünktlich leisten.)

**S5. Zinsformel und Zinstage in LB 04 anders als in LB 03 und LB 05**

- `LB 03/Heft/9.3.04-zinsrechnung/erarbeitung.md`, 3.4, Merkkasten, und `LB 05/Heft/9.5.1-zahlungsverzug/erarbeitung.md`, vor 5.1.1: Z = K · p · t : (100 · 360), „Der erste Tag zählt nicht, der letzte zählt.“
- `LB 04/Heft/9.4.2-zinsertraege/erarbeitung.md`, 4.2, Werkzeugkarte: „Zinsen = Kapital · Zinssatz · Tage …“, der letzte Tag wird nicht erwähnt. Dass es dieselbe Formel ist, steht nirgends.

Alt (4.2, Werkzeugkarte):
> **Zinstage zählen:** Jeder Monat hat 30 Tage. Der Tag der Einzahlung zählt nicht mit.

Neu:
> **Zinstage zählen:** Jeder Monat hat 30 Tage. Der erste Tag zählt nicht, der letzte zählt.\
> Bei den Krediten heißt dieselbe Formel kurz Z = K · p · t : (100 · 360).

In `LB 04/Heft/zusammenfassung-anlegen.md`, 4.2: „der Tag der Einzahlung zählt nicht mit“ → „der erste Tag zählt nicht, der letzte zählt“.

**S6. 3.7 verschiebt in die 10. Klasse, was LB 02 schon gelehrt hat**

- `LB 03/Heft/9.3.07-kredite-buchen/erarbeitung.md`, Zeile 88
- `LB 02/Heft/9.2.03-abschreibung-linear/erarbeitung.md`, 2.3: verteilt die Kosten der Fräse auf fünf Jahre

Gemeint ist die Rechnungsabgrenzung (Lehrplan 10 II).

Alt:
> In der 10. Klasse lernst du, Aufwand auf mehrere Jahre zu verteilen.

Neu:
> In der 10. Klasse lernst du die Rechnungsabgrenzung. Mit ihr ordnet man Zahlungen dem richtigen Geschäftsjahr zu.

**S7. Dasselbe Factoring-Angebot zweimal, ohne Bezug**

- `LB 03/Heft/9.3.10-alternativen/erarbeitung.md`, 3.10.5: Zupfinger, 47.600,00 €, 90 Tage, 3 %, Gebühr berechnen
- `LB 05/Heft/9.5.5-factoring/erarbeitung.md`, 5.5 und 5.5.1: derselbe Fall, dieselbe Rechnung, Factoring wieder als „Neues Wort“

Die Teilung (Liquidität in LB 03, Ausfallrisiko in LB 05) ist entschieden. Es fehlt nur der Satz, der den Unterschied nennt.

Alt (5.5, Fall, letzter Satz):
> Das Ausfallrisiko übernimmt sie im Vertrag.

Neu:
> Das Ausfallrisiko übernimmt sie im Vertrag. Vielleicht kennst du das Angebot aus Lernbereich 3. Dort ging es um schnelles Geld, hier geht es um die Sicherheit.

**S8. Pausenmarken nennen „Teil A“ und „Teil B“, die in LB 04 und 05 nirgends stehen**

In 2.4 tragen die Kästen die Namen („Teil A: Was kostet jede Fräse im Jahr?“), in 1.7 heißt es „Teil 1“ und „Teil 2“. In 4.1, 4.5, 4.6, 5.2, 5.3 und 5.4 steht nur in der Pause „Teil A ist geschafft“. Jeweils in `erarbeitung.md` die Kastentitel ergänzen:

| Abschnitt | Neu, erster Kasten | Neu, Kasten nach der Pause |
|---|---|---|
| 4.1 | Teil A: Drei Töpfe | Teil B: Was macht mein Geld dort? |
| 4.5 | Teil A: Vor dem Kauf | Teil B: Zwei Vorschläge für die Buchung |
| 4.6 | Teil A: Die Abrechnung der Bank | Teil B: Die zweite Aktie |
| 5.2 | Teil A: Kommt das Geld noch? | Teil B: 1. August: Wiesgruber ist zahlungsunfähig |
| 5.3 | Teil A: Zurück zum Verkauf | Teil B: 10. Dezember: Ein Teil kommt doch |
| 5.4 | Teil A: Der schlimmste Fall | Teil B: Auch einwandfreie Kunden zahlen manchmal nicht |

In `LB 01/Heft/9.1.7-privatabschluss/erarbeitung.md` an allen Stellen „Teil 1“ → „Teil A“, „Teil 2“ → „Teil B“ (zwei Kastentitel, Pause, Merkkasten).

**S9. Eine Firma aus Passau mietet einen Stellplatz in Regensburg**

- `LB 02/Heft/9.2.08-gwg/uebungen.md`, 2.8.6: Klecks & Klammer, Dreiflüsseplatz 2, 94032 Passau
- `LB 04/Heft/9.4.3-sachwerte/erarbeitung.md`, vor 4.3.5: Die Inhaberin möchte einen Stellplatz im Hof von Saitgig mieten

Alt:
> Die Inhaberin von „Klecks & Klammer“, einem Laden für Bürobedarf, möchte ihn mieten.

Neu:
> Die Inhaberin einer Töpferei in der Nachbarschaft möchte ihn mieten.

## Kleinigkeit

**K1. Nummern der Kontoauszüge laufen nicht mit dem Datum**

Jetzt: Nr. 42 am 30.09. (3.7.6), Nr. 41 im Oktober (4.5), Nr. 87 am 14.11. (5.3.13), Nr. 9 am 18.12. (4.2.7). Im Folgejahr Nr. 17 im Mai (4.5.12), Nr. 6 am 10.06. (4.2.4). 1.6, 1.6.7, 3.7 und 3.7.6 stimmen, auch nach F2 und F3.

| Stelle | Alt | Neu |
|---|---|---|
| 4.5, vor 4.5.2 | `nr: 41` | `nr: 45` |
| 5.3.13 | `nr: 87` | `nr: 49` |
| 4.2.7 | `nr: 9` | `nr: 53` |
| 4.2.4 | `nr: 6` | `nr: 21` |

**K2. Zusammenfassungen: Abschnittsnummer fehlt ab LB 04, Bereich „Börse und Streuung“**

LB 01 bis 03 und „Geld anlegen“ nennen im Titel den Abschnitt („3.6 Effektiver Zinssatz“), damit man nachschlagen kann. Neue Titel:

- `LB 04/Heft/zusammenfassung-boerse.md`: vor alle fünf Titel „4.4“
- `LB 04/Heft/zusammenfassung-aktien.md`: „4.5 und 4.6 Ein Schema für Kauf und Verkauf“, „4.5 und 4.6 Buchen“, „4.5 Dafür und dagegen“, „4.7 Vor einer Anlage fragen“
- `LB 05/Heft/zusammenfassung-ausfall.md`: „5.1 bis 5.3 Der Weg einer Forderung“, „5.1 Zahlungsverzug“, „5.2 Drei Arten von Forderungen“, „5.2 Insolvenz“, „5.3 Ein Schema für alle Ausfälle“, „5.3 Wann ändert sich die Umsatzsteuer?“
- `LB 05/Heft/zusammenfassung-jahresende.md`: „5.4 Wertberichtigungen am 31.12.“, „5.4 Direkt oder indirekt“, „5.5 Factoring“, „5.6 Der Entscheidungsbaum für alles nach dem Verkauf“

**K3. Prozentformeln in verschiedener Form**

LB 02 schreibt „Abschreibungssatz in % = Bruch“. Davon weichen ab:

| Stelle | Alt | Neu |
|---|---|---|
| 3.2, Merkkasten und Zusammenfassung | Eigenkapitalquote = Bruch % | Eigenkapitalquote in % = Bruch |
| 3.6, Merkkasten und Zusammenfassung | effektiver Zinssatz = Bruch | effektiver Zinssatz in % = Bruch |
| 4.3, Merkkasten | Rendite in % = (Miete – Kosten im Jahr) · 100 : eingesetztes Geld | `Rendite in % = \frac{(Miete – Kosten im Jahr) · 100}{eingesetztes Geld}` |
| 4.4, Merkkasten | Änderung in Prozent = Änderung in € · 100 : alter Wert | `Änderung in % = \frac{Änderung · 100}{alter Wert}` |
| 5.2, Merkkasten und Zusammenfassung | Insolvenzquote in % = (Vermögen – Kosten des Verfahrens) · 100 : alle Schulden | `Insolvenzquote in % = \frac{(Vermögen – Kosten des Verfahrens) · 100}{alle Schulden}` |

**K4. „Kreditwürdig“ und „Bonität“ sind nicht verbunden**

- `LB 03/Heft/9.3.02-eigenkapitalquote/erarbeitung.md`, 3.2, Merkkasten: „kreditwürdig“
- `LB 05/Heft/9.5.2-zweifelhaft/erarbeitung.md`, Zeile 29

Alt:
> Wie sicher ein Kunde zahlen kann und zahlen wird, nennt man seine **Bonität**.

Neu:
> Wie sicher ein Kunde zahlen kann und zahlen wird, nennt man seine **Bonität** oder Kreditwürdigkeit.

**K5. Verweis „aus der Unternehmensführung“ führt an die falsche Stelle**

- `LB 05/Heft/9.5.2-zweifelhaft/erarbeitung.md`, Zeile 128
- Die Haftung steht in 1.5 (vor 1.5.4), also im Bereich „Geld des Unternehmers“, nicht im Bereich „Führung“.

Alt:
> Das kennst du aus der Unternehmensführung.

Neu:
> Das kennst du vom Unternehmerlohn (Lernbereich 1).

**K6. Ben ist nur in LB 04 „Azubi“**

`LB 04/Heft/9.4.1-magisches-dreieck/erarbeitung.md` und `9.4.3-sachwerte/erarbeitung.md`, jeweils im Fall. Alle anderen Hefte: „der Auszubildende“.

Alt:
> Ben, der Azubi

Neu:
> Ben, der Auszubildende

## Geprüft, stimmt überein

- **Saitgig:** Personen, Rollen, Preise, Absatz, Anfangsbilanz, Kreditlinie 70.000,00 €, Kontokorrentzins 9 %, Fräse 80.000,00 € und 5 Jahre, Isarwerk (24,00 € und 25,00 €), Zupfinger und Dreiklinger passen zusammen und zu `Saitgig.md`.
- **Konten:** Alle Nummern und Kürzel in den fünf Heften stehen so in `kontenplan.md` (per Skript).
- **Vorspann, „Das ist der Fall“, (Hilfe), „Jetzt lösbar“, Übungsüberschrift:** überall gleich.
- **Vorwissen:** Was die Hefte voraussetzen, steht in einem früheren Abschnitt oder kommt aus der 7. und 8. Klasse. Skonto, Einkauf auf Ziel und Umsatzsteuer werden kurz erinnert.
- **Lehrplan 9 II:** Über alle fünf Lernbereiche fehlt nichts Verbindliches. Die praxisorientierte Maßnahme ist entschieden.
- **AP:** Keine Aufgabe steht in zwei Lernbereichen. Doppelt sind nur 2023 NT 3 und 2024 HT 4 in 3.11, 2025 HT 2.4 in 4.7 sowie die Trainingsaufgaben in 5.6, alle gewollt und im selben Lernbereich.
- **Einstiege:** „Zwei nennen verschiedene Beträge, du klärst es“ kommt viermal vor (2.2, 2.6, 4.6, 5.3), auf 43 Abschnitte verteilt. Kein Handlungsbedarf, die Aufgaben bauen darauf auf.

## Nur die Lehrkraft kann entscheiden

1. **AP 2023 NT 3.2.5 (Abschreibung der CNC-Fräse, Kauf im Juni) steht in keinem Heft.** Nach LB 02 und 03 fehlt kein Stoff mehr. Der Lösungsvorschlag nimmt aber den Auszahlungsbetrag des Darlehens (77.610,00 €) als Anschaffungskosten. Eintragen oder weglassen? Wenn ja: in `LB 03/Heft/bereiche.json` bei `9.3.11-entscheidung` ein eigener Eintrag „AP 2023 NT 3.2.5“ mit `braucht` `9.2.06-zeitanteilig` und `9.3.06-effektivzins`, dazu ein Satz zur Bemessungsgrundlage in der Lösungsdatei. Empfehlung: weglassen, `Abgleich.md` (Abschnitt 5, „steht mit Absicht in LB 03“) entsprechend berichtigen.
2. **Gebühr für das Factoring zweimal berechnen (3.10.5 a und 5.5.1)?** Mit S7 ist es eine Wiederholung mit Ansage. Soll sie wegfallen, bleibt die Nummer 5.5.1 und die Aufgabe heißt: „Von den 47.600,00 € behält der Factor 3 %, das sind 1.428,00 €. Berechne, wie viel Saitgig sofort bekommt.“ Empfehlung: so lassen, weil LB 05 auch ohne LB 03 bearbeitet werden kann.
