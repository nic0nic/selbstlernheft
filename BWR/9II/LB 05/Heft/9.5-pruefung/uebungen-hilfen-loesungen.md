# Hilfen

# Lösungen

### Lösung 5.7.1 Aussagen zum Beleg (2 P)

[[Falsch ist Aussage C.]] (1 P)\
[[Den Rabatt bekommt Zwiesler immer, er ist schon abgezogen. Nur das Skonto von 2 % gibt es für die Zahlung innerhalb von 10 Tagen.]] (1 P)

Bei der Berichtigung zählt, dass der Rabatt nicht von der Zahlung abhängt. „Aussage C stimmt nicht“ allein reicht nicht.

**Vorwissen aus der 8. Klasse:** Das Skonto gilt vom 3. bis zum 13. Februar. Am 20. Februar ist diese Frist vorbei (A stimmt). Die Umsatzsteuer rechnet man vom Nettobetrag nach dem Rabatt (B stimmt).

**So zählst du in der ganzen Prüfung:** Bei Buchungssätzen gibt es 1 Punkt je Konto, wenn Konto, Seite und Betrag stimmen. Hast du dich vorher verrechnet und dann richtig weitergemacht, zählen die folgenden Schritte trotzdem.

### Lösung 5.7.2 Die Rechnung buchen (3 P)

```buchung luecke
2400 FO | 11.305,00
an 5000 UEFE | 9.500,00
4800 UST | 1.805,00
punkte: 3
```

**Vorwissen aus der 7. und 8. Klasse:** Der Rabatt steht schon auf der Rechnung und wird nicht gebucht. Umsatzerlös ist der Warenwert nach dem Rabatt.

**Typische Fehler:**

- 10.000,00 € als Umsatzerlös gebucht, also vor dem Rabatt
- `2600 VORST` statt `4800 UST`. Vorsteuer gibt es nur beim Einkauf.

### Lösung 5.7.3 Zahlung mit Skonto (5 P)

Vom 3. bis zum 12. Februar sind es 9 Tage, das Skonto ist also erlaubt.

> [!RECHNUNG|zusammen|klasse=geld]
> | | | € |
> |---|---|---|
> | | Rechnungsbetrag (100 %) | 11.305,00 |
> | – | Bruttoskonto (2 %) | [[226,10]] |
> | **=** | **Überweisungsbetrag** (98 %), 1 P | [[11.078,90]] |

Nettoskonto: 226,10 : 1,19 = [[190,00]] €\
Umsatzsteuer im Skonto: 226,10 – 190,00 = [[36,10]] €

```buchung luecke
2800 BK | 11.078,90
5001 EBFE | 190,00
4800 UST | 36,10
an 2400 FO | 11.305,00
punkte: 4
```

**Vorwissen aus der 8. Klasse:** Kundenskonto verringert den Erlös. Es steht netto auf `5001 EBFE`. Weil Saitgig weniger einnimmt, sinkt auch die Umsatzsteuer.

**Typische Fehler:**

- 2 % von 9.500,00 € als Bruttoskonto gerechnet. Skonto zieht der Kunde vom Rechnungsbetrag ab.
- 226,10 € auf `5001 EBFE` gebucht und die Umsatzsteuer vergessen
- `6002 NR` statt `5001 EBFE`. Das ist das Konto für Nachlässe beim Einkauf von Rohstoffen.

### Lösung 5.7.4 Lohnt sich der Auftrag? (5 P)

> [!RECHNUNG|zusammen|klasse=geld]
> | | Kalkulation für eine Gitarre | € |
> |---|---|---|
> | | Listenverkaufspreis (100 %) | 380,00 |
> | – | Kundenrabatt (10 %) | [[38,00]] |
> | **=** | **Zielverkaufspreis**, 1 P | [[342,00]] |
> | – | Kundenskonto (2 % vom Zielverkaufspreis) | [[6,84]] |
> | **=** | **Barverkaufspreis**, 1 P | [[335,16]] |
> | – | Selbstkosten | 320,00 |
> | **=** | **Gewinn**, 1 P | [[15,16]] |

Gewinn in Prozent: \frac{15,16 · 100 %}{320,00} = [[4,74]] % (1 P)

[[Jakob sollte den Auftrag nicht annehmen, weil der Gewinn mit 4,74 % unter den verlangten 5 % liegt.]] (1 P)

Du kannst auch vergleichen: 5 % von 320,00 € sind 16,00 €, der Gewinn beträgt nur 15,16 €. Das gibt ebenfalls 2 Punkte. Die 40 Gitarren brauchst du nicht. Hast du alles mit 40 malgenommen, kommt derselbe Prozentsatz heraus.

