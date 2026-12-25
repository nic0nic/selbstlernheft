# Hilfen

### Hilfe 3.8.2 Das Bild beschriften

- a) Suche im Bild: eine Grenze, einen Abstand zur Nulllinie und einen Sprung nach oben.
- b) Zähle im Bild die Kästchen vom Kontostand bis zur gestrichelten Linie. Jedes Kästchen ist 10.000,00 € hoch.

### Hilfe 3.8.3 Drei Vermutungen

- Wie viel ein Tag mit 28.000,00 € kostet, steht über den Vermutungen. So kommt man darauf: 9 % von 28.000,00 € sind 2.520,00 € im Jahr, geteilt durch 360 Tage sind das 7,00 €.
- Vom 15. bis zum 25. April ist der geliehene Betrag kleiner.
- Für 12.000,00 € rechnest du genauso: erst das Jahr, dann der Tag.
- Vom 5. bis zum 15. April sind es 10 Zinstage.

### Hilfe 3.8.4 Drei Buchungen

- Frage zuerst: Kommt Geld auf das Konto oder geht es weg? Kommt es dazu, steht `2800 BK` im Soll.
- a) Eine offene Rechnung an einen Kunden steht auf `2400 FO`.

# Lösungen

### Lösung 3.8.1 Der Kontoverlauf

![Kontostand im April: 12.000, ab 5. April minus 28.000, ab 15. April minus 12.000, ab 25. April 18.000 Euro|62%](../../Ressources/konto-april.svg)

Die blaue Treppe hast du gezeichnet. Die Zahlen im Kreis gehören zu Aufgabe 3.8.2.

> [!RECHNUNG|zusammen|klasse=werte]
> | Tag | Rechnung | Kontostand in € |
> |---|---|---|
> | 05.04. | 12.000,00 – 40.000,00 | [[–28.000,00]] |
> | 15.04. | –28.000,00 + 16.000,00 | [[–12.000,00]] |
> | 25.04. | –12.000,00 + 30.000,00 | [[18.000,00]] |

**Typischer Fehler:** schräge Linien gezeichnet. Zwischen zwei Buchungen ändert sich nichts, also verläuft die Linie waagrecht.

### Lösung 3.8.2 Das Bild beschriften

**a)** So passen die Zahlen in das Bild:

- ① [[an der gestrichelten Linie bei –70.000,00 €]]
- ② [[zwischen der Nulllinie und der Treppe, solange das Konto im Minus ist]]
- ③ [[am Sprung nach oben am 15. oder am 25. April]]

![Kontoverlauf mit den drei Zahlen im Kreis|62%](../../Ressources/konto-april.svg)

**b)** am 5. April: 70.000,00 – 28.000,00 = [[42.000,00]] €\
am 25. April: 70.000,00 + 18.000,00 = [[88.000,00]] €

Am 25. April ist das Konto im Plus. Saitgig kann das Guthaben ausgeben **und** dazu die ganze Kreditlinie.

### Lösung 3.8.3 Drei Vermutungen

**a)** Aylin, vom 5. bis 15. April (28.000,00 €): [[10 · 7,00]] = [[70,00]] €

Vom 15. bis 25. April (12.000,00 €):\
für ein Jahr: 12.000,00 · 9 : 100 = 1.080,00 €\
für einen Tag: 1.080,00 : 360 = [[3,00]] €\
für 10 Tage: [[10 · 3,00]] = [[30,00]] €

zusammen: 70,00 + 30,00 = [[100,00]] €

**b)** Richtig vermutet hat [[Aylin]]. Ihr Ergebnis steht auf dem Kontoauszug. Ben kommt auf 525,00 €, Miriam auf 140,00 € (20 Tage zu je 7,00 €).

**Das bedeutet:** Zinsen zahlt Saitgig nur für das, was wirklich geliehen ist. Die 70.000,00 € sind nur die Grenze. Wer sie nicht nutzt, zahlt dafür keine Zinsen.

### Lösung 3.8.4 Drei Buchungen

**a)** Der Kunde bezahlt eine offene Rechnung über 16.000,00 €:

```buchung luecke
2800 BK | 16.000,00
an 2400 FO | 16.000,00
```

So buchst du immer, wenn ein Kunde zahlt. Ob das Konto im Plus oder im Minus ist, spielt keine Rolle.

**b)** Die Bank zieht 100,00 € Zinsen ab:

```buchung luecke
7510 ZAW | 100,00
an 2800 BK | 100,00
```

**c)** Die Bank zieht 12,90 € Gebühr für die Kontoführung ab:

```buchung luecke
6750 KGV | 12,90
an 2800 BK | 12,90
```

**d)** 18.000,00 – 100,00 – 12,90 = [[17.887,10]] €

**Typischer Fehler:** in a) `4200 KBKV` verwendet. Dort stehen Kredite, die die Bank als eigenen Betrag auszahlt. Der Kontokorrentkredit steckt schon in `2800 BK`.

### Lösung 3.8.5 Bens Dispo

Ben ist mit 600,00 € im Minus, der Zinssatz ist 12 % im Jahr.

ein Jahr: 600,00 · 12 : 100 = [[72,00]] €\
ein Tag: 72,00 : 360 = [[0,20]] €\
20 Tage: 20 · 0,20 = [[4,00]] €

**Was das bedeutet:** Ein paar Tage im Dispo kosten wenig. Wer das ganze Jahr im Minus bleibt, zahlt 72,00 € und hat immer noch 600,00 € Schulden.
