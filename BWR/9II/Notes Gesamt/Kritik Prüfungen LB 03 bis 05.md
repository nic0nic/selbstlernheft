# Kritik: Prüfungen LB 03 bis 05

Ines, Fachprüferin, 25.12.2026. Geprüft: `9.3.12-pruefung`, `9.4.8-pruefung`, `9.5.7-pruefung` mit `bereich-pruefung.md` und den Einträgen in `bereiche.json` (Arbeitsstand, noch nicht committet). Nichts geändert. Pfade ab `BWR/9II/`. „Angabe“ ist `uebungen.md`, „Lösung“ ist `uebungen-hilfen-loesungen.md`.

**Urteil:** Alle Zahlen, Buchungssätze und Punkte stimmen. Aufbau, Operatoren und Anspruch passen zur AP. **0 Fehler, 8 Sollte, 8 Kleinigkeiten.** Die meisten Punkte betreffen richtige Antworten, die die Lösung nicht anerkennt.

## Fehler

Keine gefunden.

## Sollte

**S1. 4.8.3: Auch „Schwellenpreis“ ist vertretbar, die Lösung wertet es als falsch**

Angabe:
> Zum Start kostete die Gitarre im Laden 499,00 €, nach einem Jahr 449,00 € und heute 399,00 €.

Alle drei Preise liegen knapp unter einer runden Zahl. Der Lehrplan 8 nennt Schwellenpreis als eigene Preisstrategie. Wer so antwortet und begründet, hat etwas Richtiges gesehen, bekommt aber 0 Punkte.

Neu in der Angabe:
> Zum Start kostete die Gitarre im Laden 520,00 €, nach einem Jahr 460,00 € und heute 410,00 €.

Neu in der Lösung, statt des typischen Fehlers „Schwellenpreis“:
> **Typischer Fehler:** „Hochpreisstrategie“ geschrieben. Dabei bliebe der Preis dauerhaft hoch.

**S2. 4.8.7: Die Lösung zur Liquidität widerspricht dem Heft**

Lösung:
> **Liquidität:** eher gering, weil 60 % als Festgeld fest angelegt sind. Nur das Tagesgeld (15 %) ist sofort verfügbar.

In 4.1.2 lernt der Schüler: Aktien sind bei „Geld zurück“ gut, man kann sie schnell verkaufen. Danach sind 40 % schnell verfügbar. Auch bei der Rendite passt nicht nur „mittel“: Tagesgeld ist in 4.1.2 „schlecht“.

Neu:
> **Liquidität:** eher gering, weil 60 % als Festgeld fest angelegt sind. Schnell verfügbar sind nur Tagesgeld und Aktien, zusammen 40 %.

Dazu nach der Liste:
> Auch richtig: „mittlere Liquidität, weil 40 % schnell verfügbar sind“ und „eher geringe Rendite, weil 75 % nur wenig Zinsen bringen“. Entscheidend ist, dass die Begründung zum Diagramm passt.

**S3. 5.7.17: Die Vorjahresspalte macht die Aufgabe fachlich mehrdeutig**

Angabe: Spalte `{{GJ-1}}` mit 124.950,00 € und Ausfallrisiko 1 %. Daraus folgt eine Pauschalwertberichtigung von 1.050,00 € im Vorjahr. Steht sie noch auf `3680 PWB`, bucht man am 31.12. nur den Unterschied, 1.674,00 – 1.050,00 = 624,00 €. Das Heft behandelt diesen Fall nicht, auch die AP fragt ihn nicht. Wer mitdenkt, wird hier verunsichert.

Neu in der Angabe:

> | Angaben zum 31.12.{{GJ}} | |
> |---|---|
> | Bestand 2400 FO | 132.804,00 € |
> | Bestand 2470 ZWFO | 14.399,00 € |
> | Ausfallrisiko der einwandfreien Forderungen | 1,5 % |

In der Lösung entfällt „die Spalte des Vorjahres benutzt“. Der Bestand auf `2470 ZWFO` bleibt als überflüssige Angabe.

**S4. 5.7.1 ist zu nah an AP 2023 HT 1.1**

Beide Male ist es die erste Teilaufgabe zur eigenen Ausgangsrechnung mit drei Aussagen, von denen eine falsch ist. Aussage A ist fast wörtlich gleich, Aussage C fragt dort wie hier nach dem Eigentum nach der Lieferung. B ist eigenständig. Das Repo ist öffentlich.

