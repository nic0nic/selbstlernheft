# Hilfen

### Hilfe 1.6.7 Kontoauszug

Frage bei jedem Posten: Ist das für den **Betrieb** Saitgig oder für **Jakob als Privatperson**? Achte auf die Erläuterung, nicht nur auf den Empfänger. Versicherungen gibt es in beiden Fällen.

### Hilfe 1.6.8 Bar und als Sache

- Bargeld läuft über die Kasse, Überweisungen laufen über die Bank.
- Eine Hobelmaschine gehört auf das Konto für Maschinen. Schau im Kontenplan in der Kontenklasse 0 nach.
- Kommt etwas in den Betrieb, ist es eine Einlage. Geht etwas für Privates hinaus, ist es eine Entnahme.

### Hilfe 1.6.9 Fehler finden

Prüfe bei jeder Buchung drei Dinge:

1. Privat oder betrieblich?
2. Entnahme oder Einlage, und steht `3001 P` auf der richtigen Seite?
3. Darf hier Vorsteuer gebucht werden?

# Lösungen

### Lösung 1.6.6 Spende

```buchung luecke
3001 P | 500,00
an 2800 BK | 500,00
```

Das Eigenkapital [[sinkt]] um 500,00 €. Der Gewinn [[bleibt gleich]].

**Das muss drinstehen:** Das Eigenkapital sinkt, der Gewinn bleibt gleich.

**Warum:** Die Bescheinigung ist auf Jakob ausgestellt, der Betrieb bekommt für die Spende nichts. Sie ist deshalb kein Aufwand, sondern eine Privatentnahme. Auf der Notiz steht, dass vom Geschäftskonto bezahlt wurde, also `2800 BK`.

### Lösung 1.6.7 Kontoauszug

> [!LÖSUNG|zusammen|klasse=liste]
> | Posten | Einordnung |
> |---|---|
> | Krankenkasse | [[privat]] |
> | Rentenkasse | [[privat]] |
> | Betriebshaftpflicht | [[betrieblich]] |
> | Musikhaus Notenschlüssel | [[betrieblich]] |
> | Finanzamt, Einkommensteuer | [[privat]] |
> | Kirchensteueramt | [[privat]] |

```buchung luecke
3001 P | 950,00
an 2800 BK | 950,00
---
3001 P | 2.500,00
an 2800 BK | 2.500,00
```

Bei der Rentenkasse und beim Kirchensteueramt buchst du genauso, nur mit 800,00 € und 200,00 €.

**Warum:** Die Betriebshaftpflicht schützt den Betrieb, die Krankenversicherung schützt Jakob. Die Einkommensteuer zahlt Jakob für sich selbst, sie ist deshalb privat. Das Musikhaus bezahlt Gitarren, die Saitgig geliefert hat.

**Typischer Fehler:** Einkommen- oder Kirchensteuer als Aufwand gebucht. Sie ändert den Gewinn nicht.

### Lösung 1.6.8 Bar und als Sache

**a)**

```buchung luecke
3001 P | 200,00
an 2880 KA | 200,00
```

**b)**

```buchung luecke
2880 KA | 3.000,00
an 3001 P | 3.000,00
```

**c)**

```buchung luecke
0700 MA | 2.400,00
an 3001 P | 2.400,00
```

**Typischer Fehler:** bei b) `2800 BK` genommen. Das Geld liegt in der **Kasse**, nicht auf der Bank.

### Lösung 1.6.9 Fehler finden

Richtig ist nur [[B]]. Die Steuer für ein Fahrzeug des Betriebs ist Aufwand.

**A** ist falsch: Die Spende ist privat. Der Betrieb bekommt nichts dafür, sie ist also auch keine Werbung.

```buchung luecke
3001 P | 120,00
an 2800 BK | 120,00
```

**C** ist falsch: Die Seiten sind vertauscht. Es ist eine Einlage.

```buchung luecke
2800 BK | 5.000,00
an 3001 P | 5.000,00
```

**D** ist falsch: Bei privaten Käufen gibt es keine Vorsteuer.

```buchung luecke
3001 P | 1.190,00
an 2800 BK | 1.190,00
```

### Lösung 1.6.10 Was ändert sich?

> [!LÖSUNG|zusammen|klasse=liste]
> | Geschäftsvorgang | Gewinn | Eigenkapital |
> |---|---|---|
> | A Bargeld für Privates entnommen | [[bleibt gleich]] | [[sinkt]] |
> | B Lack gekauft | [[sinkt]] | [[sinkt]] |
> | C privates Bargeld eingelegt | [[bleibt gleich]] | [[steigt]] |
> | D Gitarren verkauft | [[steigt]] | [[steigt]] |
> | E Rechnung bezahlt | [[bleibt gleich]] | [[bleibt gleich]] |

**Merke:** Privates ändert nur das Eigenkapital. Aufwand und Ertrag ändern Gewinn **und** Eigenkapital. Den Lack bei B buchst du schon beim Kauf als Aufwand. Bei E wird aus einer Forderung nur Bankguthaben, der Ertrag wurde schon beim Verkauf gebucht.
