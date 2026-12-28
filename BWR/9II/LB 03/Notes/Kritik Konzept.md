# LB 03: Kritik am Konzept

Ruth, Fachkritikerin, 23.12.2026. Stellen beziehen sich auf `Konzept.md`. Alle AP-Verweise wurden mit `show_ap.py --loesung` gelesen, alle Zahlen mit Python nachgerechnet.

## Zuerst: `9.3.08-kontokorrent` als Prototyp (7.9)

**Urteil:** Fall, Kontoverlauf und Beträge tragen. Vor dem Bau müssen K1 bis K5 erledigt sein. Kein Punkt verlangt einen neuen Fall.

### Muss behoben werden

**K1 Die AP-Antwort wird nirgends gelernt** (Schritt 3, Übung „Aussage beurteilen“)
- 2024 NT 1.5.1 wird mit „jederzeit ganz oder teilweise **ohne weitere Rücksprache mit der Bank**“ gelöst. Das lässt sich aus einem Kontoverlauf nicht ablesen und steht in keinem Schritt. Der „Merksatz in zwei Zeilen“ hat keinen Inhalt.
- Vorschlag: Nach Schritt 3 ein Kasten mit vier Merkmalen, jedes am Bild belegt: bis zur Kreditlinie ohne neue Rückfrage nutzbar; Zinsen nur für Betrag und Tage im Minus; jeder Zahlungseingang tilgt; teurer als ein Darlehen (hier 9 % gegen 4,5 %).

**K2 Geduldete Überziehung kommt nur in der Übung vor**
- Die Übung rechnet mit 14 % über der Linie, die Erarbeitung erklärt weder Wort noch Sache. Offen ist auch, ob 14 % statt oder zusätzlich zu 9 % gelten und was mit den ersten 70.000,00 € ist. Die Bankansicht in 2024 NT 1.5 nennt diesen Zinssatz.
- Vorschlag: eine Zeile am Diagramm: „Unter der Linie: Die Bank duldet das manchmal, für diesen Teil gilt der höhere Zinssatz.“ In der Übung beide Teile rechnen lassen. Mit 14,4 % statt 14 % geht es auf: 70.000,00 € zu 9 % = 17,50 € am Tag, 5.000,00 € zu 14,4 % = 2,00 € am Tag, 6 Tage = 105,00 + 12,00 = **117,00 €**.

**K3 Der Ratenkredit-Vergleich ist falsch** (Schritt 5)
- 42,00 € kostet ein Kredit über 600,00 € zu 7 % nur, wenn ein Jahr lang nichts getilgt wird. Ein Ratenkredit wird monatlich getilgt und kostet bei zwölf Raten rund 23 €. Das widerspricht genau der Einsicht aus 7.5 (Zinsen von der Restschuld), und „Ratenkredit“ ist nicht eingeführt.
- Vorschlag: streichen. 4,00 € in 20 Tagen und 72,00 € bei dauerhaftem Minus reichen.
- Außerdem: Ein Dispo setzt in der Regel Volljährigkeit voraus. Ben als „19 Jahre“ einführen.

**K4 Die richtige Vermutung ist als solche erkennbar** (Schritt 2)
- „Nur für das, was wirklich fehlt“ verrät die Antwort. Der naheliegende Schülerfehler fehlt: 28.000,00 € über alle 20 Tage im Minus = **140,00 €**.
- Vorschlag: vier Stimmen ohne Wertung: Ben 525,00 €, Goran 210,00 €, Emil 140,00 €, Aylin 100,00 €. Die Beträge 525 und 210 stehen da, 140 und 100 rechnet der Schüler. Danach entscheidet der Kontoauszug.

