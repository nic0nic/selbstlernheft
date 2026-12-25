# Hilfen

### Hilfe 5.4.10 Drei Musikläden

- Rechne zuerst jeden Bruttobetrag in den Nettobetrag um.
- B: Lies in 5.3 nach, was die Insolvenzquote angibt. In deine Tabelle gehört, was ausfällt.
- C: Hier rechnest du rückwärts. Der Nettobetrag entspricht 100 %. Welchem Prozentsatz entsprechen dann 3.200,00 €?

### Hilfe 5.4.13 Pauschal berichtigen

Gehe wie in Aufgabe 5.4.6 vor. Überlege zuerst, welche Forderungen überhaupt zählen.

# Lösungen

### Lösung 5.4.10 Drei Musikläden

> [!RECHNUNG|zusammen|klasse=werte]
> | Laden | netto (brutto : 1,19) | Ausfall in % | Ausfall in € |
> |---|---|---|---|
> | A | [[7.600,00 €]] | 75 % | [[5.700,00 €]] |
> | B | [[11.000,00 €]] | [[45 %]] | [[4.950,00 €]] |
> | C | [[4.000,00 €]] | [[80 %]] | 3.200,00 € |
> | **Summe** | | | [[13.850,00 €]] |

- A: 7.600,00 · 75 : 100 = 5.700,00
- B: Bei einer Quote von 55 % kommen 55 % an. Es fallen 100 % – 55 % = 45 % aus. 11.000,00 · 45 : 100 = 4.950,00
- C: \frac{3.200,00 · 100 %}{4.000,00} = 80 %

**Typische Fehler:** bei B mit 55 % gerechnet. Bei C den Bruttobetrag 4.760,00 € als 100 % genommen, die 3.200,00 € sind aber ein Nettobetrag.

### Lösung 5.4.11 Die Einzelwertberichtigung buchen

5.700,00 + 4.950,00 + 3.200,00 = 13.850,00 €

```buchung luecke
6950 ABFO | 13.850,00
an 3670 EWB | 13.850,00
```

Die Umsatzsteuer bleibt stehen, weil der Verlust nur geschätzt ist.

### Lösung 5.4.12 Pauschal berichtigen

154.700,00 : 1,19 = 130.000,00 € netto\
130.000,00 · 1,5 : 100 = [[1.950,00]] €

```buchung luecke
6950 ABFO | 1.950,00
an 3680 PWB | 1.950,00
```

### Lösung 5.4.13 Erst sortieren, dann rechnen

114.954,00 – 26.894,00 = 88.060,00 € einwandfreie Forderungen (brutto)\
88.060,00 : 1,19 = 74.000,00 € netto\
74.000,00 · 2 : 100 = [[1.480,00]] €

```buchung luecke
6950 ABFO | 1.480,00
an 3680 PWB | 1.480,00
```

**Typischer Fehler:** die zweifelhaften Forderungen nicht abgezogen. Sie werden einzeln berichtigt und dürfen nicht noch einmal mitzählen.

### Lösung 5.4.14 Einzeln oder pauschal?

> [!RECHNUNG|zusammen]
> | Aussage | Lösung | Warum? |
> |---|---|---|
> | a) | [[EWB]] | Einzelwertberichtigung heißt: jeder Kunde für sich. |
> | b) | [[PWB]] | `3680 PWB` ist der Gegenposten der Pauschalwertberichtigung. |
> | c) | [[PWB]] | Auf `2400 FO` stehen die einwandfreien Forderungen. |
> | d) | [[EWB]] | Die Forderung ist zweifelhaft und steht auf `2470 ZWFO`. |
> | e) | [[PWB]] | Ein Prozentsatz für alle zusammen ist pauschal. |
