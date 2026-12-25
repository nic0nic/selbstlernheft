## 2.8 Fünf Jahre rechnen für einen Akkuschrauber?

> [!DAS IST DER FALL|zusammen|klasse=liste zahlen]
> Aylin hat sechs Käufe gebucht. Alle Preise sind netto und gelten für ein Stück. Nebenkosten gab es nicht.
>
> | Gekauft | Preis | gebucht auf |
> |---|---|---|
> | Akkuschrauber | 540,00 € | `0890 GWG` |
> | Schreibtisch | 801,00 € | `0870 BGA` |
> | kleines Regal | 250,00 € | `6800 BMK` |
> | Besprechungstisch | 800,00 € | `0890 GWG` |
> | Schreibtischlampe | 180,00 € | `6800 BMK` |
> | Bürostuhl | 251,00 € | `0890 GWG` |
>
> Jakob wundert sich: „Drei Konten für ein paar Möbel und Werkzeuge? Nach welcher Regel geht das?“ Finde sie für ihn heraus.

> [!AUFGABEN|nr=2.8|zusammen] Aylins Regel
> 1. Ordne die sechs Preise von klein nach groß und schreibe das Konto dazu. **(Hilfe)**
>
>    | Preis in € | [[180,00|22mm]] | [[250,00|22mm]] | [[251,00|22mm]] | [[540,00|22mm]] | [[800,00|22mm]] | [[801,00|22mm]] |
>    |---|---|---|---|---|---|---|
>    | Konto | [[6800|22mm]] | [[6800|22mm]] | [[0890|22mm]] | [[0890|22mm]] | [[0890|22mm]] | [[0870|22mm]] |
> 2. Ergänze die zwei Grenzen, an denen das Konto wechselt. Es sind glatte Beträge. **(Hilfe)**
>
>    | Preis netto für ein Stück | Grenze in € | Konto |
>    |---|---|---|
>    | bis | [[250,00|24mm]] | `6800 BMK` Büromaterial und Kleingüter |
>    | darüber, bis | [[800,00|24mm]] | `0890 GWG` Geringwertige Wirtschaftsgüter |
>    | noch teurer | – | normales Konto der Anlage, zum Beispiel `0870 BGA` oder `0700 MA` |

> [!NEUES WORT|zusammen] Kleingüter und GWG
> **Kleingüter** sind sofort Aufwand. **Geringwertige Wirtschaftsgüter (GWG)** sind Anlagen, die wenig kosten. Beide müssen beweglich und abnutzbar sein, und man muss sie **allein** benutzen können. Ein Monitor läuft nur am Computer. Er gehört deshalb immer zu `0860 BM`, egal was er kostet.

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

> [!AUFGABEN|nr=2.8|zusammen] Und am Jahresende?
> Für GWG gibt es eine Abkürzung: Du schreibst sie im Jahr des Kaufs **ganz** ab, auch wenn sie erst im Dezember kamen. Monate zählst du nicht. Das Aufwandskonto heißt `6540 ABGWG`, Abschreibungen auf GWG.
> 4. Auf dem Konto stehen die drei GWG aus Aylins Liste. Schließe es am 31.12.{{GJ}} ab. **(Hilfe)**
>    <div class="bz"><b>a)</b> Berechne, wie viel abgeschrieben wird. Trage das Gegenkonto und den Betrag im Haben ein und bilde die Summen.</div>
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
> 5. Ein neuer Fall: Saitgig kauft im Dezember zwei Geräte. Berechne, wie viel Aufwand jedes in diesem Jahr bringt. Bei normalen Anlagen gilt: Preis geteilt durch Nutzungsdauer, und es zählen nur die Monate ab dem Kauf. Der Kaufmonat zählt ganz. **(Hilfe)**
>    <div class="bz"><b>A</b> Schwingschleifer, 780,00 € netto: <span class="a" style="min-width:34mm">780,00</span> €</div>
>    <div class="bz"><b>B</b> Poliermaschine, 960,00 € netto, Nutzungsdauer 8 Jahre: <span class="a" style="min-width:34mm">10,00</span> €</div>

> [!MERKE|zusammen|braucht=2.8.6, 2.8.8, 2.8.9] Kleine Anschaffungen
> **Für einen Akkuschrauber rechnet niemand fünf Jahre.** Was wenig kostet, wird im Jahr des Kaufs ganz zu Aufwand.
>
> - **bis 250,00 €:** Kleingüter, `6800 BMK`. Sie sind schon beim Kauf Aufwand, am 31.12. ist nichts zu tun.
> - **über 250,00 € bis 800,00 €:** GWG, `0890 GWG`. Am 31.12. werden sie ganz abgeschrieben.
> - **über 800,00 €:** normales Konto der Anlage, Abschreibung über die Nutzungsdauer
> - Prüfe immer: ohne Umsatzsteuer? Rabatt abgezogen? Nebenkosten dabei? Preis für **ein** Stück?
> - Die Grenzen folgen aus dem Einkommensteuergesetz (Stand 12/2026). Der Staat kann sie ändern.
