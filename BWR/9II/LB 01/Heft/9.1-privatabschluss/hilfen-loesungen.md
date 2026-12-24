# Hilfen

### Hilfe 1.7.2 Das Privatkonto füllen

- Frage bei jeder Zeile: Nimmt Jakob etwas heraus (Entnahme) oder gibt er etwas hinein (Einlage)?
- Entnahmen stehen im **Soll**, Einlagen im **Haben**.
- Das Gegenkonto siehst du in der Spalte „Weg“: Bank ist `2800 BK`, Kasse ist `2880 KA`, Fuhrpark ist `0840 FP`.
- Zur Kontrolle: Links stehen fünf Beträge, rechts zwei.

### Hilfe 1.7.4 Wohin mit dem Saldo?

- `8020 GUV` sammelt Aufwendungen und Erträge. Daraus ergibt sich, wie **erfolgreich** das Unternehmen war.
- `8010 SBK` ist das Schlussbilanzkonto. Dorthin gehen nur die Hauptkonten, die auch in der Bilanz stehen.
- Schau dir die Nummer an: 300**1** gehört zu 300**0**.

### Hilfe 1.7.5 Der Buchungssatz

Der Saldo steht bei `3001 P` im **Haben**. Also steht `3001 P` auch im Buchungssatz im Haben, hinter dem „an“. Das andere Konto steht im Soll.

### Hilfe 1.7.6 Das Eigenkapitalkonto

1. Ein Gewinn erhöht das Eigenkapital. Mehrungen stehen bei `3000 EK` im Haben.
2. Die Entnahmen waren größer als die Einlagen. Das Privatkonto verringert das Eigenkapital, also Soll.
3. Rechne die größere Seite zusammen. Schreibe diese Summe unter **beide** Seiten.
4. Der Schlussbestand ist das, was auf der kleineren Seite noch fehlt.

### Hilfe 1.7.8 Untereinander rechnen

Frage bei jeder Zeile: Wird das Eigenkapital dadurch größer (+) oder kleiner (–)? Die Summen der Entnahmen und der Einlagen stehen in Aufgabe 1.7.3.

### Hilfe 1.7.9 Die Einlagen sind größer

1. Einlagen: neue Erbschaft und Kastenwagen zusammenzählen.
2. Welche Seite ist jetzt größer? Der Saldo steht auf der **kleineren**.
3. Steht der Saldo bei `3001 P` im Soll, steht `3001 P` auch im Buchungssatz im Soll.
4. Sind die Einlagen größer, erhöht das Privatkonto das Eigenkapital. Zähle den Saldo dazu.

### Hilfe 1.7.10 Rückwärts rechnen

Gesucht ist nur der **Gewinn**. Die Entnahmen haben das Eigenkapital gesenkt, sind aber kein Aufwand. Mach das rückgängig. Die Einlage hat das Eigenkapital erhöht, ist aber kein Ertrag. Mach auch das rückgängig.

Du rechnest also von unten nach oben und drehst jedes Vorzeichen um.

# Lösungen

### Lösung 1.7.1 Was Jakob erwartet

Erwartet: [[312.000,00 + 100.000,00]] = [[412.000,00]] €

Es fehlen: 412.000,00 – 377.000,00 = [[35.000,00]] €

### Lösung 1.7.2 Das Privatkonto

So sieht das Konto aus, wenn du auch Aufgabe 1.7.5 erledigt hast. Die Zeile `3000 EK` und die Summen kommen erst dort dazu.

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

Die Reihenfolge der Zeilen ist egal. Wichtig ist die Seite.

**Typische Fehler:** Erbschaft im Soll, weil bei der Bank ein Eingang links steht. Du bist hier aber auf dem **Privatkonto**, da stehen Einlagen rechts. Oder beim Geburtstagsgeld `2800 BK` statt `2880 KA`: Bargeld kommt aus der Kasse.

### Lösung 1.7.3 Der Saldo

