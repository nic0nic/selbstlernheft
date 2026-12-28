# Hilfen

### Hilfe 5.6.3 Zehn Fälle

Gehe jeden Fall im Entscheidungsbaum von oben durch. Die erste Frage ist immer: Kommt Geld?

### Hilfe 5.6.5 Fehler suchen

Suche zu jeder Buchung die passende Karte unter den acht Buchungskarten. Vergleiche dann Konto für Konto, Seite für Seite und Betrag für Betrag.

# Lösungen

### Lösung 5.6.3 Zehn Fälle gemischt

> [!RECHNUNG|zusammen]
> | Fall | Soll | Haben | Karte |
> |---|---|---|---|
> | a) | `6950 ABFO` | `3670 EWB` | G |
> | b) | `2470 ZWFO` | `2400 FO` | C |
> | c) | `2800 BK` | `5495 EFO`, `4800 UST` | F |
> | d) | `2800 BK` | `2400 FO` | A |
> | e) | `2800 BK`, `6950 ABFO`, `4800 UST` | `2470 ZWFO` | E |
> | f) | `2400 FO` | `5710 ZE`, `5430 ASBE` | B |
> | g) | `6950 ABFO`, `4800 UST` | `2400 FO` | D |
> | h) | `2800 BK` | `2470 ZWFO` | A |
> | i) | `6950 ABFO` | `3680 PWB` | H |
> | j) | `6950 ABFO`, `4800 UST` | `2470 ZWFO` | D |

**Typische Fehler:** bei g) `2470 ZWFO` gebucht, die Forderung wurde aber nie umgebucht. Bei h) schon einen Ausfall gebucht, obwohl der Rest noch offen ist.

### Lösung 5.6.4 Lebenslauf einer Forderung

**a)** 21.420,00 : 1,19 = 18.000,00 € netto

```buchung luecke
2400 FO | 21.420,00
an 5000 UEFE | 18.000,00
4800 UST | 3.420,00
```

**b)**

```buchung luecke
2470 ZWFO | 21.420,00
an 2400 FO | 21.420,00
```

**c)** Zahlungseingang: 21.420,00 · 12,5 : 100 = 2.677,50 €\
Bruttoausfall: 21.420,00 – 2.677,50 = 18.742,50 €\
Nettoausfall: 18.742,50 : 1,19 = 15.750,00 €\
Umsatzsteuer im Ausfall: 18.742,50 – 15.750,00 = 2.992,50 €

```buchung luecke
2800 BK | 2.677,50
6950 ABFO | 15.750,00
4800 UST | 2.992,50
an 2470 ZWFO | 21.420,00
```

### Lösung 5.6.5 Fehler suchen

Richtig ist nur **C**.

**A:** Auf Verzugszinsen und Mahngebühren kommt keine Umsatzsteuer: Keine Lieferung, keine Umsatzsteuer.

```buchung luecke
2400 FO | 120,00
an 5710 ZE | 80,00
5430 ASBE | 40,00
```

**B:** Bei der Einzelwertberichtigung ist der Verlust nur geschätzt. `4800 UST` wird nicht angefasst. Gerechnet wird vom Nettobetrag: 2.380,00 : 1,19 = 2.000,00 €, davon 50 % = 1.000,00 €.

```buchung luecke
6950 ABFO | 1.000,00
an 3670 EWB | 1.000,00
```

**D:** Die 1 % wurden vom Bruttobetrag berechnet. Richtig: 59.500,00 : 1,19 = 50.000,00 €, davon 1 % = 500,00 €.

```buchung luecke
6950 ABFO | 500,00
an 3680 PWB | 500,00
```

### Lösung 5.6.6 Wie in der Prüfung

Das sind Lösungsvorschläge, nicht amtlich. Beim Diskutieren und Begründen sind auch andere Antworten richtig.

**a) AP 2023 HT 7**

- 7.1.1: –0,88 + 9 = 8,12 %
- 7.1.2: Bundesanzeiger
- 7.2: `2400 FO` 100,39 € an `5710 ZE` 60,39 € und `5430 ASBE` 40,00 €
- 7.3: Zahlungseingang 4.912,50 €, Bruttoausfall 14.737,50 €. `2800 BK` 4.912,50 €, `6950 ABFO` 12.384,45 € und `4800 UST` 2.353,05 € an `2470 ZWFO` 19.650,00 €
- 7.4: z. B. Factoring
- 7.5: 275.128,00 : 1,19 = 231.200,00 €, davon 1 % = 2.312,00 €. `6950 ABFO` an `3680 PWB` 2.312,00 €

**b) AP 2025 HT 6**

- 6.1.1: z. B. Verkauf nur über eigene Filialen
- 6.1.2: `2470 ZWFO` an `2400 FO` 10.591,00 €
- 6.1.3: Die Aussage ist falsch. Bei der Sanierung geht der Betrieb weiter, die Versteigerung gehört zur Liquidation.
- 6.2: ein Argument dafür (z. B. Geld sofort), eines dagegen (z. B. Kundenbeziehung belastet) und ein Schluss
- 6.3: `6950 ABFO` 5.850,00 € und `4800 UST` 1.111,50 € an `2470 ZWFO` 6.961,50 €
- 6.4.1: \frac{12.240,00 · 100 %}{15.300,00} = 80 %
- 6.4.2: 6.045,00 + 12.240,00 = 18.285,00 €. `6950 ABFO` an `3670 EWB` 18.285,00 €
