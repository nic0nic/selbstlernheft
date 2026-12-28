# Hilfen

### Hilfe 1.7.2 Das Privatkonto füllen

- Frage bei jeder Zeile: Nimmt Jakob etwas heraus (Entnahme) oder gibt er etwas hinein (Einlage)?
- Entnahmen stehen im **Soll**, Einlagen im **Haben**.
- Das Gegenkonto siehst du in der Spalte „Weg“: Bank ist `2800 BK`, Kasse ist `2880 KA`, Fuhrpark ist `0840 FP`.
- Zur Kontrolle: Links stehen danach fünf Beträge, rechts zwei. Die dritte Zeile rechts und die Summen füllst du erst in Aufgabe 1.7.5.

### Hilfe 1.7.4 Wohin mit dem Saldo?

- Auf `8020 GUV` kommen nur Aufwendungen und Erträge. Ist Privates ein Aufwand? Schau in den Merkkasten von Abschnitt 1.6.
- Auf `8010 SBK` gehen nur die Hauptkonten, die auch in der Bilanz stehen.
- Schau dir die Nummer an: 300**1** gehört zu 300**0**.

### Hilfe 1.7.5 Der Buchungssatz

Der Saldo steht bei `3001 P` im **Haben**. Also steht `3001 P` auch im Buchungssatz im Haben, hinter dem „an“. Das andere Konto steht im Soll.

### Hilfe 1.7.6 Das Eigenkapitalkonto

1. Ein Gewinn erhöht das Eigenkapital. Mehrungen stehen bei `3000 EK` im Haben.
2. Die Entnahmen waren größer als die Einlagen. Das Privatkonto verringert das Eigenkapital, also Soll.
3. Rechne die größere Seite zusammen. Schreibe diese Summe auf **beiden** Seiten unter den Summenstrich.
4. Der Schlussbestand ist das, was auf der kleineren Seite noch fehlt.

### Hilfe 1.7.8 Untereinander rechnen

Frage bei jeder Zeile: Wird das Eigenkapital dadurch größer (+) oder kleiner (–)? ② ist die Summe der Entnahmen, ③ die Summe der Einlagen. Beide hast du in Aufgabe 1.7.3 berechnet.

### Hilfe 1.7.9 Die Einlagen sind größer

1. Welche Seite ist jetzt größer? Der Saldo steht auf der **kleineren**. Er ist der Unterschied zwischen 35.000,00 € und 14.400,00 €.
2. Das Gegenkonto ist dasselbe wie in Aufgabe 1.7.5.
3. Steht der Saldo bei `3001 P` im Soll, steht `3001 P` auch im Buchungssatz im Soll.

### Hilfe 1.7.10 Der Gewinn fehlt

1. Wie hoch war das Eigenkapital, **bevor** die Einlagen dazukamen? 195.000,00 – 30.000,00 = 165.000,00 €
2. Wie hoch wäre es, wenn sie nichts entnommen hätte? Zähle die Entnahmen wieder dazu.
3. Jetzt fehlt nur noch ein Schritt: Wie viel ist das mehr als am 01.01.?

# Lösungen

### Lösung 1.7.1 Was Jakob erwartet

> [!RECHNUNG|zusammen|klasse=geld]
> | | Jakobs Rechnung | € |
> |---|---|---|
> | | Eigenkapital am 01.01. | 312.000,00 |
> | + | Gewinn | 100.000,00 |
> | **=** | **So viel erwartet Jakob.** | [[412.000,00]] |
> | – | So viel schreibt Miriam in die Bilanz. | 377.000,00 |
> | **=** | **So viel fehlt ihm.** ① | [[35.000,00]] |

### Lösung 1.7.2 Das Privatkonto

```tkonto luecke
titel: 3001 P
soll: 2800 BK | 27.000,00
soll: 2800 BK | 21.000,00
soll: 2800 BK | 10.800,00
soll: 2800 BK | 500,00
soll: 2880 KA | 200,00
haben: 2800 BK | 20.000,00
haben: 0840 FP | 4.500,00
```

