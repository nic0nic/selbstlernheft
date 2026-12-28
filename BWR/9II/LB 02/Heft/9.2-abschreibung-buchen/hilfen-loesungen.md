# Hilfen

### Hilfe 2.7.1 Welche Seite?

Aktive Bestandskonten haben den Anfangsbestand im Soll. Dort nehmen sie auch zu. Auf welcher Seite nehmen sie dann ab?

### Hilfe 2.7.2 Buchungssatz

Schreibe zuerst das Konto auf, das du im Soll angekreuzt hast. Nach „an“ kommt das Konto, das im Haben steht.

### Hilfe 2.7.3 Vier Konten

1. Vor den Betrag kommt immer das Gegenkonto, also das andere Konto aus dem Buchungssatz.
2. Saldo von `0700 MA`: Zähle das Soll zusammen und ziehe beide Abschreibungen ab.
3. Der Saldo steht auf dem Konto selbst auf der kleineren Seite. Auf `8010 SBK` oder `8020 GUV` steht er auf der anderen Seite.

### Hilfe 2.7.5 Letzte Abschreibung

Überlege zuerst, welcher Wert danach noch in den Büchern stehen soll: 1,00 € oder 0,00 €?

# Lösungen

### Lösung 2.7.1 Welche Seite?

| Das passiert | Seite |
|---|---|
| Der Bestand auf `0700 MA` wird kleiner. | [[Haben]] |
| Auf einem Aufwandskonto kommt ein Aufwand dazu. | [[Soll]] |

### Lösung 2.7.2 Buchungssatz

```buchung
6520 ABSA | 12.000,00
an 0700 MA | 12.000,00
```

Die 12.000,00 € sind ①.

**Typische Fehler:** Hast du die Konten vertauscht? Dann wäre die Fräse mehr wert statt weniger. Hast du 68.000,00 € gebucht? Das ist der Wert, der übrig bleibt, nicht der Verlust. Vorsteuer gibt es hier nicht, denn Saitgig kauft ja nichts.

### Lösung 2.7.3 Vier Konten

```tkonto
titel: 0700 MA
soll: AB | 260.000,00
soll: 4400 VE | 80.000,00
haben: 6520 ABSA | 48.000,00
haben: 6520 ABSA | 12.000,00
haben: 8010 SBK | 280.000,00
summe: ja
---
titel: 6520 ABSA
soll: 0700 MA | 48.000,00
soll: mehrere | 30.000,00
soll: 0700 MA | 12.000,00
haben: 8020 GUV | 90.000,00
summe: ja
```

```tkonto
titel: 8010 SBK
soll: 0700 MA | 280.000,00
---
titel: 8020 GUV
soll: 6520 ABSA | 90.000,00
```

**a)** 12.000,00 € ist die Abschreibung ① aus Aufgabe 2.7.2.

**b)** Soll: 260.000,00 + 80.000,00 = [[340.000,00]] €

Saldo: 340.000,00 – 48.000,00 – 12.000,00 = [[280.000,00]] € ②

Davon entfallen auf die CNC-Fräse 80.000,00 – 12.000,00 = 68.000,00 €.

**c)** 48.000,00 + 30.000,00 + 12.000,00 = [[90.000,00]] €

**Prüfe:** Auf jedem Konto sind beide Seiten gleich groß, bei `0700 MA` 340.000,00 €.

### Lösung 2.7.4 Abschluss

**a)**

```buchung
8020 GUV | 90.000,00
an 6520 ABSA | 90.000,00
```

**b)**

```buchung
8010 SBK | 280.000,00
an 0700 MA | 280.000,00
```

**Typische Fehler:** bei a) 12.000,00 € oder bei b) 68.000,00 €. Das sind nur die Beträge der CNC-Fräse. Ein Konto schließt du immer mit seinem ganzen Saldo ab.

### Lösung Z 2.7.4 Eine Fräse für 1,00 €

Richtig ist die **zweite** Antwort: [[So sieht man in den Büchern, dass Saitgig sie noch besitzt und nutzt.]]

Mit dem echten Verkaufspreis hat der eine Euro nichts zu tun. Er bleibt so lange stehen, bis Saitgig die Fräse abgibt.

### Lösung 2.7.5 Letzte Abschreibung

| | Saitgig nutzt sie weiter | Saitgig nutzt sie nicht mehr |
|---|---|---|
| letzter Restbuchwert | 4.000,00 € | 4.000,00 € |
| letzte Abschreibung | [[3.999,00]] € | [[4.000,00]] € |
| Wert danach | [[1,00]] € | [[0,00]] € |

4.000,00 – 1,00 = 3.999,00 €

**Woher kommen die 4.000,00 €?** Die Fräse wurde im April gekauft. Im ersten Jahr zählen nur neun Monate. Die restlichen drei folgen im letzten Jahr: \frac{16.000,00 · 3}{12} = 4.000,00 €.

**Gut zu wissen:** In der Prüfung kann stehen, die Nutzungsdauer sei „gesetzlich vorgeschrieben“ und stehe in den AfA-Tabellen. Gemeint sind die Tabellen, nach denen sich das Finanzamt richtet. Genau genommen sind sie eine Vorgabe der Finanzverwaltung und kein Gesetz. Im Lösungsvorschlag zu AP 2025 NT 2.2.2 gilt der Satz als richtig.