**K5 Allein gebaut fehlt die Voraussetzung**
- `9.3.04-zinsrechnung` ist Pflicht, existiert beim Prototyp aber nicht.
- Vorschlag: Werkzeugkarte „vom Jahr zum Tag“ in drei Zeilen. Die Zahlen gehen ohne Formel auf: 28.000,00 € zu 9 % = 2.520,00 € im Jahr = **7,00 € am Tag**. 12.000,00 € = 1.080,00 € im Jahr = **3,00 € am Tag**. 10 · 7 + 10 · 3 = 100. Auch Ben passt: 0,20 € am Tag. Dann wird `9.3.04-zinsrechnung` „hilfreich“. LB 04 macht es genauso (`LB 04/Konzept.md`, Abschnitt 4).

### Sollte behoben werden

**K6 Zeichnen allein zu Hause** (Schritt 1). Viele verbinden die vier Punkte schräg. Vorschlag: Skala vorgeben (+20.000 bis –70.000, 10.000 € = 0,8 cm, 1 Tag = 0,5 cm, also 7,2 × 15 cm), Strich vom 01. bis 05.04. und ersten Sprung vordrucken, dazu: „Der Kontostand bleibt gleich, bis wieder etwas gebucht wird.“

**K7 „Noch verfügbar?“ wird nicht vorbereitet.** Die Bankansicht der AP ist eine Zahl im Minus, die Kontoauszüge in 2023 HT 2.3, 2024 HT, 2025 HT und 2025 NT zeigen „verfügbar“ bei Guthaben. Vorschlag: Frage am Diagramm „Wie viel darf Jakob am 05.04. noch ausgeben?“ (**42.000,00 €**) und am 25.04. (**88.000,00 €**). Die Übung nimmt einen anderen Betrag im Minus.

**K8 „Kein eigenes Kreditkonto“ ist unbegründet** (Schritt 4). In der Bilanz steht 4200 KBKV, und 7.7 lehrt es. Vorschlag: „Das Konto 2800 BK heißt im Kontenplan Bank (Kontokorrentkonto). Der Kredit entsteht, wenn es ins Minus geht.“ Dazu eine Buchung ohne Kreditkonto: Kunde zahlt, 2800 BK an 2400 FO 16.000,00 €. 7510 ZAW und 6750 KGV hier einführen, weil `9.3.07-kredite-buchen` nur „hilfreich“ ist.

**K9 Übung „wofür taugt der Kredit?“** braucht für die Fräse die Goldene Finanzierungsregel, die keine Voraussetzung ist. Vorschlag: mit Stoff des Abschnitts lösbar machen: 80.000,00 € liegen über der Linie, und 9 % über Jahre sind doppelt so teuer wie 4,5 %. Bei „Holz“ dazuschreiben, wann die Kunden zahlen, sonst gelten ja und nein.

### Kann

- **K10** Endstand am 30.04. nach beiden Buchungen angeben: 17.887,10 €. Er ist die Selbstkontrolle zu Schritt 4.
- **K11** 40.000,00 € sind in `Saitgig.md` der gesamte Personalaufwand im Monat. „Löhne, Gehälter und Abgaben“ schreiben (auch in 7.1).
- **K12** „Kreditlinie“, „Inanspruchnahme“, „Tilgung“ als Wortspeicher mit je drei Wörtern Erklärung zum Beschriften geben.

### Bauvorgabe: 2 Seiten Erarbeitung, 1 Seite Übung

| Seite | Inhalt |
|---|---|
| E 1 | Fall (4 Zeilen), Raster mit Anfang, Beschriftung, Frage nach dem verfügbaren Betrag |
| E 2 | Werkzeugkarte (3 Zeilen), vier Stimmen, Rechnung mit 100,00 €, Merkmale, Kontoauszug mit zwei Buchungen, Dispo als Kasten (4 Zeilen, eine Rechnung) |
| Ü | Bankansicht auswerten; Linie überschritten (K2); Kontoauszug buchen; Aussage beurteilen (Muster: „richtig, da …“); drei Verwendungen entscheiden |