Die Reihenfolge der Zeilen ist egal. Wichtig ist die Seite.

**Typische Fehler:** Erbschaft im Soll, weil bei der Bank ein Eingang links steht. Du bist hier aber auf dem **Privatkonto**, da stehen Einlagen rechts. Oder beim Geburtstagsgeld `2800 BK` statt `2880 KA`: Bargeld kommt aus der Kasse.

### Lösung 1.7.3 Der Saldo

> [!RECHNUNG|zusammen|klasse=geld]
> | | Konto `3001 P` | € |
> |---|---|---|
> | | Summe der Entnahmen (Soll) ② | [[59.500,00]] |
> | – | Summe der Einlagen (Haben) ③ | [[24.500,00]] |
> | **=** | **Saldo** ④ | [[35.000,00]] |

Entnahmen: 27.000,00 + 21.000,00 + 10.800,00 + 500,00 + 200,00 = 59.500,00 €\
Einlagen: 20.000,00 + 4.500,00 = 24.500,00 €

Jakob hat 35.000,00 € mehr entnommen als eingelegt. Genau dieser Betrag fehlt ihm in Aufgabe 1.7.1.

### Lösung 1.7.4 Wohin mit dem Saldo?

Richtig ist die **zweite** Antwort: [[auf 3000 EK, da 3001 P ein Unterkonto davon ist]].

**Warum die anderen falsch sind:** Entnahmen sind kein Aufwand, deshalb haben sie auf `8020 GUV` nichts zu suchen. Auf `8010 SBK` kommen nur Hauptkonten. Ein Unterkonto wird immer zuerst über sein Hauptkonto abgeschlossen. Das kennst du schon, zum Beispiel von `6001 BZKR` und `6000 AWR`.

### Lösung 1.7.5 Das Privatkonto abschließen

```buchung luecke
3000 EK | 35.000,00
an 3001 P | 35.000,00
```

So sieht das abgeschlossene Konto aus. Der Saldo steht im Haben, weil dort 35.000,00 € fehlen. Danach haben beide Seiten dieselbe Summe.

```tkonto luecke
titel: 3001 P
soll: 2800 BK | 27.000,00
soll: 2800 BK | 21.000,00
soll: 2800 BK | 10.800,00
soll: 2800 BK | 500,00
soll: 2880 KA | 200,00
haben: 2800 BK | 20.000,00
haben: 0840 FP | 4.500,00
saldo: 3000 EK
```

**Typischer Fehler:** Buchungssatz umgedreht. Mach die Probe: Jakob hat mehr entnommen als eingelegt. Das Privatkonto verringert sein Eigenkapital. Eine Minderung steht bei `3000 EK` im Soll.

### Lösung 1.7.6 Das Konto Eigenkapital

```tkonto luecke
titel: 3000 EK
soll: 3001 P | 35.000,00
soll: 8010 SBK | 377.000,00
haben: AB | 312.000,00
haben: 8020 GUV | 100.000,00
saldo: SB
```

Größere Seite: 312.000,00 + 100.000,00 = 412.000,00 €

Schlussbestand: 412.000,00 – 35.000,00 = [[377.000,00]] €

**Typischer Fehler:** Hast du 447.000,00 € heraus? Dann steht `3001 P` bei dir im Haben. Entnahmen machen das Eigenkapital aber kleiner.

### Lösung 1.7.7 Zwei Buchungssätze

**a)** Gewinn

```buchung luecke
8020 GUV | 100.000,00
an 3000 EK | 100.000,00
```

**b)** Abschluss des Eigenkapitals

```buchung luecke
3000 EK | 377.000,00
an 8010 SBK | 377.000,00
```

Der Schlussbestand steht im Konto `3000 EK` im Soll. Deshalb steht `3000 EK` auch im Buchungssatz im Soll.

**Typischer Fehler:** bei b) 312.000,00 € oder 412.000,00 € gebucht. In die Schlussbilanz kommt der **Schlussbestand**, nicht der Anfangsbestand oder die Kontosumme.

### Lösung 1.7.8 Dieselbe Rechnung untereinander

