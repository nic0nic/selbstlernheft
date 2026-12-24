# Hilfen

### Hilfe 1.7.13 Der Anfang fehlt

Im Schema bleibt die **oberste** Zeile leer. Fang unten beim 31.12. an und mach nach oben jede Zeile rückgängig: Was das Eigenkapital erhöht hat, ziehst du wieder ab. Was es gesenkt hat, zählst du wieder dazu.

### Hilfe 1.7.14 Gestiegen und trotzdem schlecht?

Im Schema bleibt die Zeile „Gewinn“ leer. Rechne wie in Aufgabe 1.7.10 von unten nach oben. Ist das Ergebnis negativ, ist es ein Verlust. Dann steht `3000 EK` auf der anderen Seite als bei einem Gewinn.

# Lösungen

### Lösung 1.7.11 Zwei Summen

**a)** Saldo {{GJ-1}}: 46.300,00 – 12.000,00 = 34.300,00 €. Die Entnahmen überwiegen.

```buchung luecke
3000 EK | 34.300,00
an 3001 P | 34.300,00
```

**b)** Saldo {{GJ-5}}: 30.000,00 – 8.200,00 = 21.800,00 €. Die Einlagen überwiegen.

```buchung luecke
3001 P | 21.800,00
an 3000 EK | 21.800,00
```

**Typischer Fehler:** Beide Summen einzeln gebucht. Abgeschlossen wird nur der **Saldo**.

### Lösung 1.7.12 Das Konto Eigenkapital

Schlussbestand: 250.000,00 + 62.000,00 – 27.500,00 = [[284.500,00]] €

```buchung luecke
3000 EK | 284.500,00
an 8010 SBK | 284.500,00
```

Die [[Entnahmen]] waren um [[27.500,00]] € größer als die Einlagen. Du erkennst es daran, dass `3001 P` bei `3000 EK` im **Soll** steht, also das Eigenkapital mindert.

### Lösung 1.7.13 Eigenkapital am Anfang

> [!RECHNUNG|zusammen|klasse=geld]
> | | Jahr {{GJ-4}} | € |
> |---|---|---|
> | | Eigenkapital am 01.01. | [[211.000,00]] |
> | + | Gewinn | 52.000,00 |
> | – | Entnahmen | 38.000,00 |
> | + | Einlagen | 15.000,00 |
> | **=** | **Eigenkapital am 31.12.** | 240.000,00 |

Von unten nach oben: 240.000,00 – 15.000,00 + 38.000,00 – 52.000,00 = 211.000,00 €

**Probe:** 211.000,00 + 52.000,00 – 38.000,00 + 15.000,00 = 240.000,00 €

**Typischer Fehler:** nach oben gerechnet, aber die Vorzeichen nicht umgedreht. Dann kommen 269.000,00 € heraus.

### Lösung 1.7.14 Gestiegen und trotzdem schlecht?

> [!RECHNUNG|zusammen|klasse=geld]
> | | Jahr {{GJ-6}} | € |
> |---|---|---|
> | | Eigenkapital am 01.01. | 150.000,00 |
> | + | Gewinn (negativ: Verlust) | [[–16.000,00]] |
> | – | Entnahmen | 18.000,00 |
> | + | Einlagen | 40.000,00 |
> | **=** | **Eigenkapital am 31.12.** | 156.000,00 |

Von unten nach oben: 156.000,00 – 40.000,00 + 18.000,00 – 150.000,00 = –16.000,00 €

Die Aussage ist [[falsch]]. Saitgig hat in diesem Jahr 16.000,00 € **Verlust** gemacht. Das Eigenkapital ist nur gestiegen, weil viel mehr eingelegt als entnommen wurde.

```buchung luecke
3000 EK | 16.000,00
an 8020 GUV | 16.000,00
```

**Das muss drinstehen:** die Rechnung mit dem Ergebnis Verlust und der Grund, die hohen Einlagen.

**Zweiter Weg, von oben:** 150.000,00 – 18.000,00 + 40.000,00 = 172.000,00 €. So hoch wäre das Eigenkapital ohne Gewinn und ohne Verlust. Es sind aber nur 156.000,00 €, also 16.000,00 € Verlust.