Die Zusammenfassung teilt sich der Abschnitt mit `9.3.09-lieferantenkredit`. Für den Prototyp nur die halbe Seite bauen. Nicht verloren gehen darf: Treppenbild, 525/210/140/100, Merkmale, verfügbarer Betrag, zwei Buchungen, Unterschied zum Dispo.

## Schwerpunkt Umfang

| | jetzt | Vorschlag |
|---|---:|---:|
| Erarbeitung | 32 | 23 |
| Übungen | 14 | 14 |
| Zusammenfassungen | 11 | 4 |
| **Gedruckt** | **57** | **41** |

**Erreichbar, ohne einen Lehrplaninhalt oder AP-Verweis zu streichen.** Die Übungen sind schon bei 14, aber falsch verteilt: Für den Effektivzins (AP-Schwerpunkt) ist eine Seite geplant, die vier genannten Formen passen dort nicht hinein.

| Abschnitt | E/Ü jetzt | E/Ü neu | spart | Kürzen oder streichen | Darf nicht verloren gehen |
|---|---|---|---:|---|---|
| 7.1 Regel | 3/1 | 2,5/1 | 0,5 | Bilanz aus Schritt 2 als erste Spalte „vorher“ in die Tabelle von Schritt 4; Übung I/F-Zuordnung | Geldlücke, Zeitstrahl, beide Ungleichungen |
| 7.2 Quote | 2/1 | 1,5/0,5 | 1 | Beträge der Belastungsprobe vorgeben; Branchenvergleich nur in der Übung; Zeitvergleich als eine Frage | 30 € gegen 40 € von 100 €, Kredit senkt die Quote (2023 NT 3.1 B) |
| 7.3 Eigenfinanzierung | 3/1 | 2/1 | 1 | Satz „von innen/von außen“; Vergleichstabelle auf drei Zeilen; Pro-und-Kontra-Sätze | Kosten in guten und schlechten Jahren, 51 % → 42,5 %, AP-Wörter (A4) |
| 7.4 Zinsen | 3/2 | 2/1,5 | 1,5 | K und t nur im Ergebniskasten mit einer Übung; Laufzeitende; Überschlag | Treppe Jahr–Tag, Zinstage, Formel für p (7.6 braucht sie) |
| 7.5 Darlehensarten | 4/1 | 2,5/1 | 1,5 | Plan Z als eine Zeile; Kreditwürdigkeit und Sicherheiten (nicht im Lehrplan, 0 AP); Übungsplan nur Abzahlung selbst, Annuität mit Lücken | Restschuld als Grundlage, Merkmalstabelle, Säulenbild |
| 7.6 Effektivzins | 4/1 | 3/2 | 0 | Auszahlungskurs und Laufzeit variieren (nicht in der AP) in die digitale Datei; Geldfluss nur für Flussperle | eigener Weg zur Formel, Brückenstein im AP-Schema, 15,00 € Kontogebühr |
| 7.7 Buchen | 2/2 | 1,5/1,5 | 1 | Festdarlehen im ersten und letzten Jahr; Geschäftsfall aus Buchung | T-Konto geht nicht auf, Tilgung ist kein Aufwand, 4200 KBKV |
| 7.8 Alternativen | 3/1 | 2/1 | 1 | zweiter Leasingfall Lieferwagen; Zinsvorteil nur als Ergebnis; Factoring auf eine Drittelseite; Lückentext | 96.000 gegen 90.800, Antrag vor Bestellung, Zuschuss (2024 HT 4.4) |
| 7.9 Kontokorrent | 3/1 | 2/1 | 1 | siehe oben | siehe oben |
| 7.10 Lieferantenkredit | 2/1 | 2/1,5 | –0,5 | nichts; zwei AP-Formen, Buchung und Fehlersuche brauchen den Platz | 20 statt 30 Tage, Nettoskonto, Gegenbeispiel |
| 7.11 Entscheidung | 3/2 | 2/2 | 1 | Bewertung mit +, o, – (B7); eine der drei Ereigniskarten | Ausschluss, Mehrkosten, Empfehlung mit zwei Zahlen, AP-Training |
| **Summe** | **32/14** | **23/14** | **9** | dazu 7 Seiten Zusammenfassungen = **16** | |