Alt:
> **A** Saitgig trägt die Kosten der Lieferung.\
> **C** Mit der Lieferung gehören die Instrumente noch nicht Zwiesler.

Neu:
> **A** Zwiesler muss für den Transport nach Straubing nichts extra bezahlen.\
> **C** Solange Zwiesler nicht alles bezahlt hat, gehören die Instrumente weiter Saitgig.

Die Lösung passt weiterhin.

**S5. 3.12.5: Der naheliegende zweite Rechenweg fehlt**

Viele rechnen den neuen Kontostand aus. Die Lösung vergibt einen Punkt nur für „noch frei: 17.700,00 €“.

Ergänzen nach der Rechnung:
> **Auch richtig:** neuer Kontostand –52.300,00 – 15.467,62 = –67.767,62 €. Das Minus ist kleiner als 70.000,00 €, die Kreditlinie reicht. Das gibt ebenfalls 2 Punkte.

**S6. 5.7.10: Zwei Buchungssätze sind auch richtig**

Die Angabe verlangt den „Buchungssatz zur Gutschrift und zum Ausfall der Forderung“. Wer Zahlung und Ausfall getrennt bucht, bucht richtig, findet sich in der Lösung aber nicht wieder.

Ergänzen nach dem Buchungssatz:
> **Auch richtig (4 P):** zwei Buchungssätze, `2800 BK` an `2470 ZWFO` 4.426,80 € und `6950 ABFO` 8.680,00 €, `4800 UST` 1.649,20 € an `2470 ZWFO` 10.329,20 €.

**S7. 3.12.20 und 4.8.22: „Diskutiere“ ist bis dahin nicht erklärt**

In LB 01 bis 04 kommt der Operator sonst nicht vor. Was er verlangt, steht erst im Merkkasten zu 5.5. Der Punkt für den Schluss geht so leicht verloren.

Ergänzen in `LB 03/Heft/bereich-pruefung.md` und `LB 04/Heft/bereich-pruefung.md`:
> - **„Diskutiere“** heißt: ein Argument dafür, eines dagegen und am Ende ein Schluss.

In LB 04 besser: „ein Argument für jede Seite und am Ende ein Schluss“.

**S8. Kopfkasten in allen drei Prüfungen: 60 Minuten sind strenger als in der AP**

> **60 Minuten, 60 Punkte.** Aufbau, Fragen und Schwierigkeit sind wie in der Abschlussprüfung.

In der AP gibt es für 110 Punkte 120 Minuten, umgerechnet 65 Minuten für 60 Punkte. Dazu kommen hier viele Belege zum Lesen und Stoff aus drei Schuljahren. Machbar sind 60 Minuten nur für sichere Schüler. Am engsten ist LB 03 mit 20 Teilaufgaben und 26 Rechenpunkten. Inhaltlich muss nichts gekürzt werden.

Neu:
> **60 Punkte, 65 Minuten.** Das ist das Tempo der Abschlussprüfung. Wirst du nicht fertig, zieh nach 65 Minuten einen Strich und rechne in Ruhe weiter.

## Klein

**K1. 3.12.14 hilft bei 3.12.11, 4.8.21 bei 4.8.16.** Das T-Konto `7510 ZAW` mit Gegenkonto `4250 LBKV` zeigt, wohin das Disagio gehört. Das ist einer der drei Punkte in 3.12.11. Der Buchungssatz in 4.8.21 zeigt den Aufbau eines Aktienverkaufs, dort allerdings mit Gewinn statt Verlust. In 3.12.14 geht es ohne Hinweis:

```tkonto
titel: 4250 LBKV
soll: 1) 2800 BK | 6.000,00
haben: 2) 2800 BK | 25.000,00
```

Lösung dazu: „1) Saitgig tilgt ein Darlehen, 6.000,00 € gehen vom Bankkonto ab. 2) Die Bank zahlt ein Darlehen über 25.000,00 € ohne Disagio aus.“ Vorwissen-Satz und typischer Fehler dort anpassen. 4.8.21 kann bleiben.

**K2. 3.12.17: Ersatzwert fehlt.** Die Aufgabe braucht das Eigenkapital aus 3.12.15, die 33 % aus 3.12.16 helfen nicht direkt. Der Weg über das Umlaufvermögen steht nur in der Lösung. Ergänzen in 3.12.17:
> Hast du in 3.12.15 kein Ergebnis, rechne mit 356.400,00 € Eigenkapital.

In der Lösung dann: 356.400,00 + 540.000,00 = 896.400,00 €, die Regel ist auch damit eingehalten.

