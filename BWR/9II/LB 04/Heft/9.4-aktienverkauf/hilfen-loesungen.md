# Hilfen

### Hilfe 4.6.1 Vom Kurswert zur Gutschrift

- Berechne zuerst den Kurswert mit dem neuen Kurs von 25,00 €.
- Ist die Gutschrift größer oder kleiner als der Kurswert? Daran erkennst du das Vorzeichen.

### Hilfe 4.6.2 Lotte oder Aylin?

- a) Was kam beim Verkauf auf das Konto? Was ging beim Kauf vom Konto weg?
- b) Lotte rechnet nur mit den Kursen. Was hat die Bank zusätzlich verlangt?

### Hilfe 4.6.3 Die T-Konten

- a) Das Bankkonto steigt, also steht die Gutschrift im Soll. Auf `1500 WP` stehen die Aktien im Soll. Damit dort nichts übrig bleibt, muss derselbe Betrag auf die andere Seite.
- b) Schau nur auf deine beiden neuen Einträge: einer im Soll, einer im Haben. Welcher ist kleiner?
- c) Auf welcher Seite hast du in b) den fehlenden Betrag gefunden? Aufwand steht im Soll, Ertrag im Haben.

### Hilfe 4.6.6 Der zweite Verkauf

- a) Gehe vor wie bei Alpenquell: Was kommt aufs Konto? Womit stehen die Aktien zu Buche?
- c) Im Soll stehen zwei Konten, im Haben steht eines.

# Lösungen

### Lösung 4.6.1 Vom Kurswert zur Gutschrift

Verkauft werden 200 Aktien von Alpenquell zu 25,00 €. Auf dem Konto kommen 4.950,00 € an.

> [!RECHNUNG|zusammen|klasse=geld doppelt]
> | | | Prozent | Alpenquell |
> |---|---|---|---|
> | | Kurswert (200 · 25,00) | 100 % | [[5.000,00 €]] |
> | [[–]] | Spesen | 1 % | [[50,00 €]] |
> | = | Bankgutschrift | [[99 %]] | 4.950,00 € |

Beim Verkauf zieht die Bank die Spesen **ab**. Beim Kauf kommen sie dazu.

### Lösung 4.6.2 Lotte oder Aylin?

Alpenquell: Bankgutschrift beim Verkauf 4.950,00 €, Banklastschrift beim Kauf 3.636,00 €. Lotte hat 1.400,00 € Gewinn berechnet.

**a)** 4.950,00 – 3.636,00 = [[1.314,00]] €

**b)** 1.400,00 – 1.314,00 = [[86,00]] €

[[Lotte hat die Spesen vergessen: 36,00 € beim Kauf und 50,00 € beim Verkauf.]]

**Das muss drinstehen:** Spesen fallen zweimal an. 36,00 + 50,00 = 86,00 €. Aylin hat recht.

### Lösung 4.6.3 Die T-Konten

Alpenquell: Bankgutschrift ① 4.950,00 €. Die Aktien stehen mit 3.636,00 € ② zu Buche.

**a)**

```tkonto
titel: 2800 BK
soll: ?① | ?4.950,00
haben: Kauf ② | 3.636,00
---
titel: 1500 WP
soll: Kauf ② | 3.636,00
haben: ?② | ?3.636,00
```

**b)** Neu sind 4.950,00 € im Soll und 3.636,00 € im Haben. Es fehlen [[1.314,00]] € im [[Haben]].

**c)** [[Der Kurserfolg ist ein Ertrag, denn der Betrag fehlt im Haben, und dort stehen Erträge.]]

**Das muss drinstehen:** „Ertrag“ und die Seite aus b).

**Typischer Fehler:** auf `1500 WP` die Bankgutschrift eingetragen. Vom Konto weg muss aber der Betrag, mit dem die Aktien dort stehen.

### Lösung 4.6.4 Buchungssatz mit Kursgewinn

Verkauf der Alpenquell-Aktien: Gutschrift 4.950,00 €, zu Buche 3.636,00 €, Kursgewinn 1.314,00 €.

```buchung luecke
2800 BK | 4.950,00
an 1500 WP | 3.636,00
5650 EAWP | 1.314,00
```

`5650 EAWP` heißt „Erträge aus dem Abgang von Wertpapieren des Anlagevermögens“. „Abgang“ bedeutet: Die Wertpapiere sind weg.

**Typischer Fehler:** 5.000,00 € auf `2800 BK` gebucht. Auf das Konto kommt nur die Gutschrift, die Spesen sind schon abgezogen.

### Lösung 4.6.5 Die Abrechnung für Isarwerk

200 Aktien von Isarwerk, jetzt 18,00 € je Stück. Beim Kauf wurden 5.050,00 € abgebucht.

**a)** Richtig ist: Der Verlust ist [[größer]].

**b)**

> [!RECHNUNG|zusammen|klasse=geld doppelt]
> | | | Prozent | Isarwerk |
> |---|---|---|---|
> | | Kurswert (200 · 18,00) | 100 % | [[3.600,00 €]] |
> | – | Spesen | 1 % | [[36,00 €]] |
> | = | Bankgutschrift ① | 99 % | [[3.564,00 €]] |

**c)** 3.564,00 – 5.050,00 = [[–1.486,00]] €. Das ist ein Kursverlust.

### Lösung 4.6.6 Buchungssatz mit Kursverlust

Isarwerk: Bankgutschrift ① 3.564,00 €. Die Aktien stehen mit 5.050,00 € ② zu Buche.

**a)**

```tkonto
titel: 2800 BK
soll: ?① | ?3.564,00
haben: Kauf ② | 5.050,00
---
titel: 1500 WP
soll: Kauf ② | 5.050,00
haben: ?② | ?5.050,00
```

**b)** Neu sind 3.564,00 € im Soll und 5.050,00 € im Haben. [[Im Soll fehlen 1.486,00 €. Dort stehen Aufwendungen]], der Kursverlust ist also ein Aufwand.

**Das muss drinstehen:** die Seite „Soll“ und „Aufwand“ oder „Verlust“.

**c)**

```buchung luecke
2800 BK | 3.564,00
7460 VAWP | 1.486,00
an 1500 WP | 5.050,00
```

`7460 VAWP` heißt „Verluste aus dem Abgang von Wertpapieren des Anlagevermögens“.

### Lösung 4.6.7 Was machen die Spesen?

| | nach Lotte | wirklich | Unterschied |
|---|---|---|---|
| Alpenquell | 1.400,00 € Gewinn | 1.314,00 € Gewinn | 86,00 € |
| Isarwerk | 1.400,00 € Verlust | 1.486,00 € Verlust | 86,00 € |

[[Spesen machen einen Gewinn kleiner und einen Verlust größer.]]

**Das muss drinstehen:** beides, die Wirkung auf den Gewinn und auf den Verlust.