**Vorwissen aus der 8. Klasse:** Das ist die Differenzkalkulation. Du rechnest vom Listenverkaufspreis abwärts, der Gewinn bleibt übrig. 100 % beim Gewinn sind immer die Selbstkosten.

**Typische Fehler:**

- Skonto vergessen. Dann kommen 6,88 % heraus und du nimmst den Auftrag zu Unrecht an.
- Rabatt und Skonto zu 12 % zusammengezählt. Das Skonto rechnet man vom Zielverkaufspreis.
- den Gewinn durch 380,00 € statt durch 320,00 € geteilt

### Lösung 5.7.5 Verzugszinsen (3 P)

Dreiklinger ist eine GmbH, also ein Unternehmen: 1,50 + 9 = [[10,50]] % (1 P)

Zinstage: 16 Tage im September und 24 Tage im Oktober, zusammen [[40]] Tage (1 P)

<p class="formel">Z = <span class="bruch"><span>17.136,00 · 10,5 · 40</span><span>100 · 360</span></span> = <span class="a">199,92</span> € (1 P)</p>

**Typische Fehler:**

- den Zuschlag für Verbraucher genommen (6,50 %, Ergebnis 123,76 €)
- 9 % vom Basiszinssatz gerechnet. Prozentpunkte werden addiert.

### Lösung 5.7.6 Die Mahnung buchen (3 P)

199,92 + 40,00 = 239,92 €

```buchung luecke
2400 FO | 239,92
an 5710 ZE | 199,92
5430 ASBE | 40,00
punkte: 3
```

Mit dem Ersatzwert 210,00 € lauten die Beträge 250,00 €, 210,00 € und 40,00 €.

**Typische Fehler:**

- die 17.136,00 € noch einmal gebucht. Sie stehen seit dem Verkauf auf `2400 FO`.
- Umsatzsteuer berechnet. Keine Lieferung, keine Umsatzsteuer.

### Lösung 5.7.7 Nach der Nachricht (2 P)

```buchung luecke
2470 ZWFO | 14.756,00
an 2400 FO | 14.756,00
punkte: 2
```

Ob das Geld kommt, ist jetzt fraglich. Deshalb zieht die ganze Forderung brutto auf das Konto für zweifelhafte Forderungen um.

**Typischer Fehler:** schon jetzt `6950 ABFO` gebucht. Ein Verlust steht noch nicht fest.

### Lösung 5.7.8 Bens Aussage (2 P)

[[Die Aussage ist falsch.]] (1 P)\
[[Das Verfahren ist erst eröffnet. Saitgig kann noch eine Insolvenzquote bekommen, der Verlust steht nicht fest. Erst dann wird die Umsatzsteuer korrigiert.]] (1 P)

Den Punkt für die Begründung bekommst du, wenn einer dieser Gedanken dasteht: Der Verlust steht noch nicht fest. Oder: Ein Teil des Geldes kann noch kommen.

### Lösung 5.7.9 Sanierung oder Liquidation (2 P)

Je Stelle 1 Punkt, zwei genügen:

- [[„Der Laden am Stadtplatz bleibt geöffnet“]]
- [[Es wird nur eine der beiden Filialen geschlossen.]]
- [[Die Miete soll sinken, das Geschäft will also Kosten sparen.]]

Bei einer Sanierung spart der Betrieb und macht weiter. Bei einer Liquidation wird er aufgelöst und alles verkauft.

**Typischer Fehler:** Zahl der Mitarbeiter oder Alter des Geschäfts genannt. Beides sagt nichts darüber, wie es weitergeht.

### Lösung 5.7.10 Das Verfahren ist beendet (5 P)

> [!RECHNUNG|zusammen|klasse=geld]
> | | Schema | € |
> |---|---|---|
> | | Forderung | 14.756,00 |
> | – | Zahlungseingang | 4.426,80 |
> | **=** | **Bruttoausfall** (119 %), 1 P | [[10.329,20]] |
> | – | Nettoausfall (10.329,20 : 1,19) | [[8.680,00]] |
> | = | Umsatzsteuer im Ausfall | [[1.649,20]] |

```buchung luecke
2800 BK | 4.426,80
6950 ABFO | 8.680,00
4800 UST | 1.649,20
an 2470 ZWFO | 14.756,00
punkte: 4
```

**Auch richtig (4 P):** zwei Buchungssätze, `2800 BK` an `2470 ZWFO` 4.426,80 € und `6950 ABFO` 8.680,00 €, `4800 UST` 1.649,20 € an `2470 ZWFO` 10.329,20 €.

**Typische Fehler:**

