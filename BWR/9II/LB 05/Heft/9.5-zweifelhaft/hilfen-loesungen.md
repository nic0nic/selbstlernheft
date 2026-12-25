# Hilfen

### Hilfe 5.2.1 Kommt das Geld noch?

- Stell dir vor, der Kunde schuldet dir das Geld. Was in der Akte beruhigt dich, was macht dir Sorgen?
- Vergleiche B und C genau: Wie oft wurde gemahnt? Was antwortet der Kunde?
- Bei „fraglich“ gibt es noch Hoffnung, bei „kommt sicher nicht mehr“ keine.

### Hilfe 5.2.2 Zweifelhafte Forderungen ziehen um

- Suche im Merkkasten die Zeile „zweifelhaft“. Welche Akten passen dazu?
- Jede Forderung, die umzieht, steht einmal als Abgang und einmal als Zugang da.
- Der Zugang im Soll kommt im Buchungssatz zuerst.

### Hilfe 5.2.4 Wer zuerst kommt …

- a) Vergleiche die Forderung des Großhandels mit dem, was Wiesgruber noch besitzt.
- b) Wie viel schuldet Wiesgruber Saitgig? Darf ein Gläubiger mehr bekommen, als ihm zusteht?

### Hilfe 5.2.5 Was bekommt Saitgig?

- b) Alle Schulden zusammen sind 100 %. Frage dich: Von je 100 € Schulden bezahlt Wiesgruber wie viele Euro?
- c) Den Prozentsatz aus b) wendest du auf die Forderung von Saitgig an.

### Hilfe 5.2.6 Drei Betriebe, drei Wege

- Beginne immer oben. Die erste Frage ist: Reicht das Vermögen für die Kosten?
- Erst danach fragst du: Arbeitet der Betrieb weiter oder wird er aufgelöst?
- Für b) liest du ab, in welchem Feld der Weg unten endet.

### Hilfe 5.2.7 Wen trifft die Insolvenz?

- Frage bei jeder Zeile: Wer merkt das zuerst? Wer arbeitet im Betrieb, wem gehört er, wer hat Ware geliefert?

# Lösungen

### Lösung 5.2.1 Kommt das Geld noch?

> [!LÖSUNG|zusammen]
> | Akte | Einschätzung | Daran erkennt man es |
> |---|---|---|
> | A Notenschlüssel | [[kommt wohl]] | [[noch nicht fällig, zahlt immer pünktlich]] |
> | B Dreiklinger | [[kommt wohl]] | [[erst einmal gemahnt, kündigt die Zahlung an, hat bisher immer bezahlt]] |
> | C Wiesgruber | [[fraglich]] | [[zweimal gemahnt, bittet um Aufschub]] |
> | D Ottenhofer | [[fraglich]] | [[hat einen Insolvenzantrag gestellt]] |
> | E alter Fall | [[kommt sicher nicht mehr]] | [[Verfahren beendet, kein Geld übrig]] |

**Typischer Fehler:** D schon als verloren eingeschätzt. Am 15. Juni gibt es nur den Antrag. Ob noch Geld kommt, weiß niemand.

### Lösung 5.2.2 Zweifelhafte Forderungen ziehen um

Zweifelhaft sind Wiesgruber (11.900,00 €) und Ottenhofer (9.520,00 €). Notenschlüssel und Dreiklinger bleiben auf `2400 FO`.

**a)**

```tkonto
titel: 2400 FO
soll: A bis D | 53.786,35
haben: ?2470 ZWFO | ?11.900,00
haben: ?2470 ZWFO | ?9.520,00
---
titel: 2470 ZWFO
soll: ?2400 FO | ?11.900,00
soll: ?2400 FO | ?9.520,00
```

**b)** Zuerst Wiesgruber, dann Ottenhofer:

```buchung luecke
2470 ZWFO | 11.900,00
an 2400 FO | 11.900,00
---
2470 ZWFO | 9.520,00
an 2400 FO | 9.520,00
```

