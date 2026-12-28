# Hilfen

### Hilfe 5.3.2 Drei Möglichkeiten im Vergleich

- Lies bei jeder Zeile zuerst: Bekommt das Finanzamt etwas oder nicht?
- Rechne von links nach rechts. Muss Saitgig zahlen, ohne etwas zu bekommen, ist das Ergebnis negativ.
- Letzte Spalte: In Zeile A bleiben Saitgig 8.000,00 €. Wie weit ist es von dort bis zu deinem Ergebnis?

### Hilfe 5.3.3 Den Ausfall buchen

- Was passiert mit einer Forderung, wenn sie zweifelhaft wird? Sie zieht auf ein anderes Konto um. Von dort muss sie jetzt weg.
- Schreibe den Buchungssatz vom Verkauf ab und vertausche Soll und Haben. Tausche dann das Konto der Umsatzerlöse aus.

### Hilfe 5.3.4 Ein Teil kommt doch

- Rechne von oben nach unten. Die Prozentsätze stehen dabei.
- 40 % und 60 % gehören zur ganzen Forderung.
- Die letzte Zeile ist der Rest: das, was vom Bruttoausfall noch übrig ist.
- Zur Kontrolle: Der Nettoausfall beträgt 6.000,00 €.

### Hilfe 5.3.5 Emils Rechnung

![Balken: Nettoausfall 100 % und Umsatzsteuer 19 %, zusammen 7.140,00 €|80%](../../Ressources/bruttoausfall-balken.svg)

- Von welchem Teil des Balkens sind die 19 % berechnet?

### Hilfe 5.3.6 Zahlung und Ausfall zusammen buchen

- Frage nacheinander: Was kommt auf der Bank an? Welcher Aufwand entsteht? Was passiert mit der Umsatzsteuer? Welche Forderung verschwindet?
- Zur Probe: Die Beträge im Soll ergeben zusammen den Betrag im Haben.

### Hilfe 5.3.7 Das Geld kommt doch noch

- a) Lies die Namen der Erträge durch, die mit 54 anfangen. In einem kommt das Wort „abgeschrieben“ vor.
- b) Was ist mit dem Geld im Juli passiert, und was passiert jetzt?
- c) Die Zahlung enthält Umsatzsteuer, sie ist also 119 %.

# Lösungen

### Lösung 5.3.1 Zurück zum Verkauf

9.520,00 € sind mit 19 % Umsatzsteuer, also 119 %.

9.520,00 : 1,19 = [[8.000,00]] € netto\
9.520,00 – 8.000,00 = [[1.520,00]] € Umsatzsteuer

```buchung
2400 FO | 9.520,00
an 5000 UEFE | ?8.000,00
4800 UST | ?1.520,00
```

### Lösung 5.3.2 Drei Möglichkeiten im Vergleich

**a)** Der Kunde schuldet 9.520,00 €, darin sind 1.520,00 € Umsatzsteuer.

> [!RECHNUNG|zusammen|klasse=werte]
> | | Kunde zahlt | – Finanzamt bekommt | = Saitgig bleiben | So viel fehlt gegenüber Zeile A |
> |---|---|---|---|---|
> | A | 9.520,00 | 1.520,00 | 8.000,00 | 0,00 |
> | B | 0,00 | [[1.520,00]] | [[–1.520,00]] | [[9.520,00]] |
> | C | 0,00 | [[0,00]] | [[0,00]] | [[8.000,00]] |

In Zeile B müsste Saitgig die 1.520,00 € aus der eigenen Tasche zahlen. Von +8.000,00 bis –1.520,00 sind es 9.520,00 €.

**b)** Ben denkt an Zeile [[B]], Aylin an Zeile [[C]].

### Lösung 5.3.3 Den Ausfall buchen

Die Forderung an Ottenhofer über 9.520,00 € fällt ganz aus: 8.000,00 € netto, 1.520,00 € Umsatzsteuer.

