# Hilfen

### Hilfe 4.6.9 Ohne Abrechnung

Rechne wie im Schema: Kurswert, Spesen abziehen, dann mit dem Wert vergleichen, mit dem die Aktien zu Buche stehen.

### Hilfe 4.6.10 Die ganze Geschichte

Bei c) brauchst du den Wert, mit dem die Aktien zu Buche stehen. Suche die Banklastschrift in a).

### Hilfe 4.6.11 Geschäftsfall

Was passiert mit den Aktien, wenn `1500 WP` im Haben steht? Was bedeutet `2800 BK` im Soll?

### Hilfe 4.6.12 Zwei Lösungen

Berechne zuerst selbst die Bankgutschrift. Vergleiche dann Konto für Konto.

# Lösungen

### Lösung 4.6.8 Verkauf mit Abrechnung

Kurserfolg: 10.395,00 – 9.453,60 = [[941,40]] €, ein Kursgewinn.

```buchung luecke
2800 BK | 10.395,00
an 1500 WP | 9.453,60
5650 EAWP | 941,40
```

### Lösung 4.6.9 Verkauf ohne Abrechnung

> [!RECHNUNG|zusammen|klasse=geld]
> | | | € |
> |---|---|---|
> | | Kurswert (300 · 21,50) | [[6.450,00]] |
> | – | Spesen 1 % | [[64,50]] |
> | = | Bankgutschrift | [[6.385,50]] |

Kurserfolg: 6.385,50 – 7.423,50 = [[–1.038,00]] €, ein Kursverlust.

```buchung luecke
2800 BK | 6.385,50
7460 VAWP | 1.038,00
an 1500 WP | 7.423,50
```

### Lösung 4.6.10 Die ganze Geschichte

**a)** 3.400,00 + 34,00 = 3.434,00 €

```buchung luecke
1500 WP | 3.434,00
an 2800 BK | 3.434,00
```

**b)** 100 · 0,80 = 80,00 €

```buchung luecke
2800 BK | 80,00
an 5780 DDE | 80,00
```

**c)** Gutschrift: 3.100,00 – 31,00 = 3.069,00 €\
Kursverlust: 3.434,00 – 3.069,00 = 365,00 €

```buchung luecke
2800 BK | 3.069,00
7460 VAWP | 365,00
an 1500 WP | 3.434,00
```

**Typischer Fehler:** bei c) den Kurswert 3.400,00 € aus dem Kauf ausgebucht. Die Aktien stehen mit der Banklastschrift zu Buche, also mit 3.434,00 €.

### Lösung 4.6.11 Geschäftsfall

[[Saitgig verkauft Aktien, die mit 5.454,00 € zu Buche stehen. Die Bankgutschrift beträgt 5.940,00 €.]]

**Das muss drinstehen:**

- Verkauf von Aktien
- „Bankgutschrift“ mit 5.940,00 €
- „stehen mit … zu Buche“ mit 5.454,00 €

### Lösung 4.6.12 Zwei Lösungen

Richtig gerechnet: 3.300,00 – 33,00 = 3.267,00 € Bankgutschrift, 3.267,00 – 2.929,00 = 338,00 € Kursgewinn.

- **Emil** hat den Kurswert statt der Bankgutschrift gebucht. Auf dem Konto kommen nur 3.267,00 € an, die Spesen sind schon abgezogen.
- **Lotte** hat auf `1500 WP` die Bankgutschrift ausgebucht. Dort muss der Wert weg, mit dem die Aktien zu Buche stehen. Der Kursgewinn fehlt.

```buchung luecke
2800 BK | 3.267,00
an 1500 WP | 2.929,00
5650 EAWP | 338,00
```

### Lösung 4.6.13 Zum Knobeln

40 · 81,00 = 3.240,00 € Kurswert, abzüglich 32,40 € Spesen = 3.207,60 € Gutschrift\
3.207,60 – 3.232,00 = [[–24,40]] €

[[Kein Gewinn, sondern 24,40 € Verlust, obwohl der Kurs gestiegen ist. Der Anstieg um 1,00 € je Aktie (40,00 €) ist kleiner als die Spesen beim Kauf und Verkauf (64,40 €).]]
