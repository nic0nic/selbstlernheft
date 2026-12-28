# Hilfen

### Hilfe 3.7.6 Kontoauszug

Frage bei jeder Buchung: Kommt Geld oder geht es? Sind es Zinsen oder ist es Tilgung? Wie lange läuft der Kredit, höchstens ein Jahr oder länger?

# Lösungen

### Lösung 3.7.6 Kontoauszug

03.09. Auszahlung, Laufzeit 9 Monate:

```buchung luecke
2800 BK | 12.000,00
an 4200 KBKV | 12.000,00
```

10.09. Zinsen:

```buchung luecke
7510 ZAW | 315,00
an 2800 BK | 315,00
```

15.09. Rate: 18.223,33 – 3.600,00 = 14.623,33 € Tilgung

```buchung luecke
7510 ZAW | 3.600,00
4250 LBKV | 14.623,33
an 2800 BK | 18.223,33
```

30.09. Rückzahlung, Laufzeit 6 Monate:

```buchung luecke
4200 KBKV | 10.000,00
an 2800 BK | 10.000,00
```

30.09. Tilgung, Laufzeit 5 Jahre:

```buchung luecke
4250 LBKV | 4.000,00
an 2800 BK | 4.000,00
```

**Typischer Fehler:** die Rückzahlung über 4250 LBKV gebucht. Der Kredit wird auf dem Konto getilgt, auf dem er gebucht wurde.

### Lösung 3.7.7 Auszahlungen

**a)** Disagio: 45.000,00 · 2 : 100 = 900,00 €

```buchung luecke
2800 BK | 44.100,00
7510 ZAW | 900,00
an 4250 LBKV | 45.000,00
```

**b)** Disagio: 18.000,00 · 0,5 : 100 = 90,00 €. Die Laufzeit ist höchstens ein Jahr.

```buchung luecke
2800 BK | 17.910,00
7510 ZAW | 90,00
an 4200 KBKV | 18.000,00
```

### Lösung 3.7.8 Bens Buchung

Tilgung: 12.972,55 – 1.440,00 = 11.532,55 €

```buchung luecke
7510 ZAW | 1.440,00
4250 LBKV | 11.532,55
an 2800 BK | 12.972,55
```

[[Bei Bens Buchung wäre der Gewinn um 11.532,55 € zu niedrig, weil die Tilgung kein Aufwand ist.]]

**Das muss drinstehen:** „Gewinn zu niedrig“ und der Grund.

### Lösung 3.7.9 Festdarlehen

**a)** Disagio: 60.000,00 · 1,5 : 100 = 900,00 €

```buchung luecke
2800 BK | 59.100,00
7510 ZAW | 900,00
an 4250 LBKV | 60.000,00
```

**b)** Zinsen: 60.000,00 · 4,4 : 100 = [[2.640,00]] €

```buchung luecke
7510 ZAW | 2.640,00
an 2800 BK | 2.640,00
```

**c)** [[Beim Festdarlehen wird der ganze Kredit am Ende der Laufzeit in einer Summe getilgt.]]

**d)**

```buchung luecke
4250 LBKV | 60.000,00
an 2800 BK | 60.000,00
```

**Typischer Fehler:** am Ende nur 59.100,00 € zurückgezahlt. Geschuldet ist der ganze Kreditbetrag.
