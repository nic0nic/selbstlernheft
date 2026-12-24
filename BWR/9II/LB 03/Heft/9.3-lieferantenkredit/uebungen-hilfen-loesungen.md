# Hilfen

### Hilfe 3.9.7 Skontovergleich

Drei Schritte: Überweisungsbetrag, Zinsen, Nettoskonto. Wie viele Tage liegen zwischen Skontofrist und Zahlungsziel?

### Hilfe 3.9.10 Buchen

Die Schuld `4400 VE` ist in jedem Fall ganz erledigt. Bei Skonto: Wie heißt das Nachlasskonto für diese Ware?

# Lösungen

### Lösung 3.9.7 Skontovergleich

> [!RECHNUNG|zusammen|klasse=geld]
> | | | € |
> |---|---|---|
> | | Rechnungsbetrag | 11.900,00 |
> | – | Bruttoskonto | [[238,00]] |
> | **=** | **Überweisungsbetrag** | [[11.662,00]] |

<p class="formel">Z = <span class="bruch"><span>11.662,00 · 9 · 23</span><span>100 · 360</span></span> = <span class="a">67,06</span> €</p>

Nettoskonto: 238,00 : 1,19 = [[200,00]] €\
Ersparnis: 200,00 – 67,06 = [[132,94]] €

[[Es lohnt sich, da das Nettoskonto um 132,94 € höher ist als die Zinsen.]]

**Typischer Fehler:** mit 30 statt 23 Tagen gerechnet.

### Lösung 3.9.8 Ersparnis

Bruttoskonto [[142,80]] €, Überweisungsbetrag [[4.617,20]] €

<p class="formel">Z = <span class="bruch"><span>4.617,20 · 9 · 23</span><span>100 · 360</span></span> = <span class="a">26,55</span> €</p>

Nettoskonto [[120,00]] €\
Ersparnis: 120,00 – 26,55 = [[93,45]] €

### Lösung 3.9.9 Fehler

**A:** [[30 Tage statt 23 Tage.]] Geliehen wird nur vom 7. bis zum 30. Tag.

**B:** [[Bruttoskonto statt Nettoskonto.]] Die Umsatzsteuer im Skonto ist nicht gespart.

### Lösung 3.9.10 Buchen

**a)** Bruttoskonto 142,80 €, davon netto 120,00 € und Vorsteuer 22,80 €

```buchung luecke
4400 VE | 4.760,00
an 2800 BK | 4.617,20
6012 NF | 120,00
2600 VORST | 22,80
```

**b)** Bruttoskonto 47,60 €, davon netto 40,00 € und Vorsteuer 7,60 €

```buchung luecke
4400 VE | 2.380,00
an 2800 BK | 2.332,40
6022 NH | 40,00
2600 VORST | 7,60
```

**c)** Ohne Skonto gibt es keinen Nachlass.

```buchung luecke
4400 VE | 1.190,00
an 2800 BK | 1.190,00
```
