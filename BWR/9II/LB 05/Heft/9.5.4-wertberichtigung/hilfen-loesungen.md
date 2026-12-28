# Hilfen

### Hilfe 5.4.2 Drei Schätzungen

- Im Bruttobetrag stecken 119 %. Teile durch 1,19, dann hast du 100 %, also den Nettobetrag.
- Rechne dann: Nettobetrag · geschätzter Ausfall : 100.

### Hilfe 5.4.3 Wie beim Ausfall?

- a) Woher kommt der Betrag: aus einem beendeten Verfahren oder von Miriam?
- b) Was wäre, wenn Hollerbach doch zahlt und die Forderung schon gelöscht ist?
- c) Lies die drei Regeln zur Umsatzsteuer nacheinander. Welche passt zu deiner Antwort aus a)?

### Hilfe 5.4.4 Die Schätzung buchen

- Du brauchst zwei Konten: eines für den Aufwand und den Gegenposten.
- Aufwendungen stehen immer auf derselben Seite. Auf welcher Seite der Gegenposten steht, zeigt das Bild darüber.

### Hilfe 5.4.6 Welche Forderungen zählen?

- Diese drei Fragen trennen die beiden Wertberichtigungen:

| | Einzelwertberichtigung | Pauschalwertberichtigung |
|---|---|---|
| Welche Forderungen? | zweifelhafte | einwandfreie |
| Einzeln oder zusammen? | jeder Kunde einzeln | alle zusammen |
| Welches Konto? | `3670 EWB` | `3680 PWB` |

- b) Überlege, was mit Hollerbachs Forderung in Aufgabe 5.4.4 schon passiert ist.

### Hilfe 5.4.9 Was hat sich geändert?

- a) Sieh dir deine beiden Buchungssätze an. Welche Konten kommen darin vor?
- b) Welches Konto in den Buchungssätzen ist ein Aufwandskonto? Was macht ein Aufwand mit dem Gewinn?

# Lösungen

### Lösung 5.4.1 Der schlimmste Fall

Hollerbach schuldet 5.950,00 € brutto. Angenommen wird, dass er sicher gar nichts zahlt.

**a)** 5.950,00 : 1,19 = [[5.000,00]] €

**b)** [[Bei einem Ausfall wird die Umsatzsteuer korrigiert. Verloren ist nur der Nettobetrag.]]

**Das muss drinstehen:** Die 950,00 € Umsatzsteuer sind nicht verloren.

**Typischer Fehler:** 19 % von 5.950,00 € abgezogen. Der Bruttobetrag ist aber 119 %, nicht 100 %.

### Lösung 5.4.2 Drei Schätzungen

Zuerst wird der Nettobetrag berechnet (brutto : 1,19), davon der geschätzte Ausfall.

> [!RECHNUNG|zusammen|klasse=werte]
> | Kunde | brutto | netto | geschätzter Ausfall | Rechnung | in € |
> |---|---|---|---|---|---|
> | Hollerbach | 5.950,00 | [[5.000,00]] | 60 % | 5.000,00 · 60 : 100 | [[3.000,00]] |
> | Taktstrich | 19.040,00 | [[16.000,00]] | 25 % | 16.000,00 · 25 : 100 | [[4.000,00]] |
> | Zirngibl | 3.570,00 | [[3.000,00]] | 90 % | 3.000,00 · 90 : 100 | [[2.700,00]] |
> | **Summe** ① | 28.560,00 | | | | [[9.700,00]] |

**Typischer Fehler:** die Prozente vom Bruttobetrag berechnet. Dann käme für Hollerbach 3.570,00 € heraus. Darin steckt Umsatzsteuer, die Jakob nicht verlieren kann.

### Lösung 5.4.3 Wie beim Ausfall?

Aylins Vorschlag war: buchen wie einen Ausfall, also `6950 ABFO` und `4800 UST` an `2470 ZWFO`.

**a)** [[Nein, der Verlust ist nur geschätzt.]]

**b)** [[Nein, Hollerbach schuldet das Geld weiter und zahlt vielleicht doch.]]

**c)** [[Regel Nr. 3: Die Umsatzsteuer nicht anfassen.]] Es steht kein Verlust fest, und es kommt auch kein abgeschriebenes Geld.

