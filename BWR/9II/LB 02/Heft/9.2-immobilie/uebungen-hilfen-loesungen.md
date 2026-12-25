# Hilfen

### Hilfe 2.9.6 Notar

**a)** Im Soll stehen drei Zeilen: die beiden Anlagekonten und die Vorsteuer.

### Hilfe 2.9.7 Neuer Fall

Berechne zuerst, wie viel Prozent vom Kaufpreis auf das Grundstück entfallen. Geh dann Schritt für Schritt wie in den Aufgaben 2.9.3 und 2.9.4 vor.

# Lösungen

### Lösung 2.9.6 Notar und Grundbuch

**a)**

```buchung
0500 GR | 400,00
0530 BVG | 1.600,00
2600 VORST | 380,00
an 4400 VE | 2.380,00
```

**z1)**

```buchung
0500 GR | 200,00
0530 BVG | 800,00
an 2800 BK | 1.000,00
```

[[/z]]

**Typischer Fehler:** ein Aufwandskonto. Notar und Grundbuch fallen einmal beim Kauf an und gehören deshalb zu den Anschaffungskosten.

### Lösung 2.9.7 Neuer Fall

**a)** Grundstück: \frac{90.000,00 · 100 %}{300.000,00} = 30 %, Gebäude: 70 %

> [!RECHNUNG|zusammen|klasse=rechne]
> | | in € | gesamt | Grundstück | Gebäude |
> |---|---|---|---|---|
> | | Kaufpreis | 300.000,00 | 90.000,00 | 210.000,00 |
> | + | Nebenkosten | 15.000,00 | [[4.500,00]] | [[10.500,00]] |
> | **=** | **Anschaffungskosten** | [[315.000,00]] | [[94.500,00]] | [[220.500,00]] |

**b)** Volles Jahr: \frac{220.500,00 · 3}{100} = 6.615,00 €

Juli bis Dezember sind 6 Monate: \frac{6.615,00 · 6}{12} = [[3.307,50]] €

**c)**

```buchung
6520 ABSA | 3.307,50
an 0530 BVG | 3.307,50
```

**Typischer Fehler:** `0500 GR` im Haben. Abgeschrieben wird nur das Gebäude.

### Lösung 2.9.8 Stimmt das?

| Satz | Antwort | Berichtigung oder Grund |
|---|---|---|
| A | [[falsch]] | Den Notar bezahlt der Käufer, also Saitgig. |
| B | [[richtig]] | Die Gebühr ist kein Aufwand. Sie gehört zu den Anschaffungskosten und wird aktiviert. |
| C | [[falsch]] | Saitgig bekommt sie als Vorsteuer zurück. Sie steht auf `2600 VORST`. |
| D | [[richtig]] | Sie steckt in den Anschaffungskosten des Grundstücks, und das nutzt sich nicht ab. |