**K3. 3.12.6: Der Zeitpunkt „heute“ ist offen.** Die 30 Tage stimmen nur, wenn heute der letzte Skontotag ist. Alt: „Die Rechnung kann heute mit Skonto bezahlt werden.“ Neu: „Heute ist der letzte Tag, an dem Saitgig Skonto abziehen darf.“

**K4. 4.8.10: Operator und kürzerer Weg.** „Begründe rechnerisch, ob“ passt nicht zusammen. Neu: „Überprüfe rechnerisch, ob Jakob …“. In der Lösung ergänzen: „Auch richtig: 9 – 1,8 = 7,2 % Unterschied, 7.200,00 · 7,2 · 100 : (100 · 360) = 144,00 € Vorteil (3 P).“

**K5. 4.8.22 passt nicht zu 4.8.10.** In Aufgabe 2 ist das Konto um 20.000,00 € überzogen, Tilgen lohnt sich. In Aufgabe 4 hat Saitgig 9.000,00 € „übrig“. Die beste Antwort wäre dann: Kredit tilgen. Neu: „Angenommen, das Geschäftskonto ist wieder im Plus und Saitgig hat 9.000,00 € übrig.“

**K6. 5.7.10: Nummer des Kontoauszugs.** Nr. 57 vom 10.12. passt nicht zu den Heften (Nr. 49 am 14.11., Nr. 53 am 18.12.). Neu: `nr: 52`.

**K7. 4.8.21: Wofür es die Punkte gibt.** Unklar ist, ob die Beträge verlangt sind. Ergänzen:
> 1 Punkt für den Verkauf von Aktien, 1 Punkt für den Kursgewinn. Die Beträge müssen nicht dastehen.

**K8. Auswertungstabellen: „8. Klasse“ hilft allein zu Hause wenig.** Zum Einkauf, zum Marketing und zur Verkaufskalkulation gibt es im Heft keinen Abschnitt zum Wiederholen. Ergänzen unter jeder Tabelle:
> Bei Themen aus der 7. und 8. Klasse liest du zuerst die Sätze „Vorwissen“ in den Lösungen und danach in deinem Heft oder Buch von damals.

## Antworten auf die sechs Fragen

1. **Selbst gelöst:** Alle 61 Teilaufgaben zuerst nur aus der Angabe gelöst. Jedes Zahlenergebnis und jeder Buchungssatz stimmt mit der Lösung überein. Abweichungen gibt es nur bei S1 bis S3 und K3.
2. **Nachgerechnet:** 95 Werte per Skript, darunter die falschen Ergebnisse unter „Typische Fehler“, Tage, Zwischensummen und beide Seiten der Bilanz. Punkte: dreimal 60, je Aufgabe und Teilaufgabe gleich in Angabe und Lösung. Alle drei Diagramme (in LB 04, direkt in der Angabe) mit ihren Koordinaten geprüft. In `Ressources/` liegt für die Prüfungen keine eigene Grafik.
3. **Fachlich:** Konten, Kürzel, Seiten und Soll gleich Haben in Ordnung. Die Vorwissen-Sätze stimmen. Fehlende richtige Antworten: S1, S2, S5, S6, K4.
4. **Stoff:** Nichts aus Jgst. 10 oder späteren Lernbereichen. Alles Vorwissen steht in den Lehrplänen 7 und 8 II oder in früheren Lernbereichen. Einzige Lücke ist der Operator „Diskutiere“ (S7).
5. **Anspruch:** Vergleichbar mit der AP. Belege, überflüssige Angaben und Verknüpfungen sind gut getroffen. Zeit: S8. Verratene Lösungen: K1.
6. **Nähe zur AP:** Wortfolgen aus sechs Wörtern mit allen sechs Prüfungen verglichen. Treffer nur in 5.7.1: Aussage A (S4), die übliche Formel zum Eigentumsvorbehalt und die Standardformulierung mit dem Kennbuchstaben. Die beiden letzten sind unbedenklich. In LB 03 und LB 04 gibt es keinen Treffer.

Zahlen aus den Heften: Zwei Beträge wiederholen sich ohne Folgen, 2.424,00 € (4.8.11 und 4.7) und 285,60 € (3.12.1 und 3.9). Sie verraten nichts. Sonst kommen nur Stammdaten und runde Beträge doppelt vor.

## Nicht geprüft

Layout, Seitenumbruch und gebaute Fassung (die Prüfungen sind noch nicht gebaut). Die Zeit ist geschätzt, nicht mit Schülern erprobt. Die Ersatztexte sind nicht gesetzt.

