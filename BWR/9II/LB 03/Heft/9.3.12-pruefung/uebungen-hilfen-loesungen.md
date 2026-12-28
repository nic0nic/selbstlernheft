# Hilfen

# Lösungen

### Lösung 3.12.1 Einstandspreis (6 P)

> [!RECHNUNG|zusammen|klasse=geld]
> | | 200 Bretter von Ferchlinger | € |
> |---|---|---|
> | | **Listeneinkaufspreis** (200 · 34,00), 1 P | [[6.800,00]] |
> | – | Rabatt (10 %) | [[680,00]] |
> | **=** | **Zieleinkaufspreis**, 1 P | [[6.120,00]] |
> | – | Skonto (3 % vom Zieleinkaufspreis) | [[183,60]] |
> | **=** | **Bareinkaufspreis**, 1 P | [[5.936,40]] |
> | + | Bezugskosten | [[148,00]] |
> | **=** | **Einstandspreis**, 1 P | [[6.084,40]] |

Die richtige Reihenfolge und die Bezeichnungen im Schema: 1 P\
[[Das Angebot von Ferchlinger ist günstiger]], und zwar um 6.370,00 – 6.084,40 = 285,60 €. (1 P)

**Vorwissen aus der 8. Klasse:** Das ist die Einkaufskalkulation. Die Bezugskosten kommen erst nach dem Skonto dazu.

**Typische Fehler:**

- 13 % auf einmal abgezogen. Das Skonto rechnet man vom Zieleinkaufspreis, also nach dem Rabatt.
- Bezugskosten abgezogen statt dazugezählt
- 34,00 € mit 32,50 € verglichen. Erst der Einstandspreis zeigt, was billiger ist.

**So zählst du in der ganzen Prüfung:** Bei Buchungssätzen gibt es 1 Punkt je Konto, wenn Konto, Seite und Betrag stimmen. Hast du dich vorher verrechnet und dann richtig weitergemacht, zählen die folgenden Schritte trotzdem.

### Lösung 3.12.2 Was für Tonholz spricht (2 P)

[[Tonholz liefert schon nach 5 Tagen, Ferchlinger erst nach 4 Wochen.]] (1 P)\
[[Das Holz kommt aus Oberbayern, der kurze Transportweg schont die Umwelt.]] (1 P)

„Frei Haus“ zählt nicht, denn die Lieferkosten stecken schon im Einstandspreis.

### Lösung 3.12.3 Die Rechnung buchen (4 P)

```buchung luecke
6000 AWR | 6.732,00
6001 BZKR | 148,00
2600 VORST | 1.307,20
an 4400 VE | 8.187,20
punkte: 4
```

**Vorwissen aus der 8. Klasse:** Lieferung und Verpackung sind Bezugskosten. Bei Rohstoffen kommen sie auf `6001 BZKR`. Der Rabatt steht schon auf der Rechnung und wird nicht gebucht.

**Typische Fehler:**

- 6.880,00 € auf `6000 AWR` gebucht, also die Bezugskosten nicht getrennt
- Skonto schon jetzt abgezogen. Das kommt erst bei der Zahlung.

### Lösung 3.12.4 Die Gutschrift buchen (3 P)

```buchung luecke
4400 VE | 254,66
an 6002 NR | 214,00
2600 VORST | 40,66
punkte: 3
```

**Vorwissen aus der 8. Klasse:** Saitgig behält die Bretter und zahlt weniger dafür. Das ist ein Nachlass für Rohstoffe. Die Schulden beim Lieferer und die Vorsteuer sinken.

**Typische Fehler:**

- `4400 VE` im Haben gebucht. Bei einer Gutschrift werden die Schulden kleiner, also Soll.
- 214,00 € auf `4400 VE` gebucht und die Umsatzsteuer vergessen

### Lösung 3.12.5 Reicht die Kreditlinie? (3 P)

> [!RECHNUNG|zusammen|klasse=geld]
> | | | € |
> |---|---|---|
> | | Rechnungsbetrag (100 %) | 15.946,00 |
> | – | Bruttoskonto (3 %) | [[478,38]] |
> | **=** | **Überweisungsbetrag** (97 %), 1 P | [[15.467,62]] |

Bis zur Kreditlinie sind noch frei: 70.000,00 – 52.300,00 = [[17.700,00]] € (1 P)\
[[Ja, Saitgig kann heute zahlen, denn 15.467,62 € sind weniger als 17.700,00 €.]] (1 P)