**Zusammenfassungen (spart 7 Seiten):** vier Bereiche, je eine Seite nach dem letzten Abschnitt.

| Bereich | Abschnitte | Muss auf die Seite |
|---|---|---|
| Kapital und Eigenfinanzierung | 7.1–7.3 | Bilanzbild mit beiden Ungleichungen, Fristensatz, Formel und Vorteile der Quote, Formen mit AP-Wörtern, Eigen- gegen Fremdfinanzierung |
| Bankkredit | 7.4–7.7 | Tageszinsformel, drei Säulenbilder mit Merkmalen, Effektivzins an einem Beispiel, Buchung von Auszahlung, Zinsen, Tilgung |
| Alternativen und Entscheidung | 7.8, 7.11 | drei Steckbriefe zu je drei Zeilen, Überblick „wofür, wie lange, welche Finanzierung“ |
| Kurzfristige Kredite | 7.9, 7.10 | beschriftetes Kontobild, Skontovergleich in drei Schritten, Entscheidungsregel |

„Bankkredit“ ist die engste Seite: Fehlerlisten und umgestellte Formeln gehören in die digitale Datei. 7.11 steht in der empfohlenen Folge nach 7.10. Die Seite „Alternativen und Entscheidung“ kommt deshalb ganz ans Ende.

**Zusammenlegen:** nötig ist es nicht. Reserve, falls der Bau länger wird: 7.1 und 7.2 zu einem Abschnitt mit derselben Bilanz und einem Einstieg (rund 1 Seite). Preis: die Quote ist dann nicht mehr allein wählbar. **Nicht** zusammenlegen: 7.9 mit 7.10 (Prototyp, zwei Denkschritte) und 7.6 mit 7.7 (dann rund 8 Seiten am Stück).

**Bedingung:** Halbe Seiten sparen nur, wenn die Teile ineinanderfließen. **Lernzeit:** 910 von 900 Minuten sind verplant. Nach der Kürzung neu schätzen und Puffer lassen.

## A Muss behoben werden

**A1 Umfang** wie oben: 57 Seiten bei einer Obergrenze von 41.

**A2 Helga Brandners Vertrag trägt die Aussagen nicht** (7.3, 7.11)
- Ohne Verlustbeteiligung und „unbefristet, kündbar“ gleicht ihre Einlage einem Darlehen. Trotzdem zählt das Konzept sie voll zum Eigenkapital (35,00 %). Der gesetzliche Normalfall ist eine Verlustbeteiligung bis zur Höhe der Einlage (§§ 231, 232 HGB). AK9 nennt den Verlust der Einlage als Risiko.
- Folge in 7.11, Schritt 1: Wer genau liest, schließt auch Helga aus, weil kündbares Geld nicht sicher fünf Jahre bleibt. Die Lösung kennt nur die Überziehung.
- Vorschlag: Karte „beteiligt an Gewinn und Verlust mit 8 %, frühestens nach 10 Jahren kündbar“. Zeile „Verlust“ in 7.3 mit Zahl: bei 20.000,00 € Verlust trägt Helga 1.600,00 €, die Bank will trotzdem 3.600,00 €. Das zeigt den Unterschied stärker als 0 €. 35,00 % bleibt dann vertretbar. Ein Satz: „In der Schule zählt die stille Beteiligung zur Eigenfinanzierung.“

**A3 Zwei verschiedene Fehler, dasselbe Ergebnis** (7.6, Übung „drei fehlerhafte Lösungen“)
- „Zinsen vom Auszahlungsbetrag“ ergibt bei Brückenstein (16.236,00 + 800,00) · 100 : 79.200,00 : 5 = **4,30 %**. „Kreditbetrag im Nenner“ ergibt ebenfalls **4,30 %**. Allein lassen sich die Fehler am Ergebnis nicht unterscheiden, und beide liegen nahe an 4,34 %.
- Vorschlag: Flussperle nehmen (richtig 4,64 %): Zinsen vom Auszahlungsbetrag **4,52 %**, Disagio vergessen **4,02 %**, Kreditbetrag im Nenner **4,50 %**.