**Das muss drinstehen:** a) nein, nur geschätzt. b) nein, die Schuld besteht weiter. c) Regel Nr. 3, `4800 UST` bleibt unverändert.

Aylins Vorschlag passt also nicht. `4800 UST` und `2470 ZWFO` bleiben, wie sie sind.

### Lösung 5.4.4 Die Einzelwertberichtigung buchen

Die geschätzten Ausfälle der drei Kunden betragen zusammen 9.700,00 € ①.

```buchung luecke
6950 ABFO | 9.700,00
an 3670 EWB | 9.700,00
```

Der Aufwand steht im Soll, der Gegenposten im Haben.

**Typischer Fehler:** `4800 UST` mitgebucht. Bei einer Schätzung bleibt die Umsatzsteuer stehen.

### Lösung 5.4.5 Zwei frühere Jahre

**a)**

> [!RECHNUNG|zusammen|klasse=werte]
> | | einwandfreie Forderungen (netto) | davon später ausgefallen |
> |---|---|---|
> | 31.12.{{GJ-3}} | 90.000,00 € | 810,00 € |
> | 31.12.{{GJ-2}} | 110.000,00 € | 1.190,00 € |
> | **zusammen** | [[200.000,00 €]] | [[2.000,00 €]] |

**b)** \frac{2.000,00 · 100 %}{200.000,00} = [[1]] %

**c)** [[Niemand weiß, welcher einwandfreie Kunde später nicht zahlt.]]

**Das muss drinstehen:** Bei einwandfreien Kunden gibt es kein Anzeichen, wer ausfällt. Man weiß nur, dass es einen kleinen Teil treffen wird.

### Lösung 5.4.6 Die Pauschalwertberichtigung berechnen

Alle Forderungen: 171.360,00 €, davon zweifelhaft: 28.560,00 €, Prozentsatz: 1 %.

**a)**

> [!RECHNUNG|zusammen|klasse=geld]
> | | | |
> |---|---|---|
> | | alle Forderungen (brutto) | 171.360,00 € |
> | – | zweifelhafte Forderungen (brutto) | [[28.560,00 €]] |
> | = | einwandfreie Forderungen (brutto) | [[142.800,00 €]] |
> | | netto: 142.800,00 : 1,19 | [[120.000,00 €]] |
> | | PWB ②: 120.000,00 · 1 : 100 | [[1.200,00 €]] |

**b)** [[Sie sind schon einzeln berichtigt und würden sonst zweimal berichtigt.]]

**Das muss drinstehen:** schon einzeln berichtigt, sonst doppelt.

**Typische Fehler:** 1 % vom Bruttobetrag berechnet (1.428,00 €) oder die zweifelhaften Forderungen nicht abgezogen (1.440,00 €).

### Lösung 5.4.7 Die Pauschalwertberichtigung buchen

Die Pauschalwertberichtigung ② beträgt 1.200,00 €.

```buchung luecke
6950 ABFO | 1.200,00
an 3680 PWB | 1.200,00
```

Auch hier ist der Verlust nur geschätzt. Deshalb kommt `4800 UST` nicht vor.

### Lösung 5.4.8 Der Wert der Forderungen

> [!RECHNUNG|zusammen|klasse=geld]
> | | | |
> |---|---|---|
> | | alle Forderungen | 171.360,00 € |
> | – | Einzelwertberichtigung ① | [[9.700,00 €]] |
> | – | Pauschalwertberichtigung ② | [[1.200,00 €]] |
> | = | **Wert der Forderungen** | [[160.460,00 €]] |

Miriam hat recht: Die Forderungen sind weniger wert als 171.360,00 €.

### Lösung 5.4.9 Was hat sich geändert?

Gebucht wurden 9.700,00 € Einzelwertberichtigung und 1.200,00 € Pauschalwertberichtigung.

**a)** [[Nein. Die Berichtigungen stehen auf eigenen Konten, `3670 EWB` und `3680 PWB`.]]

**Das muss drinstehen:** nein, und die eigenen Konten.

**b)** 9.700,00 + 1.200,00 = [[10.900,00]] €

`6950 ABFO` ist ein Aufwandskonto. Jeder Aufwand macht den Gewinn kleiner.