**Auch richtig:** neuer Kontostand –52.300,00 – 15.467,62 = –67.767,62 €. Das Minus ist kleiner als 70.000,00 €, die Kreditlinie reicht. Das gibt ebenfalls 2 Punkte.

**Typischer Fehler:** 70.000,00 € als freien Betrag genommen. Einen Teil der Kreditlinie nutzt Saitgig schon.

### Lösung 3.12.6 Ist das ein Verlustgeschäft? (5 P)

Überweisungsbetrag: 15.467,62 € (siehe 3.12.5)\
Tage: 40 – 10 = [[30]] (1 P)

<p class="formel">Z = <span class="bruch"><span>15.467,62 · 9 · 30</span><span>100 · 360</span></span> = <span class="a">116,01</span> € (1 P)</p>

Nettoskonto: 478,38 : 1,19 = [[402,00]] € (1 P)\
Ersparnis: 402,00 – 116,01 = [[285,99]] € (1 P)

[[Bens Aussage stimmt nicht. Die 9 % gelten für ein ganzes Jahr, Saitgig leiht sich das Geld aber nur 30 Tage. Das Nettoskonto ist um 285,99 € höher als die Zinsen.]] (1 P)

**Typische Fehler:**

- mit 40 Tagen gerechnet (154,68 € Zinsen). Auch ohne Kredit müsste Saitgig nach 40 Tagen zahlen, mit Skonto nach 10. Geliehen wird nur für die Zeit dazwischen.
- Bruttoskonto mit den Zinsen verglichen (362,37 €). Ein Teil davon ist Vorsteuer, die Saitgig verliert.
- 14,40 % genommen. Dieser Zinssatz gilt nur über der Kreditlinie.

### Lösung 3.12.7 Zahlung mit Skonto (4 P)

Vorsteuer im Skonto: 478,38 – 402,00 = 76,38 €

```buchung luecke
4400 VE | 15.946,00
an 2800 BK | 15.467,62
6012 NF | 402,00
2600 VORST | 76,38
punkte: 4
```

**Vorwissen aus der 8. Klasse:** Skonto vom Lieferer ist ein Nachlass. Er steht netto auf dem Konto für den passenden Werkstoff.

**Typische Fehler:**

- `6002 NR` statt `6012 NF`. Tonabnehmer sind Fremdbauteile, keine Rohstoffe.
- 15.467,62 € auf `4400 VE` gebucht. Dann blieben 478,38 € Schulden stehen, obwohl alles bezahlt ist.

### Lösung 3.12.8 Vom Zins zurück zum Betrag (2 P)

<p class="formel">K = <span class="bruch"><span>261,00 · 100 · 360</span><span>9 · 18</span></span> = <span class="a">58.000,00</span> €</p>

Richtig eingesetzt 1 P, richtiges Ergebnis 1 P

**Typischer Fehler:** 261,00 € als Kapital eingesetzt. 261,00 € sind die Zinsen, gesucht ist der geliehene Betrag.

### Lösung 3.12.9 Effektiver Zinssatz (4 P)

Zinsen: 54.000,00 · 4,8 : 100 · 6 = [[15.552,00]] € (1 P)\
Disagio: 54.000,00 · 1,5 : 100 = 810,00 €\
Kreditkosten: 15.552,00 + 810,00 = [[16.362,00]] € (1 P)\
Auszahlungsbetrag: 54.000,00 – 810,00 = [[53.190,00]] € (1 P)

<p class="formel">effektiver Zinssatz = <span class="bruch"><span>16.362,00 · 100 · 360</span><span>53.190,00 · 2.160</span></span> = <span class="a">5,13</span> % (1 P)</p>

**Typische Fehler:**

- mit 54.000,00 € statt mit dem Auszahlungsbetrag gerechnet (5,05 %)
- das Disagio bei den Kreditkosten vergessen (4,87 %)
- die Zinsen nur für ein Jahr berechnet, aber 2.160 Tage eingesetzt

### Lösung 3.12.10 Die passende Laufzeit (2 P)

[[Die Maschine wird 6 Jahre genutzt. Deshalb soll auch der Kredit 6 Jahre laufen.]] (1 P)\
[[Das Darlehen der Flussperle Direktbank müsste Saitgig schon nach 2 Jahren ganz zurückzahlen, obwohl das Geld noch in der Maschine steckt.]] (1 P)

**Vorwissen aus Lernbereich 2:** Die Nutzungsdauer sagt, wie viele Jahre man eine Anlage verwendet.

