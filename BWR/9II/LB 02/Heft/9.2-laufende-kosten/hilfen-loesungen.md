# Hilfen

### Hilfe 2.11.3 Drei Buchungssätze

1. Das Aufwandskonto steht im Soll, immer mit dem Betrag ohne Umsatzsteuer.
2. „Zahlbar in 30 Tagen“ heißt: Saitgig schuldet das Geld noch. Bei B und C ist es schon vom Bankkonto abgegangen.

# Lösungen

### Lösung 2.11.1 Prüffrage

| Vorgang | Antwort | Grund |
|---|---|---|
| A: Reparatur | [[Aufwand]] | Die Bandsäge war schon da. Sie läuft nur wieder. |
| B: Miete | [[Aufwand]] | Der Stapler gehört weiter der Mietfirma. |
| C: Versicherung | [[Aufwand]] | Sie schützt die Maschinen, es kommt keine dazu. |
| Kauf eines gebrauchten Staplers | [[Anlage]] | Er gehört danach Saitgig. „Gebraucht“ spielt keine Rolle. |
| Fracht für den gekauften Stapler | [[Anlage]] | Sie fällt einmal beim Kauf an und zählt zu den AK. |

**Typischer Fehler:** die Fracht als Aufwand. Ohne die Lieferung könnte Saitgig den Stapler nicht benutzen.

### Lösung 2.11.2 Der Beleg ohne Steuer

Beleg [[C]], Zeile [[19 % USt]], Konto [[2600 VORST]]

Beiträge für Versicherungen sind von der Umsatzsteuer befreit. Darin steckt zwar eine Versicherungsteuer, aber die bekommt Saitgig nicht vom Finanzamt zurück. Deshalb sind die ganzen 1.200,00 € Aufwand.

### Lösung 2.11.3 Drei Buchungssätze

**A** Reparatur

```buchung
6160 FRI | 650,00
2600 VORST | 123,50
an 4400 VE | 773,50
```

**B** Miete

```buchung
6700 AWMP | 400,00
2600 VORST | 76,00
an 2800 BK | 476,00
```

**C** Versicherung

```buchung
6900 VBEI | 1.200,00
an 2800 BK | 1.200,00
```

**Typische Fehler:** Hast du bei A `2800 BK`? Die Rechnung ist noch offen, also `4400 VE`. Hast du bei C Vorsteuer ausgerechnet? Auf dem Beleg steht keine Umsatzsteuer.