**A4 AP-Wörter fehlen** (7.3, 7.5)
- „Thesaurierung“ und „Selbstfinanzierung“ stehen im ganzen Konzept nicht. 2025 NT 4.1 III hat „Thesaurierung“ als Antwort, 2023 NT 7.3 fragt nach „Selbstfinanzierung“ und löst mit „Gewinnthesaurierung“. Beide Aufgaben sind so nicht sicher lösbar.
- Vorschlag: Karte 1 heißt „Gewinn im Unternehmen lassen = Selbstfinanzierung (Thesaurierung)“, Karte 2 „Privateinlage = Einlagenfinanzierung“. Eine Übung mit diesen Wörtern.

**A5 AP-Verweis ohne Voraussetzung** (7.5)
- 2025 NT 4.1 braucht Privateinlage und Thesaurierung aus 7.3. 7.5 hat aber keine Voraussetzung. Wer es einzeln wählt, steht vor einer unlösbaren Aufgabe. In den Folgen „empfohlen“ und „Lehrplan“ steht 7.3 davor, dort besteht das Problem nicht.
- Vorschlag: Verweis nach 7.11 verschieben oder nur anzeigen, wenn `9.3.03-eigenfinanzierung` gewählt ist.

**A6 Leasing: Laufzeit und Ereigniskarte** (7.8, 7.11)
- 60 Monate sind genau die ganze Nutzungsdauer. Das ist die einzige Unstimmigkeit, die ich zur Laufzeit von 5 Jahren gefunden habe. Zahlen aus der Fassung mit 8 Jahren stehen nirgends mehr. Nach den Leasingregeln der Finanzverwaltung wird das Gut bei einer Grundmietzeit über 90 % der Nutzungsdauer in der Regel dem Leasingnehmer zugerechnet. Dann stimmt „Quote bleibt 30,00 %“ nicht. (Grenzwerte aus Sekundärquellen, Erlass vom 19.04.1971 nicht im Original gelesen.)
- Karte „In drei Jahren kommt eine bessere Fräse“: Erwartet wird wohl „dann Leasing“. Ein Vertrag über 60 Monate hilft da nicht.
- Vorschlag: **48 Monate zu 2.000,00 €** = 96.000,00 €. Alle Summen und Differenzen (5.200,00 und 16.000,00 €) bleiben. Dazu: „Danach geht die Fräse zurück.“ Auf die Karte: „Tausch gegen ein neues Modell nach 36 Monaten möglich.“

**A7 Factoring: Die Frage hat die naheliegende Antwort nicht** (7.8 c)
- „Wofür zahlt Jakob den Aufpreis?“ Die meisten werden „Risiko“ sagen. Das Konzept verlegt es nach LB 05 und lässt nur die Verwaltung gelten. Die Lösung würde eine richtige Antwort nicht bestätigen.
- Vorschlag: Frage ersetzen durch „Wann hat Jakob das Geld, wie viel kostet das?“. In der Lösung ein Satz: „Oft übernimmt der Factor auch das Ausfallrisiko.“ Den Vergleich mit 1.071,00 € streichen. LB 05 nutzt denselben Fall mit denselben Beträgen (stimmig).

## B Sollte behoben werden

**B1 Liquidität ohne Umsatzsteuer** (7.1, Schritt 1). Gerade hier zählt der Geldabfluss: Jakob überweist 95.200,00 € brutto, die Vorsteuer kommt erst später zurück. Dann bleiben 13.800,00 statt 29.000,00 €. Vorschlag: im Fallkasten „Die Umsatzsteuer lassen wir weg, sie würde die Lücke vorübergehend noch vergrößern“.