```buchung luecke
6950 ABFO | 8.000,00
4800 UST | 1.520,00
an 2470 ZWFO | 9.520,00
```

**Typische Fehler:**

- `2400 FO` im Haben. Seit der Umbuchung im Juni steht die Forderung auf `2470 ZWFO`.
- 9.520,00 € auf `6950 ABFO`. Das ist Bens Fehler: Die Umsatzsteuer muss Saitgig nicht zahlen, sie ist kein Verlust.

### Lösung 5.3.4 Ein Teil kommt doch

> [!RECHNUNG|zusammen|klasse=geld doppelt]
> | | Forderung an Wiesgruber | Anteil | € |
> |---|---|---|---|
> | | Zweifelhafte Forderung ④ | 100 % | 11.900,00 |
> | – | Zahlungseingang (11.900,00 · 40 : 100) ① | 40 % | [[4.760,00]] |
> | = | Bruttoausfall | 60 % | [[7.140,00]] |
> | – | Nettoausfall (7.140,00 : 1,19) ② | | [[6.000,00]] |
> | = | Umsatzsteuer im Ausfall ③ | | [[1.140,00]] |

**Typischer Fehler:** durch 1,19 geteilt, was angekommen ist. Verloren ist aber der andere Teil, der Bruttoausfall.

### Lösung 5.3.5 Emils Rechnung

Emil rechnet 7.140,00 · 19 : 100 = 1.356,60 €. Richtig sind 1.140,00 €.

[[7.140,00 € sind schon mit Umsatzsteuer, also 119 %. Die 19 % gelten aber vom Nettobetrag, der 100 % ist.]]

**Das muss drinstehen:** 7.140,00 € sind 119 %, nicht 100 %.

**Probe:** 19 % von 6.000,00 € sind 1.140,00 €.

### Lösung 5.3.6 Zahlung und Ausfall zusammen buchen

① Zahlungseingang 4.760,00 €, ② Nettoausfall 6.000,00 €, ③ Umsatzsteuer 1.140,00 €, ④ Forderung 11.900,00 €

```buchung luecke
2800 BK | 4.760,00
6950 ABFO | 6.000,00
4800 UST | 1.140,00
an 2470 ZWFO | 11.900,00
```

**Probe:** 4.760,00 + 6.000,00 + 1.140,00 = 11.900,00 €

**Typischer Fehler:** nur 7.140,00 € aus `2470 ZWFO` herausgenommen. Es kommt nichts mehr, deshalb verschwindet die ganze Forderung.

### Lösung 5.3.7 Das Geld kommt doch noch

Herr Ottenhofer zahlt 3.570,00 € auf die Forderung, die im Juli abgeschrieben wurde.

**a)** [[5495 EFO]], „Erträge aus abgeschriebenen Forderungen“

**b)** Regel Nr. [[2]]: Abgeschriebenes Geld kommt doch noch. Die Umsatzsteuer steht im [[Haben]].

**c)** 3.570,00 : 1,19 = [[3.000,00]] € netto\
3.570,00 – 3.000,00 = [[570,00]] € Umsatzsteuer

**d)**

```buchung luecke
2800 BK | 3.570,00
an 5495 EFO | 3.000,00
4800 UST | 570,00
```

**Typischer Fehler:** `2470 ZWFO` im Haben. Dort steht von Ottenhofer nichts mehr, was man herausnehmen könnte.

### Lösung 5.3.8 Wie viel hat Jakob verloren?

**Ottenhofer:** Im Juli waren es 8.000,00 €. Davon sind 3.000,00 € doch noch gekommen.\
8.000,00 – 3.000,00 = [[5.000,00]] €

**Wiesgruber:** Hier zählt der Nettoausfall, [[6.000,00]] €.

Gerechnet wird immer netto. Die Umsatzsteuer hätte Saitgig ohnehin ans Finanzamt weitergeben müssen.
