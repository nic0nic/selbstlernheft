# Hilfen

### Hilfe 5.3.9 Ausfall ohne Vorwarnung

- Auf welchem Konto steht eine Forderung, die nie umgebucht wurde?
- 4.284,00 € enthalten die Umsatzsteuer. Wie viel Prozent sind das?

### Hilfe 5.3.10 Das Verfahren ist beendet

- Schreibe die fünf Zeilen aus dem Merkkasten „Ein Schema für alle Ausfälle“ ab und fülle sie von oben nach unten.
- Überlege zum Schluss, welche Forderung verschwindet und mit welchem Betrag.

### Hilfe 5.3.11 Mit Runden

- Runde erst beim Nettoausfall. Die Umsatzsteuer ist der Rest vom Bruttoausfall.
- Zur Probe: Die Beträge im Soll ergeben zusammen die Forderung.

### Hilfe 5.3.12 Genau lesen

- Lies den Brief noch einmal: Welcher Anteil kommt auf dem Bankkonto an?

### Hilfe 5.3.13 Post von der Bank

- Überlege, ob die Forderung noch auf einem Forderungskonto steht.
- Lies im Merkkasten „Wann ändert sich die Umsatzsteuer?“ nach, welche Regel hier gilt.

# Lösungen

### Lösung 5.3.9 Ausfall ohne Vorwarnung

| | Schema | € |
|---|---|---|
| | Forderung | 4.284,00 |
| – | Zahlungseingang | 0,00 |
| = | Bruttoausfall | 4.284,00 |
| – | Nettoausfall (4.284,00 : 1,19) | [[3.600,00]] |
| = | Umsatzsteuer im Ausfall | [[684,00]] |

```buchung luecke
6950 ABFO | 3.600,00
4800 UST | 684,00
an 2400 FO | 4.284,00
```

**Typischer Fehler:** `2470 ZWFO` im Haben. Dort stand diese Forderung nie.

### Lösung 5.3.10 Das Verfahren ist beendet

| | Schema | € |
|---|---|---|
| | Forderung | 16.660,00 |
| – | Zahlungseingang (35 %) | [[5.831,00]] |
| = | Bruttoausfall | [[10.829,00]] |
| – | Nettoausfall (10.829,00 : 1,19) | [[9.100,00]] |
| = | Umsatzsteuer im Ausfall | [[1.729,00]] |

```buchung luecke
2800 BK | 5.831,00
6950 ABFO | 9.100,00
4800 UST | 1.729,00
an 2470 ZWFO | 16.660,00
```

**Typischer Fehler:** die Umsatzsteuer von der ganzen Forderung berechnet. Korrigiert wird sie nur für den verlorenen Teil.

### Lösung 5.3.11 Mit Runden

| | Schema | € |
|---|---|---|
| | Forderung | 7.350,00 |
| – | Zahlungseingang (25 %) | [[1.837,50]] |
| = | Bruttoausfall | [[5.512,50]] |
| – | Nettoausfall (5.512,50 : 1,19) | [[4.632,35]] |
| = | Umsatzsteuer im Ausfall | [[880,15]] |

```buchung luecke
2800 BK | 1.837,50
6950 ABFO | 4.632,35
4800 UST | 880,15
an 2470 ZWFO | 7.350,00
```

**Typischer Fehler:** die Umsatzsteuer als 19 % vom Bruttoausfall gerechnet. Der Bruttoausfall sind 119 %.

### Lösung 5.3.12 Genau lesen

Verloren sind 85 %, also kommen 100 % – 85 % = 15 % an.

| | Schema | € |
|---|---|---|
| | Forderung | 5.236,00 |
| – | Zahlungseingang (15 %) | [[785,40]] |
| = | Bruttoausfall | [[4.450,60]] |
| – | Nettoausfall (4.450,60 : 1,19) | [[3.740,00]] |
| = | Umsatzsteuer im Ausfall | [[710,60]] |

```buchung luecke
2800 BK | 785,40
6950 ABFO | 3.740,00
4800 UST | 710,60
an 2470 ZWFO | 5.236,00
```

**Typischer Fehler:** 85 % als Zahlungseingang gerechnet.

### Lösung 5.3.13 Post von der Bank

Abgeschriebenes Geld kommt doch noch. Die Forderung steht in keinem Forderungskonto mehr, die Zahlung ist ein Ertrag.

1.500,00 : 1,19 = [[1.260,50]] € netto\
1.500,00 – 1.260,50 = [[239,50]] € Umsatzsteuer

```buchung luecke
2800 BK | 1.500,00
an 5495 EFO | 1.260,50
4800 UST | 239,50
```

**Typische Fehler:**

- `2400 FO` oder `2470 ZWFO` im Haben
- Umsatzsteuer im Soll. Hier kommt Geld dazu, deshalb steht sie im Haben.