**B2 Gesichert wird nur die Bilanzform der Goldenen Finanzierungsregel** (7.1, Schritt 5). Aus den Bilanzen folgen die Ungleichungen. Die AP-Lösung 2023 NT 3.2.2 verlangt den Fristensatz: Nutzungsdauer 7 Jahre, also Kredit über 7 Jahre. Vorschlag: Der Ergebniskasten nennt zuerst „Geld muss so lange bleiben, wie es gebunden ist“ mit der Fräse als Beispiel, dann die Ungleichungen.

**B3 Schritt 4 verrät den Nenner** (7.6). „Kosten je 100 € **ausgezahltem** Geld“ ist die entscheidende Einsicht. Vorschlag: „Für welches Geld zahlst du diese Kosten eigentlich? Berechne sie für je 100 €.“ Wer 80.000 nimmt, erhält zweimal 22,50 € und merkt am Widerspruch zu Schritt 3, dass etwas fehlt. Die jetzige Formulierung wird zur Hilfe. Auch das Inhaltsverzeichnis muss den neutralen Titel tragen, sonst steht „Effektiver Zinssatz“ schon dort.

**B4 In 7.7 laufen zwei Kredite durcheinander.** Schritt 1 ist ein Kredit mit 1 % Disagio und Tilgung am Ende, Schritt 4 ein Abzahlungsdarlehen zu 4,5 % ohne Disagio. Die Zusammenfassung zeigt „den Zeitstrahl des Kredits“. Vorschlag: durchgehend ein Abzahlungsdarlehen über 80.000,00 €, 4,5 %, 1 % Disagio. Auszahlung 79.200,00 €, erste Rate 19.600,00 €. Alle Beträge bleiben.

**B5 Voraussetzungen zu streng.** 7.7 braucht vom Effektivzins nur das Disagio, zieht aber 7.6 und damit 7.4 nach sich. 7.3 braucht die Quote nur für 2023 NT 3.1 B. 7.8 braucht aus 7.5 nur das Ergebnis 10.800,00 €. Vorschlag: jeweils „hilfreich“, dazu ein Satz im Fallkasten. Nötig bleiben: 7.6 → 7.4, 7.7 → 7.5, 7.10 → 7.4 und 7.9. Der AP-Verweis 2023 NT 3.1 hängt an der Quote.

**B6 4200 KBKV ohne Aufgabe** (7.7, Schritt 5). Ausdrücklicher Lehrplaninhalt, geplant ist nur ein Satz. Vorschlag: eine Position im Kontoauszug als Kredit mit 9 Monaten Laufzeit. AK9 bucht an dieser Stelle ebenfalls auf 4200.

**B7 7.11 ist nur teilweise selbst prüfbar.** Bei fünf Kriterien mal vier Möglichkeiten mit +, o, – sind viele Felder strittig, die Lösung müsste zwanzig Begründungen liefern. Vorschlag: statt der Bewertung drei Entscheidungsfragen mit Zahl: Was kostet es in fünf Jahren? Was, wenn der Gewinn auf 20.000,00 € fällt? Wem gehört die Fräse? Außerdem fehlt der Hinweis, dass die Mehrkosten nicht ganz vergleichbar sind: Das Darlehen ist nach fünf Jahren getilgt, Helgas Einlage und Gewinnanteil laufen weiter.
- Die Karte zum Gewinneinbruch muss die Dauer nennen. Bei 20.000,00 € in allen fünf Jahren kostet Helga 8.000,00 € und wird günstiger als das Darlehen, bei nur einem schlechten Jahr nicht.

**B8 Mehrdeutige Zuordnungen** (7.5 „Darlehensart zu drei Situationen“, 7.8 „sechs Situationen“). Ohne Signalwort passen oft zwei Antworten. Vorschlag: je Situation genau ein Merkmal, z. B. „jedes Jahr derselbe Betrag“, „anfangs wenig zahlen, in fünf Jahren wird eine Lebensversicherung frei“, „insgesamt möglichst wenig Zinsen“.

