# Hilfen

### Hilfe Z 2.8.5 Kassenzettel

1. Die 297,50 € sind 119 %.
2. Entscheide das Konto erst mit dem Preis ohne Umsatzsteuer.

### Hilfe 2.8.6 Rechnung

1. Schau bei jedem Posten auf den Preis für ein Stück: Kleingut oder GWG?
2. Gebucht wird wie beim Kauf der CNC-Fräse, nur mit anderen Konten. Jedes Konto bekommt im Soll eine eigene Zeile, auch die Vorsteuer.

### Hilfe 2.8.7 Welches Konto?

Prüfe zuerst: Kann man das Gerät allein benutzen? Dann erst den Preis für ein Stück, mit Rabatt und Nebenkosten.

# Lösungen

### Lösung Z 2.8.5 Werkzeugwagen

\frac{297,50 · 100}{119} = [[250,00]] € netto, also noch ein Kleingut.

```buchung
6800 BMK | 250,00
2600 VORST | 47,50
an 2800 BK | 297,50
```

**Typischer Fehler:** `0890 GWG`, weil 297,50 € über 250,00 € liegen. Es zählt der Preis ohne Umsatzsteuer.

### Lösung 2.8.6 Rechnung

- zwei Bürostühle zu 320,00 €: `0890 GWG`, zusammen 640,00 €
- Aktenvernichter 210,00 €: `6800 BMK`

```buchung
0890 GWG | 640,00
6800 BMK | 210,00
2600 VORST | 161,50
an 4400 VE | 1.011,50
```

**Typischer Fehler:** alles auf `0890 GWG`, weil es auf einer Rechnung steht. Prüfe jeden Posten einzeln, und zwar mit dem Preis für **ein** Stück.

### Lösung Z 2.8.6 Schreibtisch

1.040,00 : 13 = 80,00 € im Jahr

Oktober bis Dezember: \frac{80,00 · 3}{12} = [[20,00]] €

### Lösung 2.8.7 Welches Konto?

| Einkauf | Konto | Grund |
|---|---|---|
| A | [[6800 BMK]] | bis 250,00 € |
| z1) | [[0890 GWG]] | über 250,00 €, bis 800,00 € |
| B | [[0860 BM]] | läuft nur am Computer |
| C | [[0860 BM]] | über 800,00 € |
| z3) | [[6800 BMK]] | 220,00 € je Lampe |
| D | [[0890 GWG]] | 880,00 – 88,00 = 792,00 € |
| E | [[0870 BGA]] | 790,00 + 25,00 = 815,00 € |
| F | [[6800 BMK]] | genau 250,00 € |

### Lösung 2.8.8 Abschluss

640,00 + 468,00 + 312,00 = [[1.420,00]] €

```buchung
6540 ABGWG | 1.420,00
an 0890 GWG | 1.420,00
```
