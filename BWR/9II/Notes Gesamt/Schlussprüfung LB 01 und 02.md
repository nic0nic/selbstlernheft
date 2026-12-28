# Schlussprüfung LB 01 und LB 02

Viktor, Fachprüfer, 25.12.2026. Stand: Commit aece525. An den Heften ist nichts geändert. Pfade ab `BWR/9II/`.

**Urteil:** Alle Zahlen, Buchungssätze, Konten und T-Konten in beiden Lernbereichen stimmen. **0 Fehler, 3 Sollte, 5 Kleinigkeiten.** Kein Fund führt zu einem falschen Ergebnis in einer Lösung.

## Fehler

Keine.

## Sollte

**S1. 2.7.7: ① und ② stehen für andere Beträge als vorher im selben Abschnitt**

`LB 02/Heft/9.2.07-abschreibung-buchen/uebungen.md`, Zeile 4 und 7, dazu `uebungen-hilfen-loesungen.md`, Lösung 2.7.7 b).

`bereich-jahresende.md` sagt: „Überall, wo im selben Abschnitt wieder ① steht, gehört derselbe Betrag hin.“ In 2.7.2 und 2.7.3 ist ① = 12.000,00 € und ② = 68.000,00 € (CNC-Fräse). In 2.7.7 ist ① = 2.500,00 € und ② = 33.500,00 € (Kombi). Bei „Nenne den Restbuchwert ②“ müsste der Schüler nach der Regel 68.000,00 € hinschreiben.

Alt (Aufgabe):
> Die Abschreibung ① für dieses Jahr beträgt 2.500,00 €.

> Nenne den Restbuchwert ②.

Neu:
> Die Abschreibung für dieses Jahr beträgt 2.500,00 €.

> Nenne den Restbuchwert.

Alt (Lösung): `Restbuchwert: 36.000,00 – 2.500,00 = [[33.500,00]] € ②`
Neu: `Restbuchwert: 36.000,00 – 2.500,00 = [[33.500,00]] €`

Alle anderen Kreiszahlen in LB 01 und LB 02 halten die Regel ein.

**S2. 2.4.11 b): „Übersicht“ meint zwei verschiedene Tabellen**

`LB 02/Heft/9.2.04-investitionsrechnung/uebungen.md`, Aufgabe 11, und `uebungen-hilfen-loesungen.md`, Zeile mit „Typische Fehler“.

Teil a) nennt die Kostentabelle „Übersicht“ („Ergänze die Übersicht“, Kasten „Eine halb fertige Übersicht“). Teil b) verlangt „zwei Gründe aus der Übersicht“ und meint die Tabelle darunter. Wer aus der Kostentabelle „A kostet 250,00 € weniger“ nimmt (49.500,00 – 49.250,00), hat die Aufgabe wörtlich erfüllt. Die Lösung sagt ihm aber: „es steht aber nicht in der Übersicht“. Das stimmt so nicht.

Alt (Aufgabe):
> Wähle dafür zwei Gründe aus der Übersicht und erkläre jeweils kurz, was Saitgig davon hat.

Neu:
> Wähle dafür zwei Gründe aus der Tabelle unten und erkläre jeweils kurz, was Saitgig davon hat.

Alt (Lösung):
> Dass A um 250,00 € günstiger ist, stimmt, es steht aber nicht in der Übersicht.

Neu:
> Dass A um 250,00 € günstiger ist, stimmt. Gefragt sind aber Gründe aus der unteren Tabelle, und dort stehen keine Kosten.

**S3. Vier Merkkästen in LB 01 sind nicht als nötig gekennzeichnet**

Regel in `CLAUDE.md`: Merkkästen, die man für eine Aufgabe braucht, tragen `braucht=`. In LB 02 ist das gemacht, in LB 01 fehlt es bei vier Kästen. Im normalen Heft stört das nicht. Stellt man in der HTML-Auswahl alle Merkkästen ans Ende, stehen sie hinter den Übungen, die sie brauchen, und es kommt keine Warnung.