**B9 Zu oft Fehlersuche.** Sie kommt in 7.2, 7.4, 7.5, 7.6, 7.7 und 7.10 vor, dazu „Aussagen berichtigen“ in 7.1 und 7.2. Vorschlag: behalten in 7.6, 7.7 und 7.10, wo die AP-Fehler liegen. In 7.2 rückwärts rechnen (wie viel Eigenkapital für 38 %?), in 7.4 Zinstage am Kalenderstreifen, in 7.5 Säulenbild ergänzen.

**B10 AP-Hinweise in 7.11 unvollständig.** 2025 NT 4 enthält mit 4.2 die Buchung einer Steuerberaterrechnung (6770 RBK, Jgst. 8). Für die beiden anderen Prüfungen ist Fremdstoff vermerkt, hier nicht. Bei 2023 NT 3.2 vor dem Druck im Original-PDF prüfen, ob die Notizen mit den Angeboten lesbar sind.

**B11 Alte Regeln im Text.** „Hilfe … hinten im Heft“, Seiten einschließlich Lösungen (Abschnitt 1 und 7) und elf Zusammenfassungen widersprechen `CLAUDE.md`. Hilfen und Lösungen sind eine eigene digitale Datei. Dort ist Platz für die gestrichenen Übungen und für vollständige Tilgungspläne.

## C Kann

- **C1** 7.5: Unter „Fertig oder selbst?“ stehen drei Übungspläne, unter „Übungen“ zwei. Vereinheitlichen.
- **C2** 7.6: Mit Disagio kommen weniger als 80.000,00 € an, die Fräse ist damit nicht ganz bezahlt. In Schritt 3 aussprechen: „Bei Flussperle fehlen 2.400,00 €, die muss Jakob selbst drauflegen.“ Das begründet auch, warum „gleich teuer“ nicht „gleich gut“ ist.
- **C3** 7.10: „Rund 54 %“ rechnet mit dem Bruttoskonto. Mit dem Nettoskonto sind es rund 47 %. „Etwa 50 %“ schreiben oder in der Lösung erklären, sonst wirkt es wie ein Widerspruch zu Schritt 2.
- **C4** 7.4: LB 04 wünscht `9.3.04-zinsrechnung` nur als „hilfreich“. Den Satz unter „Entscheidungen in Kürze“ anpassen.
- **C5** 7.2: „Von 100 € gehören dem Inhaber“ passt nicht zur Moosrain GmbH. „… sind eigenes Geld“.

## Ohne Befund

- **Lehrplan:** Alle vier Kompetenzerwartungen und neun Inhalte kommen im Bauplan vor. Dünn ist nur 4200 KBKV (B6).
- **AP-Verweise:** Alle genannten Aufgaben gibt es, Inhalt und Ergebnisse stimmen mit den Lösungsvorschlägen überein. 2025 HT 1.3.1 ist richtig ergänzt. Eine fehlende Finanzierungsaufgabe habe ich nicht gefunden. 6750 KGV in 2023 HT 2.3 und 2025 HT 2.2 betrifft Depotgebühren (LB 04).
- **Zahlen und Buchungen:** Alle übrigen Beträge, Pläne, Zinssätze und Bilanzwerte stimmen. Konten und Kürzel entsprechen dem Kontenplan, die Rechenwege der AP.
- **Junge Aktien:** richtig vereinfacht, passt zum Kurs in LB 04.
- **Jahreszahl:** Kein Ergebnis hängt von `{{GJ}}` ab.
- **Urheberrecht:** Keine Übernahme aus AK9 gefunden. 3 % Skonto bei 10 und 30 Tagen stehen auch dort, sind aber übliche Bedingungen mit anderen Beträgen. Das Schulbuch Conto habe ich nicht verglichen.