**c)** 53.786,35 – 11.900,00 – 9.520,00 = [[32.366,35]] €

Auf `2470 ZWFO` stehen 11.900,00 + 9.520,00 = 21.420,00 €. Auf dieses Geld sollte sich Jakob nicht verlassen.

**Typischer Fehler:** Dreiklinger auch umgebucht. Eine einzelne Mahnung reicht dafür nicht.

### Lösung 5.2.3 Warum der ganze Betrag?

[[Nein, Wiesgruber schuldet weiter 11.900,00 €. Es ist noch nichts verloren. Deshalb wechselt die ganze Forderung nur das Konto, und die Umsatzsteuer bleibt, wie sie ist.]]

**Das muss drinstehen:** Er schuldet noch alles, der Verlust steht nicht fest.

### Lösung 5.2.4 Wer zuerst kommt …

Wiesgruber besitzt noch 110.000,00 €. Dem Großhandel schuldet er 110.000,00 €, Saitgig 11.900,00 €.

**a)** 110.000,00 – 110.000,00 = [[0,00]] €

**b)** Gerecht ist: [[Alle bekommen den gleichen Anteil von dem, was Wiesgruber ihnen schuldet.]]

- „Alle gleich viel“ passt nicht: Saitgig bekäme 22.000,00 €, also mehr als die 11.900,00 €, die Wiesgruber schuldet. Der Großhandel bekäme nur ein Fünftel seiner Forderung.
- „Die kleinsten zuerst“ passt nicht: Saitgig bekäme alles, der Großhandel gar nichts. Das Geld ist schon bei der Vermieterin zu Ende.

### Lösung 5.2.5 Was bekommt Saitgig?

Vermögen 110.000,00 €, Kosten des Verfahrens 14.000,00 €, alle Schulden 240.000,00 €, Forderung von Saitgig 11.900,00 €.

**a)** 110.000,00 – 14.000,00 = [[96.000,00]] €

**b)** \frac{96.000,00 · 100 %}{240.000,00} = [[40]] %

**c)** 11.900,00 · 40 : 100 = [[4.760,00]] €

Von je 100 € Schulden werden also 40 € bezahlt.

**Typische Fehler:**

- die Kosten des Verfahrens vergessen
- umgekehrt geteilt (240.000,00 : 96.000,00). Eine Quote über 100 % kann es nicht geben.

### Lösung 5.2.6 Drei Betriebe, drei Wege

Betrieb A besitzt 3.000,00 €, das Verfahren würde 8.000,00 € kosten. Betrieb B macht mit den übrigen Filialen weiter. Betrieb C verkauft Lager und Maschinen.

**a)**

![Ablauf mit den Wegen der drei Betriebe: A zur Abweisung, B zur Sanierung, C zur Liquidation|100%](../../Ressources/insolvenz-ablauf.svg)

**b)** A: [[nein]]. Mangels Masse abgewiesen, es gibt nichts zu verteilen.\
B: [[ja]]. Auch bei einer Sanierung bekommen die Gläubiger eine Quote.\
C: [[ja]]. Die Quote kommt aus dem Verkauf.

**Typischer Fehler:** Liquidation und „mangels Masse“ verwechselt. Bei der Liquidation ist genug für die Kosten da.

### Lösung 5.2.7 Wen trifft die Insolvenz?

**U** Unternehmer, der insolvent ist:

- [[keine Entscheidung mehr über das eigene Vermögen, dafür ist jetzt der Insolvenzverwalter da]]
- [[bei Einzelunternehmen: Haftung auch mit Haus und Erspartem]]

**G** Lieferer als Gläubiger:

- [[für gelieferte Ware nur die Quote]]
- [[kein Eintreiben des Geldes auf eigene Faust mehr]]

**M** Mitarbeiter:

- [[Arbeitsplatz in Gefahr]]
- [[Insolvenzgeld von der Agentur für Arbeit für offenen Lohn der letzten drei Monate]]