**Typischer Fehler:** nur geschrieben, dass eine längere Laufzeit besser ist. Es fehlt der Vergleich mit der Nutzungsdauer.

### Lösung 3.12.11 Die Auszahlung buchen (3 P)

```buchung luecke
2800 BK | 53.190,00
7510 ZAW | 810,00
an 4250 LBKV | 54.000,00
punkte: 3
```

**Typische Fehler:**

- 53.190,00 € auf `4250 LBKV` gebucht. Zurückzahlen muss Saitgig den ganzen Kredit.
- `4200 KBKV` genommen. Das Darlehen läuft länger als ein Jahr.

### Lösung 3.12.12 Leasing (2 P)

48 · 1.250,00 = [[60.000,00]] € (1 P)\
[[Saitgig braucht am Anfang keinen hohen Betrag und keinen Kredit.]] (1 P)

Auch richtig: Die Raten sind gut planbar. Nach 48 Monaten kann Saitgig eine neuere Maschine nehmen.

### Lösung 3.12.13 Abschreibung im ersten Jahr (4 P)

Abschreibung im vollen Jahr: 54.000,00 : 6 = [[9.000,00]] € (1 P)\
Mai bis Dezember sind 8 Monate: 9.000,00 · 8 : 12 = [[6.000,00]] € (1 P)

```buchung luecke
6520 ABSA | 6.000,00
an 0700 MA | 6.000,00
punkte: 2
```

**Vorwissen aus Lernbereich 2:** Im ersten Jahr zählt man ab dem Monat des Kaufs. Der Mai zählt ganz mit.

**Typische Fehler:**

- 9.000,00 € für das ganze Jahr gebucht
- nur 7 Monate gezählt (5.250,00 €)
- vom Auszahlungsbetrag 53.190,00 € abgeschrieben. Es zählen die Anschaffungskosten, nicht die Finanzierung.

### Lösung 3.12.14 Vom Konto zum Geschäftsfall (2 P)

Eintrag 1: [[Saitgig zahlt ein kurzfristiges Darlehen über 6.000,00 € zurück.]] (1 P)\
Eintrag 2: [[Die Bank bucht 18,50 € Gebühr für die Kontoführung ab.]] (1 P)

Statt „zahlt zurück“ kannst du auch „tilgt“ schreiben. Bei Eintrag 2 zählt jede Gebühr der Bank.

**Vorwissen aus der 7. Klasse:** In einem T-Konto steht vor dem Betrag das Gegenkonto. Beide Einträge stehen auf `2800 BK` im Haben, also geht Geld vom Bankkonto weg.

**Typischer Fehler:** bei Eintrag 1 „Saitgig nimmt ein Darlehen auf“ geschrieben. Dann käme Geld auf das Bankkonto und der Betrag stünde im Soll.

### Lösung 3.12.15 Eigenkapitalquote (2 P)

Gesamtkapital: 792.000,00 + 288.000,00 = 1.080.000,00 €\
Eigenkapital: 1.080.000,00 – 540.000,00 – 194.400,00 = [[345.600,00]] € (1 P)

<p class="formel">Eigenkapitalquote = <span class="bruch"><span>345.600,00 · 100</span><span>1.080.000,00</span></span> = <span class="a">32</span> % (1 P)</p>

**Vorwissen aus der 7. Klasse:** Beide Seiten der Bilanz sind gleich groß. So findest du das fehlende Eigenkapital.

**Typischer Fehler:** durch das Fremdkapital geteilt statt durch das Gesamtkapital (47,06 %)

### Lösung 3.12.16 Ist das eine gute Quote? (2 P)

[[Die Quote ist gegenüber dem Vorjahr von 30 % auf 32 % gestiegen, das ist gut.]] (1 P)\
[[Sie liegt aber unter dem Durchschnitt der Branche von 38 %. Saitgig ist weniger krisenfest als viele andere Betriebe.]] (1 P)

Mit dem Ersatzwert 33 % ist die Antwort dieselbe. Du brauchst beide Vergleiche.

### Lösung 3.12.17 Goldene Finanzierungsregel (2 P)

Eigenkapital und langfristiges Fremdkapital: 345.600,00 + 540.000,00 = [[885.600,00]] € (1 P)\
[[792.000,00 € Anlagevermögen sind weniger als 885.600,00 €. Die Regel ist eingehalten.]] (1 P)