## Umgesetzt (Jonas, 25.12.2026)

Alle 16 Punkte sind eingearbeitet, S1, S2, S5 bis S8 und K2 bis K6 wie vorgeschlagen. Abweichungen:

- **S3:** Vorjahresspalte weg. Die Tabelle nennt statt der Konten nur „einwandfreie“ und „zweifelhafte Forderungen“, weil `2470 ZWFO` die Lösung von 5.7.7 verriet.
- **S4:** 5.7.1 hat drei neue Aussagen (Zahlung am 20. Februar, Rabatt und Umsatzsteuer, Rabatt und Zahlungsfrist). Falsch ist jetzt C. Der Eigentumsvorbehalt steht nicht mehr auf der Rechnung.
- **K1:** Auch der Vorschlag mit `4250 LBKV` hätte 3.12.11 noch verraten. 3.12.14 zeigt jetzt `2800 BK` mit Rückzahlung eines kurzfristigen Darlehens und Kontoführungsgebühr. 4.8.21 ist eine Rechnung zum Goldpreis (5,26 %). In 5.7.12 geht es um eine unerwartete Zahlung (`5495 EFO`), weil das T-Konto die Korrektur aus 5.7.10 zeigte, die Zahllast in 5.7.13 beträgt nun 10.996,00 €. Die Rechnung in 3.12.3 gehört zu einem anderen Kauf (220 Bretter), sie enthielt Zwischenwerte aus 3.12.1.
- **K7:** entfällt, weil 4.8.21 ersetzt ist.
- **K8:** Die Tabellen nennen den passenden Kasten „Kurz erinnert“ oder den Fachbegriff zum Nachschlagen.

Danach: dreimal 60 Punkte (Skript), neue Zahlen nachgerechnet, alle drei gebaut und angesehen.

## Nachprüfung

Ines, 25.12.2026, nach Jonas' Überarbeitung. Geprüft: 3.12.3, 3.12.6, 3.12.14, 3.12.17, 4.8.3, 4.8.7, 4.8.10, 4.8.21, 4.8.22, 5.7.1, 5.7.10, 5.7.12, 5.7.13, 5.7.17 mit Material, Lösung und den drei Kopfkästen.

**Urteil:** In Ordnung. 0 Fehler, 0 Sollte, 2 Kleinigkeiten. An den Prüfungen habe ich nichts geändert, weil es keinen eindeutigen Fehler gab.

- **Selbst gelöst, dann verglichen:** alle Ergebnisse und Buchungssätze stimmen überein.
- **Nachgerechnet:** 3.12.3 (6.732,00 / 1.307,20 / 8.187,20 €), 3.12.17 mit Ersatzwert (896.400,00 €), 4.8.10 (144,00 €), 4.8.21 (5,26 %, falsch 5 %), 5.7.10 (beide Wege 14.756,00 €), 5.7.12 (6.400,00 / 7.616,00 €), 5.7.13 (10.996,00 €, falsch 9.780,00 €), 5.7.17 (1.674,00 €).
- **Punkte:** weiter dreimal 60, je Aufgabe und Teilaufgabe gleich in Angabe und Lösung.
- **Verraten:** nichts Wesentliches mehr. Das T-Konto in 3.12.14 zeigt kein Disagio, der Buchungssatz in 4.8.21 ist weg, das UST-Konto in Aufgabe 3 hilft bei 5.7.10 nicht mehr.
- **Nähe zur AP:** keine gemeinsame Folge aus sechs Wörtern mehr, auch nicht in 5.7.1.

**N1 (klein), Lösung 3.12.14.** `6750 KGV` gilt für jede Bankgebühr, die Lösung nennt nur die Kontoführung. Ersatz für den Satz nach den beiden Einträgen:
> Statt „zahlt zurück“ kannst du auch „tilgt“ schreiben. Bei Eintrag 2 zählt jede Gebühr der Bank.

**N2 (klein), Kopfkasten LB 03.** T-Konto (3.12.14) und Bilanz (3.12.15) stammen laut Lösung aus der 7. Klasse, unter „Das kommt vor“ steht sie nicht. Neu:
> **Das kommt vor:** Kredite, Skonto und Bilanz, aus der 7. Klasse T-Konten, aus der 8. Klasse der Einkauf von Werkstoffen, aus der 9. Klasse Privateinlage (Lernbereich 1) und Abschreibung (Lernbereich 2).

Nicht geprüft: Layout und gebaute Fassung.