- 19 % vom Bruttoausfall gerechnet (1.962,55 €). Der Bruttoausfall sind 119 %.
- `2400 FO` im Haben. Die Forderung steht seit August auf `2470 ZWFO`.
- die Überweisung an Klangdraht mitgebucht. Sie hat mit diesem Fall nichts zu tun.

### Lösung 5.7.11 Skonto mit geliehenem Geld (5 P)

> [!RECHNUNG|zusammen|klasse=geld]
> | | | € |
> |---|---|---|
> | | Rechnungsbetrag (100 %) | 9.758,00 |
> | – | Bruttoskonto (2 %) | [[195,16]] |
> | **=** | **Überweisungsbetrag** (98 %), 1 P | [[9.562,84]] |

Zinstage: 30 – 10 = [[20]] Tage (1 P)

<p class="formel">Z = <span class="bruch"><span>9.562,84 · 9 · 20</span><span>100 · 360</span></span> = <span class="a">47,81</span> € (1 P)</p>

Nettoskonto: 195,16 : 1,19 = [[164,00]] € (1 P)\
Ersparnis: 164,00 – 47,81 = [[116,19]] € (1 P)

[[Der Kredit lohnt sich, weil das Nettoskonto um 116,19 € höher ist als die Zinsen.]]

**Vorwissen aus Lernbereich 3:** Mit Skonto zahlt Saitgig am 10. Tag, ohne Skonto erst am 30. Tag. Geliehen wird also für 20 Tage.

**Typische Fehler:**

- mit 30 Tagen gerechnet (71,72 €)
- mit 14,40 % gerechnet (76,50 €). Dieser Zinssatz gilt nur über der Kreditlinie.
- das Bruttoskonto mit den Zinsen verglichen. Die Vorsteuer im Skonto ist nicht gespart.

### Lösung 5.7.12 Vom Konto zum Buchungssatz (4 P)

1.216,00 € sind 19 %. Die Forderung ohne Umsatzsteuer ist 100 %: \frac{1.216,00 · 100 %}{19 %} = [[6.400,00]] € (1 P)\
Zahlung des Kunden: 6.400,00 + 1.216,00 = [[7.616,00]] €

```buchung luecke
2800 BK | 7.616,00
an 5495 EFO | 6.400,00
4800 UST | 1.216,00
punkte: 3
```

**Vorwissen aus der 7. Klasse:** Im T-Konto steht vor dem Betrag das Gegenkonto. Ein Betrag rechts steht im Buchungssatz im Haben. `4800 UST` muss also nach dem „an“ stehen.

**Typische Fehler:**

- `2800 BK` an `4800 UST` 1.216,00 €. Das Konto zeigt nur einen Teil der Buchung, der Ertrag fehlt.
- `2400 FO` im Haben. Diese Forderung steht nach dem Abschreiben nicht mehr in den Büchern.

### Lösung 5.7.13 Umsatzsteuerzahllast (2 P)

Umsatzsteuer: 18.430,00 + 1.216,00 = [[19.646,00]] € (1 P)\
Zahllast: 19.646,00 – 8.650,00 = [[10.996,00]] € (1 P)

**Vorwissen aus der 8. Klasse:** Die Zahllast ist die Umsatzsteuer, die nach Abzug der Vorsteuer an das Finanzamt geht. Auch die unerwartete Zahlung aus Eintrag 3) erhöht sie.

**Typischer Fehler:** Eintrag 3) vergessen. Dann kommen 9.780,00 € heraus und Saitgig zahlt zu wenig.

### Lösung 5.7.14 Vorteile von Factoring (2 P)

Je Vorteil 1 Punkt:

- [[Das Geld ist sofort da.]] Saitgig muss das Konto weniger oder gar nicht überziehen.
- [[Der Factor trägt das Ausfallrisiko, wenn er es im Vertrag übernimmt.]]

Auch richtig ist: Der Factor übernimmt das Mahnen, Saitgig hat weniger Arbeit. Kein Vorteil ist die Gebühr, denn sie kostet Geld.

### Lösung 5.7.15 Ausfall in Prozent (2 P)

Forderung netto: 5.593,00 : 1,19 = [[4.700,00]] € (1 P)\
Ausfall in Prozent: \frac{2.115,00 · 100 %}{4.700,00} = [[45]] % (1 P)

**Typischer Fehler:** durch 5.593,00 € geteilt (37,82 %). Die 2.115,00 € sind ein Nettobetrag, also muss auch die Forderung netto sein.

### Lösung 5.7.16 Einzelwertberichtigung (4 P)

Musikladen A: 8.806,00 : 1,19 = 7.400,00 € netto\
Quote 40 % heißt Ausfall 60 %: 7.400,00 · 60 : 100 = [[4.440,00]] € (1 P)\
Summe mit Musikladen B: 4.440,00 + 2.115,00 = [[6.555,00]] € (1 P)

