# Hilfen

### Hilfe 2.8.1 Ordnen

Fang mit der Lampe an, sie ist am billigsten. Schreibe die Kontonummer direkt unter den Preis.

### Hilfe 2.8.2 Grenzen finden

Suche in deiner Reihe zwei Nachbarn, die fast gleich viel kosten, aber auf verschiedenen Konten stehen. Das kommt zweimal vor.

### Hilfe 2.8.3 Der Preis, der zählt

1. Bei A sind 821,10 € genau 119 %. Gesucht sind 100 %. Beispiel mit anderen Zahlen: \frac{238,00 · 100}{119} = 200,00 €.
2. Bei B teilst du durch die Zahl der Hocker.
3. Bei C ziehst du 10 % von 850,00 € ab. Erst danach kommt die Fracht dazu.

### Hilfe 2.8.4 GWG abschließen

Alles, was im Soll steht, wird abgeschrieben. Danach ist das Konto leer. Der Buchungssatz ist gebaut wie bei der CNC-Fräse: Aufwandskonto an Anlagekonto.

### Hilfe 2.8.5 Zwei Geräte im Dezember

Schau zuerst, welches Gerät unter der Grenze von 800,00 € liegt. Beim anderen zählt nur ein Monat von zwölf.

# Lösungen

### Lösung 2.8.1 Geordnete Preise

| Preis in € | [[180,00]] | [[250,00]] | [[251,00]] | [[540,00]] | [[800,00]] | [[801,00]] |
|---|---|---|---|---|---|---|
| Konto | [[6800]] | [[6800]] | [[0890]] | [[0890]] | [[0890]] | [[0870]] |

### Lösung 2.8.2 Zwei Grenzen

| Preis netto für ein Stück | Grenze in € | Konto |
|---|---|---|
| bis | [[250,00]] | `6800 BMK` |
| darüber, bis | [[800,00]] | `0890 GWG` |
| noch teurer | – | normales Konto der Anlage |

250,00 € und 251,00 € stehen auf verschiedenen Konten, ebenso 800,00 € und 801,00 €. Genau 250,00 € gehört noch zu den Kleingütern, genau 800,00 € noch zu den GWG.

### Lösung 2.8.3 Der Preis, der zählt

| Kauf | Rechnung | Preis, der zählt | Konto |
|---|---|---|---|
| **A** | 821,10 : 119 · 100 | [[690,00]] € | [[0890 GWG]] |
| **B** | 920,00 : 4 | [[230,00]] € | [[6800 BMK]] |
| **C** | 850,00 – 85,00 + 45,00 | [[810,00]] € | [[0870 BGA]] |

**Typische Fehler:** Hast du bei A und B ein normales Anlagekonto? Dann hast du bei A die Umsatzsteuer nicht herausgerechnet und bei B alle vier Hocker zusammen genommen. Hast du bei C 765,00 € und `0890 GWG`? Dann fehlt die Fracht. Sie gehört zu den Anschaffungskosten und hebt den Schrank über die Grenze.

Hast du bei A 665,09 €? Dann hast du 19 % von 821,10 € abgezogen. Die 19 % beziehen sich aber auf den Preis ohne Umsatzsteuer.

### Lösung 2.8.4 GWG abschließen

**a)** 540,00 + 800,00 + 251,00 = [[1.591,00]] €

```tkonto
titel: 0890 GWG
soll: 4400 VE | 540,00
soll: 2800 BK | 800,00
soll: 2880 KA | 251,00
haben: 6540 ABGWG | 1.591,00
summe: ja
```

**b)**

```buchung
6540 ABGWG | 1.591,00
an 0890 GWG | 1.591,00
```

**Typischer Fehler:** `6520 ABSA` statt `6540 ABGWG`. Für GWG gibt es ein eigenes Konto. In der Prüfung zeigt dir oft nur das Konto `0890 GWG` in der Aufgabe, dass du `6540 ABGWG` brauchst.

### Lösung 2.8.5 Zwei Geräte im Dezember

**A** Der Schwingschleifer ist ein GWG. Er wird im Jahr des Kaufs ganz abgeschrieben: [[780,00]] €

**B** Die Poliermaschine kostet mehr als 800,00 €. Sie kommt auf `0700 MA`.

Volles Jahr: 960,00 : 8 = 120,00 €

Nur der Dezember zählt: \frac{120,00 · 1}{12} = [[10,00]] €

Das billigere Gerät bringt in diesem Jahr also viel mehr Aufwand. Die übrigen 950,00 € der Poliermaschine folgen in den nächsten Jahren.

**Typischer Fehler:** 65,00 € bei A. Für GWG zählst du keine Monate.
