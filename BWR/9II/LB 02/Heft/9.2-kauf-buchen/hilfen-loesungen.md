# Hilfen

### Hilfe 2.5.2 Zwei Wege

Bei Weg 1 fehlt die Fracht auf dem Konto der Maschine. Ziehe sie von ① ab.

### Hilfe 2.5.4 Buchungssatz

1. Die Maschine und die Vorsteuer stehen im Soll, jede in einer eigenen Zeile.
2. Saitgig hat noch nicht bezahlt. Also hat Kolbinger eine Forderung und Saitgig eine Verbindlichkeit.

# Lösungen

### Lösung 2.5.1 Anschaffungskosten

> [!RECHNUNG|zusammen|klasse=geld]
> | | a) CNC-Fräse | € |
> |---|---|---|
> | | Listenpreis | 80.000,00 |
> | – | Rabatt (80.000,00 · 5 : 100) | 4.000,00 |
> | + | Fracht | 1.500,00 |
> | + | Montage | 2.500,00 |
> | **=** | **Anschaffungskosten** ① | [[80.000,00]] |

**Typischer Fehler:** 95.200,00 €. Das ist der Betrag mit Umsatzsteuer. Die Umsatzsteuer gehört nicht zu den AK.

**b)** [[Beide sind gleich, denn der Rabatt ist so hoch wie Fracht und Montage zusammen (4.000,00 €).]]

Das ist Zufall. Meistens kommt ein anderer Betrag heraus als der Listenpreis.

### Lösung 2.5.2 Zwei Wege

| a) | auf `0700 MA` | auf einem Aufwandskonto |
|---|---|---|
| **Weg 1** | [[78.500,00]] € | 1.500,00 € |
| **Weg 2** | [[80.000,00]] € | 0,00 € |

**b)** Richtig ist [[Weg 2]]. Nur dort stehen die vollen AK ① auf dem Konto.

Ohne die Lieferung könnte Saitgig mit der Fräse nichts anfangen. Deshalb gehört die Fracht zu ihrem Wert.

### Lösung 2.5.3 Der Entwurf

[[Die Umsatzsteuer gehört nicht zu den AK, denn Saitgig bekommt sie als Vorsteuer zurück.]]

**Das muss drinstehen:** Auf `0700 MA` steht zu viel, nämlich auch die Umsatzsteuer von 15.200,00 €. Oder: Die Zeile `2600 VORST` fehlt.

### Lösung 2.5.4 Buchungssatz

```buchung
0700 MA | 80.000,00
2600 VORST | 15.200,00
an 4400 VE | 95.200,00
```

**Prüfe:** Soll und Haben müssen gleich groß sein: 80.000,00 + 15.200,00 = 95.200,00 €.

**Typische Fehler:** Hast du die Fracht auf ein eigenes Konto gebucht? Schau noch einmal auf Aylins Regel. Hast du `2800 BK` im Haben? Auf der Rechnung steht ein Zahlungsziel von 30 Tagen. Bezahlt wird also erst später.

### Lösung 2.5.5 Anlagenkarte

- Konto: nicht `0870 BGA`, sondern [[0700 MA]]. Eine Fräse ist eine Maschine und kein Möbelstück.
- Anschaffungskosten: nicht 95.200,00 €, sondern [[80.000,00 €]]. Auf der Karte steht derselbe Betrag wie auf `0700 MA`, also ohne Umsatzsteuer.

Alle anderen Einträge stimmen.
