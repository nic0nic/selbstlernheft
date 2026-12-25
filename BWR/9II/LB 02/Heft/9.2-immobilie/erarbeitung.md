## 2.9 Ein Holzlager in Musterau

> [!DAS IST DER FALL|zusammen]
> Angenommen, Saitgig kauft im September {{GJ}} ein zweites Holzlager in Musterau. Im Kaufvertrag stehen zwei Preise: **40.000,00 €** für das Grundstück und **160.000,00 €** für das Gebäude darauf. Dazu kommen drei Nebenkosten, die der Käufer bezahlt:
>
> | Nebenkosten | Betrag | Wofür? |
> |---|---|---|
> | Grunderwerbsteuer | 7.000,00 € | Steuer beim Kauf von Grundstücken, in Bayern 3,5 % vom Kaufpreis |
> | Notar (netto) | 2.000,00 € | beurkundet den Vertrag, sonst ist er nicht gültig |
> | Grundbuch | 1.000,00 € | amtliches Verzeichnis: Saitgig wird als Eigentümer eingetragen |
>
> Aylin gibt dir die Unterlagen: „Nebenkosten gehören zu den Anschaffungskosten. Aber wie viel davon zum Grundstück und wie viel zum Gebäude?“

> [!AUFGABEN|nr=2.9|zusammen] Warum trennen wir das überhaupt?
> 1. Nur eines von beiden wird jedes Jahr planmäßig abgeschrieben: das Grundstück oder das Gebäude. Entscheide dich und begründe.
>
>    [[linien 2]]
>    Lösung: Das Gebäude, denn nur das Gebäude nutzt sich mit den Jahren ab.

> [!AUFGABEN|nr=2.9|zusammen] Gerecht geteilt
> Ben und Aylin bestellen zusammen Pizza, Ben für 20,00 € und Aylin für 80,00 €. Die Lieferung kostet 5,00 €. „Jeder die Hälfte“, sagt Aylin. „Ungerecht!“, findet Ben. Sie einigen sich: Wer mehr bestellt, zahlt im selben Verhältnis mehr von der Lieferung.
> 2. Teile die 5,00 € auf. **(Hilfe)**
>
>    <div class="paar"><div>Ben: <span class="a">1,00</span> €</div><div>Aylin: <span class="a">4,00</span> €</div></div>

> [!AUFGABEN|nr=2.9|zusammen|klasse=rechne] Die Nebenkosten verteilen
> 3. Verteile die Nebenkosten des Holzlagers nach derselben Idee. **(Hilfe)**
>    <div class="bz"><b>a)</b> Berechne, wie viel Prozent vom Kaufpreis auf das Grundstück und auf das Gebäude entfallen.</div>
>
>    <div class="karo" data-n="3" style="height:15mm;--h:15mm"><div class="at"></div></div>
>
>    <div class="bz"><b>b)</b> Verteile jede Zeile mit diesen Prozentsätzen und berechne die Anschaffungskosten. Zur Probe müssen Grundstück und Gebäude zusammen immer „gesamt“ ergeben.</div>
>
>    | | in € | gesamt | Grundstück | Gebäude |
>    |---|---|---|---|---|
>    | | Kaufpreis | 200.000,00 | ① 40.000,00 | ② 160.000,00 |
>    | + | Grunderwerbsteuer | 7.000,00 | ③ [[1.400,00|28mm!important]] | ④ [[5.600,00|28mm!important]] |
>    | + | Notar (netto) | 2.000,00 | [[400,00|34mm]] | [[1.600,00|34mm]] |
>    | + | Grundbuch | 1.000,00 | [[200,00|34mm]] | [[800,00|34mm]] |
>    | **=** | **Anschaffungskosten** | [[210.000,00|34mm]] | [[42.000,00|34mm]] | ⑤ [[168.000,00|28mm!important]] |

> [!AUFGABEN|nr=2.9|zusammen] Das Gebäude abschreiben
> Für ein Betriebsgebäude musst du keine Nutzungsdauer nachschlagen. Das Steuerrecht gibt den Satz vor: **3 % der Anschaffungskosten im Jahr**. Nach gut 33 Jahren ist das Gebäude also abgeschrieben.
> 4. Berechne die Abschreibung des Gebäudes.
>    <div class="bz"><b>a)</b> in einem vollen Jahr, mit den Anschaffungskosten ⑤:</div>
>
>    <div class="karo" data-n="3" style="height:15mm;--h:15mm"><div class="at"></div></div>
>
>    <div class="bz"><b>b)</b> im Jahr {{GJ}}, wenn Saitgig im September gekauft hat:</div>
>
>    [[karo 3]]
>    Lösung: 5.040,00 · 4 : 12 = 1.680,00 €

> [!AUFGABEN|nr=2.9|zusammen] Den Kauf buchen
> Grundstücke stehen auf `0500 GR`, Betriebsgebäude auf `0530 BVG` (Betriebs- und Verwaltungsgebäude). Beim Kauf einer Immobilie fällt in der Regel keine Umsatzsteuer an, dafür die Grunderwerbsteuer. Du buchst also keine Vorsteuer. Was Saitgig dem Verkäufer schuldet, steht wie beim Kauf einer Maschine auf Ziel auf `4400 VE`.
> 5. Bilde die Buchungssätze. Bezahlt wird beides später. **(Hilfe)**
>    <div class="bz"><b>a)</b> Kaufvertrag (① und ②)</div>
>
>    ```buchung luecke
>    0500 GR | 40.000,00
>    0530 BVG | 160.000,00
>    an 4400 VE | 200.000,00
>    ```
>
>    <div class="bz"><b>b)</b> Grunderwerbsteuer: Du brauchst ③ und ④. Das Geld schuldet Saitgig dem Finanzamt. Dafür gibt es <code>4830 VFA</code> (Sonstige Steuerverbindlichkeiten).</div>
>
>    ```buchung luecke
>    0500 GR | 1.400,00
>    0530 BVG | 5.600,00
>    an 4830 VFA | 7.000,00
>    ```

> [!MERKE|zusammen] Grundstück und Gebäude kaufen
> **Nebenkosten verteilst du im selben Verhältnis wie den Kaufpreis.** Alles kommt auf die beiden Anlagekonten (Aktivierung), nichts auf ein Aufwandskonto.
>
> Anteil am Kaufpreis = \frac{Preis des Grundstücks (oder Gebäudes) · 100 %}{gesamter Kaufpreis}
>
> - Grunderwerbsteuer, Notar und Grundbuch bezahlt der Käufer. Vorsteuer gibt es nur beim Notar, denn nur seine Rechnung enthält Umsatzsteuer.
> - Abgeschrieben wird nur das Gebäude, und zwar von den Anschaffungskosten **mit** Nebenkosten. Buchung: `6520 ABSA` an `0530 BVG`.
