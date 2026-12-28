# Hilfen

### Hilfe 4.5.12 Drei Zeilen

Frage bei jeder Zeile: Geht Geld vom Konto weg oder kommt es dazu? Und wofür?

### Hilfe 4.5.13 Nur die Lastschrift

Die abgebuchten 7.878,00 € sind 101 %. Rechne zuerst auf 100 %.

### Hilfe 4.5.15 Bens Buchungen

Rechne bei 1 den Betrag mit dem Schema nach. Vergleiche 2 und 3 mit dem Kasten „Aktien kaufen und behalten“: Was für ein Geld ist das, und wofür zahlt man?

# Lösungen

### Lösung 4.5.10 Die Abrechnung

```buchung luecke
1500 WP | 3.838,00
an 2800 BK | 3.838,00
```

Die ganze Lastschrift gehört auf `1500 WP`, auch die Spesen.

### Lösung 4.5.11 Selbst abrechnen

> [!RECHNUNG|zusammen|klasse=geld doppelt]
> | | | Prozent | Donautal |
> |---|---|---|---|
> | | Kurswert (150 · 62,40) | 100 % | [[9.360,00 €]] |
> | + | Spesen | 1 % | [[93,60 €]] |
> | = | Banklastschrift | 101 % | [[9.453,60 €]] |

```buchung luecke
1500 WP | 9.453,60
an 2800 BK | 9.453,60
```

### Lösung 4.5.12 Drei Zeilen, drei Buchungen

Kauf (Kurswert 2.760,00 € und Spesen 27,60 €):

```buchung luecke
1500 WP | 2.787,60
an 2800 BK | 2.787,60
```

Dividende:

```buchung luecke
2800 BK | 195,00
an 5780 DDE | 195,00
```

Depotgebühr:

```buchung luecke
6750 KGV | 28,50
an 2800 BK | 28,50
```

### Lösung 4.5.13 Nur die Lastschrift

Kurswert: \frac{7.878,00 · 100 %}{101 %} = [[7.800,00]] €\
Spesen: 7.878,00 – 7.800,00 = [[78,00]] €\
Stückkurs: 7.800,00 : 240 = [[32,50]] €

**Typischer Fehler:** 1 % von 7.878,00 € abgezogen. Die 7.878,00 € sind 101 %.

### Lösung 4.5.14 Rund um die Dividende

**a)** 187,50 : 250 = [[0,75]] €

**b)** [[Die Dividende ist der Anteil am Gewinn, den eine Aktiengesellschaft an ihre Aktionäre auszahlt.]]

**Das muss drinstehen:** Gewinn, Auszahlung, Aktionäre.

### Lösung 4.5.15 Bens Buchungen

**1:** Ben hat die Spesen abgezogen. Beim Kauf kommen sie dazu: 2.100,00 + 21,00 = 2.121,00 €.

```buchung luecke
1500 WP | 2.121,00
an 2800 BK | 2.121,00
```

**2:** Dividenden sind keine Zinsen.

```buchung luecke
2800 BK | 42,00
an 5780 DDE | 42,00
```

**3:** Die Depotgebühr macht die Aktien nicht mehr wert. Sie ist ein Aufwand.

```buchung luecke
6750 KGV | 25,00
an 2800 BK | 25,00
```
