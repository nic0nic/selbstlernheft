# Hilfen

### Hilfe 5.1.1 Was kostet das Warten?

- a) Zähle Monat für Monat: den Rest vom April, dann den ganzen Mai, dann die Tage im Juni. Der 25. April selbst zählt nicht mit.
- b) K ist das Geld, das fehlt. p ist der Zinssatz der Bank. t sind die Tage aus a).

### Hilfe 5.1.2 Die Regel finden

![Zahlenstrahl von –1 bis 13: ein Pfeil von 3,00 bis 12,00 und ein Pfeil von –0,50 bis 8,50|92%](../../Ressources/verzugszins-zahlenstrahl.svg)

- Die Pfeile gehören zur Spalte „Unternehmen“. Miss, wie lang sie sind.
- Bei Beispiel 2 gehst du zuerst von –0,50 bis 0 und dann weiter.
- Mache es mit der Spalte „Privatperson“ genauso.

### Hilfe 5.1.3 Verzugszinsen für Dreiklinger

- a) Suche im Merkkasten die Zeile, die zu Dreiklinger passt. Prozentpunkte werden addiert, nicht malgenommen.
- b) Die Formel ist dieselbe wie in Aufgabe 5.1.1. Nur der Zinssatz ist ein anderer.

### Hilfe 5.1.5 Kommt Umsatzsteuer dazu?

- Vergleiche: Für die 14.280,00 € hat Dreiklinger Gitarren und Bässe bekommen. Was bekommt das Musikhaus für die Verzugszinsen?

### Hilfe 5.1.6 Die Mahnung buchen

- Auf welchem Konto steht, was Kunden noch schulden? Wird es mehr, bucht man dort im Soll.
- Erträge stehen im Haben. Hier sind es zwei.

# Lösungen

### Lösung 5.1.1 Was kostet das Warten?

14.280,00 € fehlen vom 25. April bis zum 10. Juni. Die Bank verlangt 9 %.

**a)** April 5 Tage, Mai 30 Tage, Juni 10 Tage: 5 + 30 + 10 = [[45]] Tage

**b)** \frac{14.280,00 · 9 · 45}{100 · 360} = [[160,65]] €

**Typischer Fehler:** den Mai mit 31 Tagen gezählt. Bei Zinsen hat jeder Monat 30 Tage.

### Lösung 5.1.2 Die Regel finden

> [!RECHNUNG|zusammen|klasse=werte]
> | | Unternehmen | Privatperson |
> |---|---|---|
> | Beispiel 1: Basiszinssatz 3,00 % | 12,00 – 3,00 = 9,00 | 8,00 – 3,00 = 5,00 |
> | Beispiel 2: Basiszinssatz –0,50 % | 8,50 – (–0,50) = 9,00 | 4,50 – (–0,50) = 5,00 |
> | Regel | [[+ 9]] Prozentpunkte | [[+ 5]] Prozentpunkte |

**Typischer Fehler:** bei –0,50 % nur 8 Prozentpunkte gezählt. Von –0,50 bis 0 ist es ein halber, von 0 bis 8,50 sind es 8,5. Zusammen sind es 9.

### Lösung 5.1.3 Verzugszinsen für Dreiklinger

Forderung 14.280,00 €, 45 Tage, Basiszinssatz 2,00 %. Dreiklinger ist ein Unternehmen.

**a)** 2 + 9 = [[11]] %

**b)** \frac{14.280,00 · 11 · 45}{100 · 360} = [[196,35]] € ①

**c)** [[Ja. 196,35 € sind mehr als die 160,65 €, die Jakob der Bank zahlt.]]

**Das muss drinstehen:** ja, und der Vergleich der beiden Beträge.

Jakob darf also fürs Warten Geld verlangen und muss nicht draufzahlen.

### Lösung 5.1.4 Die Mahnung

> [!RECHNUNG|zusammen|klasse=geld]
> | | Mahnung an die Musikhaus Dreiklinger GmbH | € |
> |---|---|---|
> | | Rechnung Nr. {{GJ}}-131 | 14.280,00 |
> | + | Verzugszinsen ① | [[196,35]] |
> | + | Pauschale (Mahngebühr) ② | [[40,00]] |
> | = | **Bitte überweisen Sie sofort** ③ | [[14.516,35]] |

Die 40,00 € stehen im Merkkasten. Jakob darf sie verlangen, weil Dreiklinger ein Unternehmen ist.

### Lösung 5.1.5 Kommt Umsatzsteuer dazu?

[[Nein. Saitgig hat für die Verzugszinsen und die Pauschale nichts geliefert. Beide Beträge ersetzen nur den Schaden, der durch das Warten entsteht.]]

**Das muss drinstehen:** nein, und dafür wurde nichts geliefert.

Kurz gesagt: Keine Lieferung, keine Umsatzsteuer.

### Lösung 5.1.6 Die Mahnung buchen

Verzugszinsen ① 196,35 €, Mahngebühr ② 40,00 €. Die Forderung steigt um 196,35 + 40,00 = 236,35 €.

```buchung luecke
2400 FO | 236,35
an 5710 ZE | 196,35
5430 ASBE | 40,00
```

**Typische Fehler:**

- 14.516,35 € gebucht. Die 14.280,00 € stehen seit dem Verkauf auf `2400 FO` und dürfen nicht noch einmal dazukommen.
- `7510 ZAW` benutzt. Das ist das Konto für Zinsen, die Saitgig selbst zahlt.

### Lösung 5.1.7 Den Zahlungseingang buchen

Auf der Mahnung stehen 14.516,35 € ③.

```buchung luecke
2800 BK | 14.516,35
an 2400 FO | 14.516,35
```

Dreiklinger hat jetzt alles bezahlt. Von ihm steht nichts mehr auf `2400 FO`.

**Typischer Fehler:** Umsatzsteuer gebucht. Sie steht schon seit dem Verkauf im Konto. Beim Bezahlen ändert sich daran nichts.
