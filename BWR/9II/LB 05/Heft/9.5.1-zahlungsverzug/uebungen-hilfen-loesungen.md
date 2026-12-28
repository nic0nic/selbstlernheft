# Hilfen

### Hilfe 5.1.8 Eine Mahnung prüfen und buchen

- a) Sieh nach, wer hier zu spät zahlt. Danach hilft dir der Merkkasten „Wer zu spät zahlt“. Achte auf das Minuszeichen beim Basiszinssatz.
- c) Zähle zuerst die Zinstage: den Rest vom September, dann die Tage im Oktober.
- d) Überlege, welche Beträge der Mahnung noch nicht gebucht sind.

### Hilfe 5.1.9 Eine Privatkundin zahlt zu spät

- Lies im Merkkasten die Zeile, die zu dieser Kundin passt, bis zur letzten Spalte.
- Die Zinstage sind hier schon gezählt.

### Hilfe 5.1.10 Zu viel verlangt?

- Du kennst zwei Wege: Stelle die Zinsformel nach p um. Oder berechne, wie hoch die Zinsen mit dem erlaubten Zinssatz wären, und vergleiche.

# Lösungen

### Lösung 5.1.8 Eine Mahnung prüfen und buchen

**a)** Der Musikladen ist ein Unternehmen: –0,50 + 9 = [[8,50]] %

**b)** [[Im Bundesanzeiger]]. Bekannt gegeben wird er von der Deutschen Bundesbank.

**c)** Zinstage: September 20 Tage, Oktober 20 Tage, zusammen [[40]] Tage\
\frac{5.355,00 · 8,50 · 40}{100 · 360} = [[50,58]] €\
Die Verzugszinsen auf der Mahnung [[stimmen]].

**d)** Neu dazu kommen die Zinsen und die Mahngebühr: 50,58 + 40,00 = 90,58 €

```buchung luecke
2400 FO | 90,58
an 5710 ZE | 50,58
5430 ASBE | 40,00
```

**Typische Fehler:**

- –0,50 + 9 = 9,50 gerechnet. Der negative Basiszinssatz verringert den Zinssatz.
- 5.445,58 € gebucht. Die Rechnung über 5.355,00 € steht seit dem Verkauf auf `2400 FO`.
- Umsatzsteuer gebucht. Keine Lieferung, keine Umsatzsteuer.

### Lösung 5.1.9 Eine Privatkundin zahlt zu spät

**a)** Verzugszinssatz: 2,00 + 5 = [[7]] %\
Verzugszinsen: \frac{761,60 · 7 · 72}{100 · 360} = [[10,66]] €\
Die Pauschale von 40,00 € darf Saitgig nach dem Merkkasten [[nicht]] verlangen.\
761,60 + 10,66 = [[772,26]] €

**b)**

```buchung luecke
2400 FO | 10,66
an 5710 ZE | 10,66
```

**Typischer Fehler:** 40,00 € Pauschale dazugerechnet. Die gibt es nur bei Unternehmen.

### Lösung 5.1.10 Zu viel verlangt?

Erlaubt sind bei einem Unternehmen 2,00 + 9 = 11 %.

**Weg 1:** p = \frac{Z · 100 · 360}{K · t}\
\frac{130,90 · 100 · 360}{11.900,00 · 36} = [[11]] %

**Weg 2:** \frac{11.900,00 · 11 · 36}{100 · 360} = [[130,90]] €

[[Saitgig hält den Verzugszinssatz ein. Es sind genau die erlaubten 11 %.]] Ein Weg reicht.