| Datei in `LB 01/Heft/` | Was nur im Kasten steht | Kopfzeile alt | Kopfzeile neu |
|---|---|---|---|
| `9.1.2-leitungssysteme/erarbeitung.md`, Zeile 74 | Die Namen „Stabliniensystem“ und „Stabsstelle“, Zählen der Ebenen ohne Stab | `[!MERKE\|zusammen\|klasse=drittel]` | `[!MERKE\|zusammen\|klasse=drittel\|braucht=1.2.8, 1.2.10]` |
| `9.1.5-unternehmerlohn/erarbeitung.md`, Zeile 91 | nicht gebucht, kein Aufwand, steigt mit der Verantwortung | `[!MERKE\|zusammen]` | `[!MERKE\|zusammen\|braucht=1.5.10]` |
| `9.1.6-privatkonto/erarbeitung.md`, Zeile 86 | Einkommen- und Kirchensteuer sind privat, keine Vorsteuer bei privaten Käufen | `[!MERKE\|zusammen]` | `[!MERKE\|zusammen\|braucht=1.6.7, 1.6.9]` |
| `9.1.7-privatabschluss/erarbeitung.md`, Zeile 171 | Buchung bei Verlust. 1.7.13 und 1.7.14 verlangen ausdrücklich „das Schema aus dem Merkkasten“ | `[!MERKE\|zusammen]` | `[!MERKE\|zusammen\|braucht=1.7.13, 1.7.14]` |

Die `\|` sind nur wegen dieser Tabelle maskiert, in der Datei steht ein einfaches `|`.

## Kleinigkeiten

**K1. Lösung 2.8.6: Der typische Fehler ist nicht nachvollziehbar**

`LB 02/Heft/9.2.08-gwg/uebungen-hilfen-loesungen.md`. 640,00 € liegen unter 800,00 €. Auch wer beide Stühle zusammenrechnet, kommt also auf `0890 GWG`. Die Begründung erklärt den Fehler nicht.

Alt:
> **Typischer Fehler:** Die 640,00 € für beide Stühle auf `0870 BGA`, weil 640,00 nahe an der Grenze wirkt. Es zählt der Preis für **einen** Stuhl.

Neu:
> **Typischer Fehler:** alles auf `0870 BGA`, weil es Büromöbel auf einer Rechnung sind. Prüfe jeden Posten einzeln, und zwar mit dem Preis für **ein** Stück.

**K2. 2.10.7: Die Trockenkammer hält 5 Jahre, in 2.3.7 sind es 16**

`LB 02/Heft/9.2.10-kreislauf/uebungen.md`, Zeile 12 und 13. In 2.3.7 wird eine Trockenkammer mit 6,25 % abgeschrieben, also 100 : 6,25 = 16 Jahre. Die Rechnungen stimmen beide, nur passen die Angaben nicht zusammen. Am einfachsten bekommt 2.10.7 eine andere Anlage, die Beträge bleiben (30.000,00 : 5 = 6.000,00 €, davon 30 % = 1.800,00 €).

Alt:
> Steuern bei der Trockenkammer

> Eine Trockenkammer für 30.000,00 € wird 5 Jahre genutzt und linear abgeschrieben.

Neu:
> Steuern bei der Presse

> Eine Presse für Gitarrenkörper kostet 30.000,00 €, wird 5 Jahre genutzt und linear abgeschrieben.

Dazu die Überschrift in `uebungen-hilfen-loesungen.md`: „Lösung 2.10.7 Trockenkammer“ → „Lösung 2.10.7 Presse“.

**K3. Hilfe 2.6.9: falsches Wort**

`LB 02/Heft/9.2.06-zeitanteilig/uebungen-hilfen-loesungen.md`. „Vom Ende“ klingt, als solle man ab dort zählen. Gemeint sind die 5 + 5 · 12 = 65 Monate bis dahin.

Alt:
> Zähle wie in Aufgabe 2.6.6, wie viele Monate vom Ende des sechsten Kalenderjahrs schon verbraucht sind.

Neu:
> Zähle wie in Aufgabe 2.6.6, wie viele Monate bis zum Ende des sechsten Kalenderjahrs schon gezählt wurden.

**K4. 1.2.10: Der Buchstabe E ist doppelt belegt**

