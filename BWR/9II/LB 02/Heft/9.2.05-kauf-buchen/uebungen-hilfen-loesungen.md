# Hilfen

### Hilfe 2.5.7 Frachtrechnung

Überlege, wozu die Lieferung gehört. Auf welches Konto kommt dann die Fracht?

### Hilfe 2.5.9 Anlagenkarte

Welche Art Anlage ist ein Regal? Schau in der Tabelle beim neuen Wort „Aktivierung“ nach.

# Lösungen

### Lösung 2.5.6 Lieferwagen

> [!RECHNUNG|zusammen|klasse=geld]
> | | a) Lieferwagen | € |
> |---|---|---|
> | | Listenpreis | 32.000,00 |
> | – | Rabatt (32.000,00 · 8 : 100) | [[2.560,00]] |
> | + | Überführung | [[560,00]] |
> | **=** | **Anschaffungskosten** | [[30.000,00]] |

**b)**

```buchung
0840 FP | 30.000,00
2600 VORST | 5.700,00
an 4400 VE | 35.700,00
```

**Typischer Fehler:** ein eigenes Konto für die Überführung. Sie gehört zu den AK.

### Lösung 2.5.7 Frachtrechnung

```buchung
0700 MA | 400,00
2600 VORST | 76,00
an 2800 BK | 476,00
```

Die Fracht wird aktiviert, auch wenn eine andere Firma die Rechnung schreibt. Bezahlt wird sofort vom Bankkonto, darum steht `2800 BK` im Haben.

### Lösung 2.5.8 Werbefolie

```buchung
6870 WER | 280,00
2600 VORST | 53,20
an 2880 KA | 333,20
```

**Typischer Fehler:** `0840 FP` im Soll. Die Folie ist Werbung und deshalb gleich Aufwand.

### Lösung 2.5.9 Regalsystem

```buchung
0870 BGA | 4.600,00
2600 VORST | 874,00
an 4400 VE | 5.474,00
```

Regale gehören zur Geschäftsausstattung. Die Vorsteuer berechnest du selbst: 4.600,00 · 19 : 100 = 874,00 €.