```buchung luecke
6950 ABFO | 6.555,00
an 3670 EWB | 6.555,00
punkte: 2
```

**Typische Fehler:**

- bei A mit 40 % gerechnet. Das ist der Teil, der kommt.
- die Umsatzsteuer korrigiert. Der Verlust ist nur geschätzt.

### Lösung 5.7.17 Pauschalwertberichtigung (4 P)

Einwandfreie Forderungen netto: 132.804,00 : 1,19 = [[111.600,00]] € (1 P)\
Davon 1,5 %: 111.600,00 · 1,5 : 100 = [[1.674,00]] € (1 P)

```buchung luecke
6950 ABFO | 1.674,00
an 3680 PWB | 1.674,00
punkte: 2
```

**Typische Fehler:**

- 1,5 % vom Bruttobetrag gerechnet (1.992,06 €)
- die 14.399,00 € zweifelhaften Forderungen dazugezählt. Sie sind schon einzeln berichtigt.

### Lösung 5.7.18 Wirkung auf den Gewinn (2 P)

[[Die Wertberichtigungen sind Aufwand.]] (1 P)\
[[Deshalb wird der Gewinn kleiner, hier um 8.229,00 €.]] (1 P)

Der Betrag muss nicht dastehen (6.555,00 + 1.674,00).

**Vorwissen aus der 7. Klasse:** Aufwandskonten wie `6950 ABFO` werden über `8020 GUV` abgeschlossen. Mehr Aufwand bei gleichem Ertrag bedeutet weniger Gewinn und damit weniger Eigenkapital.

### Lösung 5.7.19 Onlineshop gegen Vorkasse (3 P)

Mögliche Antwort:

[[Für den Onlineshop spricht, dass die Kunden vor der Lieferung zahlen. So kann keine Forderung ausfallen. Allerdings muss Saitgig viele einzelne Käufer selbst beraten und beliefern, das macht mehr Arbeit. Ich empfehle, den Onlineshop nur zusätzlich zu den Musikläden zu eröffnen, weil dort viele Gitarren auf einmal verkauft werden.]]

**Das muss drinstehen, je 1 Punkt:**

- ein Argument dafür, z. B. kein Forderungsausfall, Geld sofort, kein Mahnen, kein Rabatt für Händler, direkter Kontakt zum Kunden
- ein Argument dagegen, z. B. viele kleine Lieferungen, Kosten für Shop und Werbung, Kunden können nicht ausprobieren, Musikläden sind verärgert, manche kaufen nicht gegen Vorkasse
- ein Schluss, der zu deinen Argumenten passt. Ob du dafür oder dagegen bist, ist egal.

**Vorwissen aus der 8. Klasse:** Verkauf über Händler heißt indirekter Vertrieb, Verkauf ohne Händler direkter Vertrieb.

**Deine Auswertung:** Zähle die Punkte je Aufgabe zusammen. Wiederhole zuerst, wo dir die meisten Punkte fehlen.

| Punkte fehlen bei | Das wiederholst du |
|---|---|
| 5.7.1 und 5.7.2 | Kurz erinnert: Einkauf und Verkauf auf Ziel. Fachbegriffe „Rabatt“ und „Skonto“ (8. Klasse) |
| 5.7.3 | Kurz erinnert: Umsatzsteuer und Prozent. Fachbegriff „Kundenskonto“ (8. Klasse) |
| 5.7.4 | Fachbegriff „Differenzkalkulation“ (8. Klasse) |
| 5.7.5 und 5.7.6 | Abschnitt 5.1 |
| 5.7.7 bis 5.7.9 | Abschnitt 5.2 |
| 5.7.10 | Abschnitt 5.3 |
| 5.7.11 | Abschnitte 3.4, 3.8 und 3.9 |
| 5.7.12 | Abschnitt 5.3. Kurz erinnert: Buchen |
| 5.7.13 | Kurz erinnert: Einkauf und Verkauf auf Ziel. Fachbegriff „Umsatzsteuerzahllast“ (8. Klasse) |
| 5.7.14 | Abschnitt 5.5 |
| 5.7.15 bis 5.7.17 | Abschnitt 5.4 |
| 5.7.18 | Kurz erinnert: Konten am 31.12. abschließen |
| 5.7.19 | Abschnitt 5.5. Fachbegriffe „direkter und indirekter Vertrieb“ (8. Klasse) |

„Kurz erinnert“ sind die Kästen vorn im Heft. Die **Fachbegriffe** in Anführungszeichen schlägst du in deinem Heft oder Buch von damals nach. Lies davor die Sätze „Vorwissen“ in den Lösungen.
