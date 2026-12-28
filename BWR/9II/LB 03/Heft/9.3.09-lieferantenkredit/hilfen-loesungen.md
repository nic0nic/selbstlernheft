# Hilfen

### Hilfe 3.9.3 Die Zinsen

- Geliehen wird genau das, was am 10. Tag vom Konto abgeht.
- Das Geld fehlt nur vom 10. bis zum 30. Tag.

### Hilfe 3.9.5 Der andere Lieferer

- Es sind dieselben Schritte wie beim ersten Lieferer. Nur der Skontosatz und die Tage ändern sich.
- Geliehen wird hier vom 10. bis zum 60. Tag.

### Hilfe 3.9.6 Die Buchung

- Beginne mit der Schuld: `4400 VE` steht mit dem ganzen Rechnungsbetrag im Soll.
- Das Nettoskonto hast du in Aufgabe 3.9.2 schon berechnet (②).
- Die drei Beträge im Haben ergeben zusammen den Rechnungsbetrag.

# Lösungen

### Lösung 3.9.1 Zwei Termine

> [!RECHNUNG|zusammen|klasse=geld]
> | | a) Zahlung am 10. Tag | € |
> |---|---|---|
> | | Rechnungsbetrag | [[9.520,00]] |
> | – | Bruttoskonto | [[285,60]] |
> | **=** | **Überweisungsbetrag** ① | [[9.234,40]] |

Bruttoskonto: 9.520,00 · 3 : 100 = 285,60 €

**b)** Der Zeitstrahl:

![Zeitstrahl mit 9.234,40 Euro am 10. Tag, 9.520,00 Euro am 30. Tag und 20 Tagen dazwischen|90%](../../Ressources/zahlungsziel.svg)

**Typischer Fehler:** 30 Tage zwischen den Terminen. Die ersten 10 Tage hat Saitgig in beiden Fällen Zeit, also bleiben 30 – 10 = 20 Tage.

### Lösung 3.9.2 Das Nettoskonto

Das Bruttoskonto beträgt 285,60 €.

[[285,60 : 1,19]] = [[240,00]] € ②

**Probe:** 3 % vom Nettopreis 8.000,00 € sind auch 240,00 €. Die restlichen 45,60 € sind Umsatzsteuer.

**Typischer Fehler:** 19 % von 285,60 € abgezogen, dann kommen 231,34 € heraus. Die 285,60 € sind aber schon 119 %.

### Lösung 3.9.3 Die Zinsen

Saitgig leiht 9.234,40 € für 20 Tage zu 9 %.

Z = <span class="bruch"><span><span class="a" style="height:auto;border:0;margin:0">9.234,40 · 9 · 20</span></span><span><span class="a" style="height:auto;border:0;margin:0">100 · 360</span></span></span> = [[46,17]] € ③

**Typische Fehler:** Mit 30 Tagen kommen 69,26 € heraus. Geliehen wird aber erst ab dem 10. Tag. Mit 9.520,00 € kommen 47,60 € heraus. So viel muss Saitgig am 10. Tag aber gar nicht zahlen.

### Lösung 3.9.4 Schnell zahlen oder warten

**a)** Nettoskonto – Zinsen: [[240,00 – 46,17]] = [[193,83]] €

**b)** [[Saitgig soll am 10. Tag zahlen, da das Nettoskonto um 193,83 € höher ist als die Zinsen.]]

**Das muss drinstehen:** die Entscheidung und der Vergleich von Nettoskonto und Zinsen.

**Für Neugierige:** 3 % klingt wenig. Aber die 3 % kosten nur 20 Tage Aufschub, und 20 Tage passen 18-mal in ein Jahr. Aufs Jahr gerechnet sind das etwa 50 % Zinsen. Der Kontokorrentkredit kostet nur 9 %.

### Lösung 3.9.5 Der andere Lieferer

1 % Skonto in 10 Tagen, 60 Tage Ziel, Rechnungsbetrag 9.520,00 €. Das Bruttoskonto ist 95,20 €.

**a)** Überweisungsbetrag: [[9.520,00 – 95,20]] = [[9.424,80]] €\
Nettoskonto: [[95,20 : 1,19]] = [[80,00]] €\
Tage: 60 – 10 = 50\
Zinsen: <span class="bruch"><span><span class="a" style="height:auto;border:0;margin:0">9.424,80 · 9 · 50</span></span><span><span class="a" style="height:auto;border:0;margin:0">100 · 360</span></span></span> = [[117,81]] €

Die Zinsen sind um 37,81 € höher als das Nettoskonto. Hier wartet Saitgig besser bis zum 60. Tag.

**b)** [[Es lohnt sich, wenn das Nettoskonto höher ist als die Zinsen.]]

**Das muss drinstehen:** beide Wörter und welches der beiden größer sein muss.

**Übrigens:** Liegt genug Geld auf dem Konto, muss Saitgig nichts leihen. Dann lohnt sich auch 1 % Skonto.

### Lösung 3.9.6 Die Buchung

Rechnungsbetrag 9.520,00 €, 3 % Skonto, überwiesen werden 9.234,40 €:

```buchung luecke
4400 VE | 9.520,00
an 2800 BK | 9.234,40
6002 NR | 240,00
2600 VORST | 45,60
```

**Probe:** 9.234,40 + 240,00 + 45,60 = 9.520,00 €

**Typische Fehler:** 285,60 € auf `6002 NR` gebucht. Dorthin gehört nur das Nettoskonto. Oder `4400 VE` nur mit 9.234,40 € gebucht. Dann sähe es so aus, als hätte Saitgig noch Schulden beim Lieferer.