**Ohne Eigenkapital aus 3.12.15:** Umlaufvermögen 288.000,00 € ≥ kurzfristiges Fremdkapital 194.400,00 €. Auch das ist richtig (2 P). Mit dem Ersatzwert: 356.400,00 + 540.000,00 = 896.400,00 €, die Regel ist auch damit eingehalten.

**Typischer Fehler:** das kurzfristige Fremdkapital mitgezählt. Dann käme immer die ganze Bilanzsumme heraus.

### Lösung 3.12.18 Bestandsveränderung (3 P)

17.850,00 – 14.300,00 = [[3.550,00]] € mehr Holz im Lager (1 P)

```buchung luecke
2000 R | 3.550,00
an 6000 AWR | 3.550,00
punkte: 2
```

**Vorwissen aus der 8. Klasse:** Beim Einkauf wurde alles als Aufwand gebucht. Ein Teil des Holzes liegt aber noch im Lager. Deshalb steigt der Bestand und der Aufwand sinkt.

**Typische Fehler:**

- Soll und Haben vertauscht. So bucht man, wenn der Bestand kleiner geworden ist.
- 17.850,00 € gebucht statt des Unterschieds

### Lösung 3.12.19 Geld vom Inhaber (2 P)

```buchung luecke
2800 BK | 15.000,00
an 3001 P | 15.000,00
punkte: 2
```

**Vorwissen aus Lernbereich 1:** Zahlt der Inhaber privates Geld ein, ist das eine Privateinlage.

**Typischer Fehler:** `5710 ZE` oder `5000 UEFE` im Haben. Eine Einlage ist kein Ertrag, Saitgig hat damit nichts verdient.

### Lösung 3.12.20 Nur noch eigenes Geld? (3 P)

[[Für den Vorschlag spricht, dass Saitgig keine Zinsen zahlen muss. Dagegen spricht, dass Jakob vielleicht nicht genug eigenes Geld hat. Eine wichtige Maschine käme dann zu spät. Ich empfehle, einen Teil mit eigenem Geld und den Rest mit einem langfristigen Darlehen zu bezahlen. „Immer schlecht“ stimmt also nicht.]]

**Das muss drinstehen, je 1 Punkt:**

- ein Argument dafür, z. B. keine Zinsen, kein fester Termin für die Rückzahlung, höhere Eigenkapitalquote, unabhängig von der Bank
- ein Argument dagegen, z. B. zu wenig eigenes Geld, das Geld fehlt danach für andere Zahlungen, Jakob setzt noch mehr privates Geld aufs Spiel, wichtige Käufe kommen zu spät
- ein Schluss, der zu deinen Argumenten passt. Ob du dafür oder dagegen bist, ist egal.

**Deine Auswertung:** Zähle die Punkte je Aufgabe zusammen. Wiederhole zuerst, wo dir die meisten Punkte fehlen.

| Punkte fehlen bei | Das wiederholst du |
|---|---|
| 3.12.1 und 3.12.2 | Fachbegriffe „Angebotsvergleich“ und „Einkaufskalkulation“ (8. Klasse) |
| 3.12.3 | Kurz erinnert: Einkauf und Verkauf auf Ziel. Fachbegriff „Bezugskosten“ (8. Klasse) |
| 3.12.4 | Kurz erinnert: Buchen. Fachbegriffe „Preisnachlass“ und „Gutschrift“ (8. Klasse) |
| 3.12.5 | Abschnitt 3.8 |
| 3.12.6 und 3.12.7 | Abschnitt 3.9 |
| 3.12.8 | Abschnitt 3.4 |
| 3.12.9 | Abschnitt 3.6 |
| 3.12.10 und 3.12.17 | Abschnitt 3.1 |
| 3.12.11 | Abschnitt 3.7 |
| 3.12.12 | Abschnitt 3.10 |
| 3.12.13 | Abschnitte 2.6 und 2.7 |
| 3.12.14 | Kurz erinnert: Buchen. Abschnitte 3.7 und 3.8 |
| 3.12.15 und 3.12.16 | Abschnitt 3.2 |
| 3.12.18 | Fachbegriff „Bestandsveränderung bei Werkstoffen“ (8. Klasse) |
| 3.12.19 | Abschnitt 1.6 |
| 3.12.20 | Abschnitte 3.3 und 3.11 |

„Kurz erinnert“ sind die Kästen vorn im Heft. Die **Fachbegriffe** in Anführungszeichen schlägst du in deinem Heft oder Buch von damals nach. Lies davor die Sätze „Vorwissen“ in den Lösungen.