`LB 01/Heft/9.1.2-leitungssysteme/uebungen.md`, Aufgabe 10. **E** ist das Einliniensystem und zugleich die fünfte Aussage. Auf dem Block steht dann „C: E“ und „E: S“. Die Aussagen besser mit **1** bis **5** statt **A** bis **E** bezeichnen, ebenso in der Tabelle der Lösung 1.2.10.

**K5. Lösung 2.7.7 b): Das Gegenkonto der AK ist nicht angegeben**

`LB 02/Heft/9.2.07-abschreibung-buchen/uebungen-hilfen-loesungen.md`. Im T-Konto steht `4400 VE` im Soll. Die Aufgabe sagt aber nicht, wie der Kombi bezahlt wurde. Wer `2800 BK` schreibt, hält das für einen Fehler.

Neu, unter dem T-Konto:
> Vor den 36.000,00 € darf auch `2800 BK` stehen. Die Aufgabe sagt nicht, wie der Kombi bezahlt wurde.

## Änderungen aus aece525

Alle Stellen in LB 01 und LB 02 gelesen, kein Befund:

- **1.6, Fall:** Auszug Nr. 14 vom 10.02., 41.300,00 – 1.800,00 = 39.500,00 €. Das Reisebüro steht nur noch hier, kein Text nennt noch April.
- **1.6.7:** Auszug Nr. 23 vom 12.03., neuer Stand 37.748,00 €. Der 10. März ist ein Steuertermin, 2.700,00 € sind genau drei Monate zu 900,00 € aus 1.5.2. Nummer und Datum passen zu Nr. 14 und zu Nr. 31 vom 05.05. in LB 03.
- **1.7:** „Teil A“ und „Teil B“ an allen vier Stellen, „Teil 1“ und „Teil 2“ kommen in beiden Lernbereichen nicht mehr vor.
- **Lösung 2.12.3:** Verweis „2.3 und 2.4“ passt zur Aufgabe.

## Was geprüft ist

**Vollständig**

- Alle 63 Aufgaben in LB 01 und alle 111 in LB 02 gelesen, jeweils mit Hilfe und Lösung, dazu Fälle, Merkkästen, Bereichsseiten, alle fünf Zusammenfassungen und `vorspann.md`.
- Mit Skript nachgerechnet: alle Gleichungen im Text und in Lücken, alle Summen in den Schemata, Soll = Haben in jedem Buchungssatz, jede Kontonummer mit Kürzel gegen den Kontenplan, dazu 62 Werte von Hand eingegeben (typische Fehler, Kontostände, Belegsummen, Umsatzsteuer).
- Jede Aufgabe hat eine Lösung. Jede Marke „(Hilfe)“ hat eine Hilfe und umgekehrt. Alle Verweise auf andere Aufgaben zeigen auf die richtige.
- Grafiken: Beschriftungen aller SVG, dazu Balkenlängen, Linien, Punkte und Lösungsebenen der Diagramme in LB 02 aus den Koordinaten.
- Zusammenhang über mehrere Aufgaben: Familienausgaben (1.5.2) und Jahresbeträge (1.7.2), Eigenkapital der früheren Jahre (1.7.11 bis 1.7.14), CNC-Fräse in 2.2 bis 2.7, Kombi in 2.6.9 und 2.7.7.
- Alle AP-Verweise beider Lernbereiche gegen Angabe und Lösungsvorschlag: Der Stoff ist an der Stelle jeweils bekannt. Bei AP 2023 HT 6.4, AP 2024 NT 6.1.1 und 6.3.1 und AP 2025 HT 4.1 fehlt im Volltext das Bild oder der Beleg, dort nur nach dem Lösungsvorschlag beurteilt.

**Nur stichprobenartig oder nicht**

- Aussehen der Seiten: nur der Text aus den gebauten PDF vom 24.12. an einzelnen Stellen (Belege, Kontoauszüge, 2.1.7, 2.7.7, 2.12). Keine Bilder angesehen, nichts neu gebaut.
- Gesetzliche Werte (AfA-Tabelle, GWG-Grenzen, degressive Abschreibung, 3,5 % Grunderwerbsteuer, 3 % beim Gebäude) mit `LB 02/Notes/Recherche.md` verglichen, nicht selbst neu im Gesetz nachgelesen.
- HTML-Auswahl, Online-Lösungen und QR-Codes nicht geprüft.
