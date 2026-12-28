# Hilfen

### Hilfe 2.11.4 Belege

Prüfe bei jedem Beleg zwei Dinge: Steht Umsatzsteuer darauf? Wie wird bezahlt?

# Lösungen

### Lösung 2.11.4 Entwürfe

**A** [[falsch]]. Bezahlt wurde bar, also aus der Kasse:

```buchung
6160 FRI | 240,00
2600 VORST | 45,60
an 2880 KA | 285,60
```

**B** [[falsch]]. Die Vorsteuer fehlt. Aufwand ist nur der Betrag ohne Umsatzsteuer:

```buchung
6700 AWMP | 900,00
2600 VORST | 171,00
an 4400 VE | 1.071,00
```

**C** [[richtig]]. Auf dem Beleg steht keine Umsatzsteuer, also gibt es auch keine Vorsteuer.

### Lösung 2.11.5 Konto im Soll

| Vorgang | Konto | Grund |
|---|---|---|
| A | [[0700 MA]] | einmalig beim Kauf, gehört zu den Anschaffungskosten der Maschine |
| B | [[6160 FRI]] | Aufwand, erhält den Lieferwagen nur |
| C | [[6700 AWMP]] | Aufwand, die Hebebühne gehört weiter dem Vermieter |
| D | [[0700 MA]] | gehört zu den Anschaffungskosten der neuen Maschine |
| E | [[6900 VBEI]] | Aufwand, es kommt keine Anlage dazu |
| F | [[0840 FP]] | einmalig beim Kauf, gehört zu den Anschaffungskosten des Fahrzeugs |
