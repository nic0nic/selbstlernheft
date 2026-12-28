## 2.8 Fünf Jahre rechnen für einen Akkuschrauber?

> [!DAS IST DER FALL|zusammen]
> <div class="textbild halb"><div><p>Aylin hat sechs Käufe gebucht. Alle Preise sind netto und gelten für ein Stück. Nebenkosten gab es nicht.</p><p>Jakob wundert sich: „Drei Konten für ein paar Möbel und Werkzeuge? Nach welcher Regel geht das?“ Finde sie für ihn heraus.</p></div><div><table class="t"><tr><th>Gekauft</th><th>Preis</th><th>gebucht auf</th></tr><tr><td>Akkuschrauber</td><td style="text-align:right">540,00 €</td><td><code>0890 GWG</code></td></tr><tr><td>Schreibtisch</td><td style="text-align:right">801,00 €</td><td><code>0870 BGA</code></td></tr><tr><td>kleines Regal</td><td style="text-align:right">250,00 €</td><td><code>6800 BMK</code></td></tr><tr><td>Besprechungstisch</td><td style="text-align:right">800,00 €</td><td><code>0890 GWG</code></td></tr><tr><td>Schreibtischlampe</td><td style="text-align:right">180,00 €</td><td><code>6800 BMK</code></td></tr><tr><td>Bürostuhl</td><td style="text-align:right">251,00 €</td><td><code>0890 GWG</code></td></tr></table></div></div>

> [!AUFGABEN|nr=2.8] Aylins Regel
> 1. Ordne die sechs Preise von klein nach groß und schreibe das Konto dazu. **(Hilfe)**
>
>    | Preis in € | [[180,00|22mm]] | [[250,00|22mm]] | [[251,00|22mm]] | [[540,00|22mm]] | [[800,00|22mm]] | [[801,00|22mm]] |
>    |---|---|---|---|---|---|---|
>    | Konto | [[6800|22mm]] | [[6800|22mm]] | [[0890|22mm]] | [[0890|22mm]] | [[0890|22mm]] | [[0870|22mm]] |
> 2. Ergänze die zwei Grenzen, an denen das Konto wechselt. Es sind glatte Beträge. **(Hilfe)**
>
>    | Preis netto je Stück | Grenze in € | Konto |
>    |---|---|---|
>    | bis | [[250,00|24mm]] | `6800 BMK` Büromaterial und Kleingüter |
>    | darüber, bis | [[800,00|24mm]] | `0890 GWG` Geringwertige Wirtschaftsgüter |
>    | noch teurer | – | Konto der Anlage, zum Beispiel `0870 BGA` |

> [!NEUES WORT|zusammen] Kleingüter und GWG
> **Kleingüter** sind sofort Aufwand. **Geringwertige Wirtschaftsgüter (GWG)** sind Anlagen, die wenig kosten. Beide müssen beweglich und abnutzbar sein, und man muss sie **allein** benutzen können. Monitor und Drucker laufen nur am Computer. Sie gehören deshalb immer zu `0860 BM`, egal was sie kosten.
>
> GWG schreibst du im Jahr des Kaufs **ganz** ab, auch wenn sie erst im Dezember kamen. Monate zählst du nicht.

> [!AUFGABEN|nr=2.8|zusammen] Welcher Preis zählt?
> Es zählen die Anschaffungskosten **für ein Stück**: **ohne Umsatzsteuer**, **minus Rabatt**, **plus Nebenkosten** wie die Fracht.\
> Ist die Umsatzsteuer schon enthalten, sind das 119 %.
> 3. Berechne den Preis, der zählt, und nenne das Konto. **(Hilfe)**
>
>    | Kauf | Preis, der zählt | Konto |
>    |---|---|---|
>    | **A** Bandschleifer, 821,10 € mit 19 % Umsatzsteuer | [[690,00|34mm!important]] € | [[0890 GWG|34mm!important]] |
>    | **B** vier Hocker, zusammen 920,00 € netto | [[230,00|34mm!important]] € | [[6800 BMK|34mm!important]] |
>    | **C** Schrank, 850,00 € netto, davon 10 % Rabatt,<br>dazu Fracht 45,00 € netto | [[810,00|34mm!important]] € | [[0870 BGA|34mm!important]] |

> [!AUFGABEN|nr=2.8] Und am Jahresende?
> Das Aufwandskonto heißt `6540 ABGWG`, Abschreibungen auf GWG.
> 4. Auf dem Konto stehen die drei GWG aus Aylins Liste. Schließe es am 31.12.{{GJ}} ab. **(Hilfe)**
>    <div class="bz"><b>a)</b> Berechne die Abschreibung. Trage Gegenkonto und Betrag im Haben ein und bilde die Summen.</div>
>
>    ```tkonto
>    titel: 0890 GWG
>    soll: 4400 VE | 540,00
>    soll: 2800 BK | 800,00
>    soll: 2880 KA | 251,00
>    haben: ?6540 ABGWG | ?1.591,00
>    summe: ?
>    ```
>
>    <div class="bz"><b>b)</b> Bilde den Buchungssatz.</div>
>
>    ```buchung luecke
>    6540 ABGWG | 1.591,00
>    an 0890 GWG | 1.591,00
>    ```
> 5. Saitgig kauft im Dezember zwei Geräte. Berechne, wie viel Aufwand jedes in diesem Jahr bringt. Bei normalen Anlagen gilt: Preis geteilt durch Nutzungsdauer, davon nur die Monate ab dem Kaufmonat. **(Hilfe)**
>    <div class="bz"><b>A</b> Schwingschleifer, 780,00 € netto: <span class="a" style="min-width:34mm">780,00</span> €</div>
>    <div class="bz"><b>B</b> Poliermaschine, 960,00 € netto, Nutzungsdauer 8 Jahre: <span class="a" style="min-width:34mm">10,00</span> €</div>

> [!MERKE|zusammen|braucht=2.8.6, 2.8.7] Kleine Anschaffungen
> **Was wenig kostet, ist im Jahr des Kaufs ganz Aufwand.** Grenzen laut Steuerrecht (Stand 12/2026):
>
> - **bis 250,00 €:** Kleingüter, `6800 BMK`. Sie sind schon beim Kauf Aufwand.
> - **über 250,00 € bis 800,00 €:** GWG, `0890 GWG`. Am 31.12. werden sie ganz abgeschrieben.
> - **über 800,00 €:** normales Konto der Anlage, Abschreibung über die Nutzungsdauer
> - Prüfe immer: ohne Umsatzsteuer? Rabatt abgezogen? Nebenkosten dabei? Preis für **ein** Stück?