> [!RECHNUNG|zusammen|klasse=geld]
> | | a) Eigenkapital im Jahr {{GJ}} | € |
> |---|---|---|
> | | Eigenkapital am 01.01. | 312.000,00 |
> | [[+]] | Gewinn | 100.000,00 |
> | [[–]] | Entnahmen ② aus Aufgabe 1.7.3 | [[59.500,00]] |
> | [[+]] | Einlagen ③ aus Aufgabe 1.7.3 | [[24.500,00]] |
> | **=** | **Eigenkapital am 31.12.** ⑤ | [[377.000,00]] |

> [!RECHNUNG|zusammen|klasse=geld]
> | | b) Veränderung | € |
> |---|---|---|
> | | Eigenkapital am 31.12. ⑤ | [[377.000,00]] |
> | – | Eigenkapital am 01.01. | 312.000,00 |
> | **=** | **Eigenkapitalveränderung** | [[65.000,00]] |

Das Eigenkapital ist [[gestiegen]], da das Ergebnis positiv ist.

**Warum gestiegen?** Das Privatkonto verringert es um 35.000,00 €, der Gewinn erhöht es aber um 100.000,00 €. Zusammen ergibt das 65.000,00 € mehr.

Bei Entnahmen und Einlagen kommen die **ganzen Summen** hin, nicht der Saldo. Wer nur den Saldo nimmt, zieht einmal 35.000,00 € ab. Das Ergebnis ist dasselbe.

### Lösung 1.7.9 Die Einlagen sind größer

**a)** Saldo: 35.000,00 – 14.400,00 = [[20.600,00]] €

```tkonto luecke
titel: 3001 P
soll: Entnahmen | 14.400,00
haben: Einlagen | 35.000,00
saldo: 3000 EK
```

**b)** Buchungssatz:

```buchung luecke
3001 P | 20.600,00
an 3000 EK | 20.600,00
```

> [!RECHNUNG|zusammen|klasse=geld]
> | | c) Werkstatt | € |
> |---|---|---|
> | | Eigenkapital am 01.01. | 25.000,00 |
> | + | Gewinn | 8.000,00 |
> | – | Entnahmen | 14.400,00 |
> | + | Einlagen | 35.000,00 |
> | **=** | **Eigenkapital am 31.12.** | [[53.600,00]] |

**Das fällt auf:** Das Eigenkapital ist um 28.600,00 € gestiegen, der Gewinn beträgt aber nur 8.000,00 €. Der größte Teil kommt von den Einlagen. Kurz nach der Gründung ist das oft so.

**Typischer Fehler:** den Buchungssatz aus Aufgabe 1.7.5 abgeschrieben. Hier erhöht das Privatkonto das Eigenkapital, also steht `3000 EK` im Haben.

### Lösung 1.7.10 Der Gewinn des Ladens

> [!RECHNUNG|zusammen|klasse=geld]
> | | Laden | € |
> |---|---|---|
> | | Eigenkapital am 01.01. | 180.000,00 |
> | + | Gewinn | [[25.000,00]] |
> | – | Entnahmen | 40.000,00 |
> | + | Einlagen | 30.000,00 |
> | **=** | **Eigenkapital am 31.12.** | 195.000,00 |

Von unten nach oben: [[195.000,00 – 30.000,00 + 40.000,00 – 180.000,00 = 25.000,00 €]]

**Warum das stimmt:** Einlagen vergrößern das Eigenkapital, sind aber kein Ertrag. Entnahmen verkleinern das Eigenkapital, sind aber kein Aufwand. Erst wenn beides herausgerechnet ist, bleibt der Gewinn.

**Probe:** 180.000,00 + 25.000,00 – 40.000,00 + 30.000,00 = 195.000,00 €

**Typische Fehler:** Hast du 5.000,00 € heraus? Dann hast du die Einlagen dazugezählt und die Entnahmen abgezogen. Hast du 15.000,00 € heraus? Das ist nur die Veränderung des Eigenkapitals, darin stecken auch Entnahmen und Einlagen.
