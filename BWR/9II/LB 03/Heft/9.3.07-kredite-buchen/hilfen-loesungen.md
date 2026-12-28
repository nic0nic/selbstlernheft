# Hilfen

### Hilfe 3.7.2 Die Auszahlung

- a) Das Disagio ist auch der Unterschied zwischen den beiden Zahlen aus dem Fall. So kannst du dein Ergebnis prüfen.
- b) Die beiden Beträge im Soll müssen zusammen so groß sein wie der Betrag im Haben.

### Hilfe 3.7.3 Die Rate

- Vom Bankkonto geht die ganze Rate weg. `2800 BK` steht also mit 19.600,00 € im Haben.
- Im Soll stehen zwei Konten: eines für den Aufwand und eines für die Schulden, die kleiner werden.

# Lösungen

### Lösung 3.7.1 Das Schuldenkonto

Aylin hat 79.200,00 € vom Kontoauszug eingetragen. Im Vertrag stehen 80.000,00 € Darlehen.

**a)** Tilgung in 5 Jahren: 5 · 16.000,00 = [[80.000,00]] €

**b)** Unterschied: [[80.000,00 – 79.200,00]] = [[800,00]] €

Mit Aylins Zahl hätte Saitgig 800,00 € mehr getilgt, als es Schulden hatte. Das kann nicht sein. Im Haben müssen [[80.000,00]] € stehen, also die Zahl aus dem **Vertrag** ③, nicht die vom Kontoauszug. So ist es richtig, Soll und Haben sind nach 5 Jahren gleich:

```tkonto
titel: 4250 LBKV
soll: 5 Tilgungen zu 16.000,00 € | 80.000,00
haben: Darlehen ③ | ?80.000,00
```

### Lösung 3.7.2 Die Auszahlung

Das Darlehen beträgt 80.000,00 €, ausgezahlt werden 79.200,00 €.

**a)** Disagio: [[80.000,00 · 1 : 100]] = [[800,00]] € ②

**b)** Buchungssatz:

```buchung luecke
2800 BK | 79.200,00
7510 ZAW | 800,00
an 4250 LBKV | 80.000,00
```

**Probe:** 79.200,00 + 800,00 = 80.000,00 €. Soll und Haben sind gleich.

**Typischer Fehler:** das Disagio vergessen und 2800 BK an 4250 LBKV mit 79.200,00 € gebucht. Dann stehen 800,00 € zu wenig Schulden in den Büchern.

### Lösung 3.7.3 Die Rate

Die Bank bucht 19.600,00 € ab, davon 3.600,00 € Zinsen und 16.000,00 € Tilgung:

```buchung luecke
7510 ZAW | 3.600,00
4250 LBKV | 16.000,00
an 2800 BK | 19.600,00
```

Du darfst auch zwei Buchungssätze bilden: 7510 ZAW an 2800 BK 3.600,00 € und 4250 LBKV an 2800 BK 16.000,00 €. Die Reihenfolge der beiden Soll-Konten ist egal.

**Typischer Fehler:** die ganze Rate auf 7510 ZAW. Aufwand sind nur die Zinsen. Mit der Tilgung gibt Saitgig geliehenes Geld zurück.

### Lösung 3.7.4 Was ändert sich?

> [!LÖSUNG|zusammen]
> | Vorgang | Bankguthaben | Schulden | Gewinn |
> |---|---|---|---|
> | Auszahlung mit Disagio | + | + | – |
> | Zinsen zahlen | [[–]] | [[0]] | [[–]] |
> | Tilgung zahlen | [[–]] | [[–]] | [[0]] |

- **Auszahlung:** Der Gewinn sinkt nur wegen des Disagios. Ohne Disagio bliebe er gleich.
- **Zinsen:** Sie sind Aufwand. Die Schulden werden dadurch nicht kleiner.
- **Tilgung:** Bank und Schulden sinken gleich stark. Der Gewinn ändert sich nicht.

### Lösung 3.7.5 Ein kurzer Kredit

Ein Kredit über 10.000,00 € für 6 Monate, ohne Disagio:

```buchung luecke
2800 BK | 10.000,00
an 4200 KBKV | 10.000,00
```

**Typischer Fehler:** 4250 LBKV genommen. 6 Monate sind weniger als ein Jahr, der Kredit ist also kurzfristig.