Entnahmen: 27.000,00 + 21.000,00 + 10.800,00 + 500,00 + 200,00 = [[59.500,00]] €

Einlagen: 20.000,00 + 4.500,00 = [[24.500,00]] €

Saldo: 59.500,00 – 24.500,00 = [[35.000,00]] €

Der Saldo ist [[genauso groß]] wie der Betrag, der Jakob fehlt. Er hat 35.000,00 € mehr entnommen als eingelegt.

### Lösung 1.7.4 Wohin mit dem Saldo?

- Nicht auf `8020 GUV`, da Privates kein [[Erfolg]] des Unternehmens ist.
- Nicht direkt auf `8010 SBK`, da `3001 P` nur ein [[Unterkonto]] ist.
- Sondern auf [[3000 EK]], denn dazu gehört das Privatkonto.

### Lösung 1.7.5 Das Privatkonto abschließen

```buchung luecke
3000 EK | 35.000,00
an 3001 P | 35.000,00
```

Im Konto steht der Saldo mit `3000 EK` in der freien Zeile im Haben. Auf beiden Seiten ist die Summe 59.500,00 €.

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
> | | Eigenkapital im Jahr {{GJ}} | € |
> |---|---|---|
> | | Eigenkapital am 01.01. | 312.000,00 |
> | [[+]] | Gewinn | [[100.000,00]] |
> | [[–]] | Entnahmen | [[59.500,00]] |
> | [[+]] | Einlagen | [[24.500,00]] |
> | **=** | **Eigenkapital am 31.12.** | [[377.000,00]] |

Eigenkapitalveränderung: [[377.000,00 – 312.000,00]] = [[65.000,00]] €. Das Eigenkapital ist [[gestiegen]].

**Warum gestiegen?** Das Privatkonto verringert es um 35.000,00 €, der Gewinn erhöht es aber um 100.000,00 €. Zusammen ergibt das 65.000,00 € mehr.

Bei Entnahmen und Einlagen kommen die **ganzen Summen** hin, nicht der Saldo. Wer nur den Saldo nimmt, zieht einmal 35.000,00 € ab. Das Ergebnis ist dasselbe.

### Lösung 1.7.9 Die Einlagen sind größer

Einlagen: 71.000,00 + 4.500,00 = [[75.500,00]] €

Saldo: 75.500,00 – 59.500,00 = [[16.000,00]] €

```tkonto luecke
titel: 3001 P
soll: Entnahmen | 59.500,00
haben: Einlagen | 75.500,00
saldo: 3000 EK
```

```buchung luecke
3001 P | 16.000,00
an 3000 EK | 16.000,00
```

Eigenkapital am 31.12.: [[312.000,00 + 100.000,00 + 16.000,00]] = [[428.000,00]] €

**Typische Fehler:** Kastenwagen vergessen, dann kommen 11.500,00 € Saldo heraus. Oder den Buchungssatz aus Fall 1 abgeschrieben: Jetzt erhöht das Privatkonto das Eigenkapital, also steht `3000 EK` im Haben.

### Lösung 1.7.10 Der Gewinn des Ladens

**a)** 195.000,00 – 180.000,00 = [[15.000,00]] €

**b)** [[dazurechnen]]\
[[15.000,00 + 40.000,00]] = [[55.000,00]] €

Die Entnahmen haben das Eigenkapital verkleinert. Sie sind aber kein Aufwand und haben mit dem Erfolg nichts zu tun. Deshalb rechnest du sie wieder dazu.

**c)** [[abziehen]]\
[[55.000,00 – 30.000,00]] = [[25.000,00]] € Gewinn

**Probe vorwärts:** 180.000,00 + 25.000,00 – 40.000,00 + 30.000,00 = 195.000,00 €

**Typische Fehler:** Hast du 5.000,00 € heraus? Dann hast du die Vorzeichen nicht umgedreht. Hast du 15.000,00 € als Gewinn genommen? Das ist nur die Veränderung des Eigenkapitals, darin stecken auch Entnahmen und Einlagen.
