## 2.7 Der Wertverlust kommt ins Buch

> [!DAS IST DER FALL|zusammen]
> Es ist der 31.12.{{GJ}}. Auf dem Konto `0700 MA` steht die CNC-Fräse mit 80.000,00 €. So viel hat sie im April gekostet. Inzwischen hat sie 12.000,00 € an Wert verloren. Aylin sagt: „So darf sie nicht in die Bilanz. Buch bitte die Abschreibung und schließ die Konten ab.“ Die anderen Maschinen lassen wir hier weg.

> [!GUT ZU WISSEN|zusammen|klasse=vor] Kurz erinnert: Buchen
> **Aktive Konten** (Maschinen, Bank): Zugang im Soll, Abgang im Haben. **Aufwand** steht im Soll.\
> **Buchungssatz: Soll an Haben.**

> [!AUFGABEN|nr=2.7|zusammen|stil=--spalte:'Das passiert'] Soll oder Haben?
> `0700 MA` ist ein aktives Bestandskonto. Der Wertverlust einer Anlage ist für den Betrieb ein **Aufwand**.
> 1. Kreuze an, auf welcher Seite gebucht wird. **(Hilfe)**
>
>    ```richtigfalsch werte="Soll/Haben"
>    [ ] Der Bestand auf 0700 MA wird kleiner.
>    [x] Auf einem Aufwandskonto kommt ein Aufwand dazu.
>    ```
> 2. Das Aufwandskonto heißt `6520 ABSA`, Abschreibungen auf Sachanlagen. Bilde den Buchungssatz für die Abschreibung der CNC-Fräse. Der Betrag bekommt die Zahl ①. **(Hilfe)**
>
>    ```buchung luecke
>    6520 ABSA | 12.000,00
>    an 0700 MA | 12.000,00
>    ```

> [!AUFGABEN|nr=2.7|zusammen] Vier Konten bis zur Bilanz
> Am Jahresende schließt du die Konten ab. Der Saldo (Unterschied der Seiten) eines Bestandskontos geht auf `8010 SBK` (Schlussbilanzkonto), der eines Aufwandskontos auf `8020 GUV` (Gewinn und Verlust).
> 3. Führe die vier Konten. **(Hilfe)**
>    <div class="bz"><b>a)</b> Trage den Buchungssatz aus Aufgabe 2.7.2 in <code>0700 MA</code> und <code>6520 ABSA</code> ein.</div>
>    <div class="bz"><b>b)</b> Berechne den Saldo von <code>0700 MA</code>. Das ist der Restbuchwert ②. Trage ihn auf der kleineren Seite ein und übertrage ihn auf <code>8010 SBK</code>.</div>
>    <div class="bz"><b>c)</b> Schließe <code>6520 ABSA</code> ab und übertrage den Saldo auf <code>8020 GUV</code>.</div>
>
>    ```tkonto
>    titel: 0700 MA
>    soll: 4400 VE | 80.000,00
>    haben: ?6520 ABSA | ?12.000,00
>    haben: ?8010 SBK | ?68.000,00
>    ---
>    titel: 6520 ABSA
>    soll: ?0700 MA | ?12.000,00
>    haben: ?8020 GUV | ?12.000,00
>    zeilen: 2
>    ```
>
>    ```tkonto
>    titel: 8010 SBK
>    soll: ?0700 MA | ?68.000,00
>    ---
>    titel: 8020 GUV
>    soll: ?6520 ABSA | ?12.000,00
>    ```
> 4. Bilde die beiden Buchungssätze für den Abschluss.
>    <div class="bz"><b>a)</b> <code>6520 ABSA</code> wird abgeschlossen.</div>
>
>    ```buchung luecke
>    8020 GUV | 12.000,00
>    an 6520 ABSA | 12.000,00
>    ```
>
>    <div class="bz"><b>b)</b> <code>0700 MA</code> wird abgeschlossen.</div>
>
>    ```buchung luecke
>    8010 SBK | 68.000,00
>    an 0700 MA | 68.000,00
>    ```

> [!AUFGABEN|nr=2.7|zusammen] Eine Fräse für 1,00 €
> In der Werkstatt steht noch die alte Fräse. Ihre Nutzungsdauer ist längst vorbei, aber Goran nutzt sie noch für kleine Arbeiten. In den Büchern steht sie mit 1,00 €.
> 5. Kreuze an, warum sie nicht mit 0,00 € in den Büchern steht.
>
>    ```ankreuzen
>    [ ] Für 1,00 € könnte Saitgig sie verkaufen.
>    [x] So sieht man in den Büchern, dass Saitgig sie noch besitzt und nutzt.
>    [ ] Der letzte Euro folgt im nächsten Jahr.
>    ```

> [!NEUES WORT|zusammen] Erinnerungswert
> Nutzt der Betrieb eine Anlage nach der Nutzungsdauer weiter, bleibt sie mit **1,00 €** in den Büchern stehen. Dieser Euro heißt **Erinnerungswert**. Die letzte Abschreibung ist dann um 1,00 € kleiner. Nutzt er die Anlage nicht mehr, wird sie bis auf 0,00 € abgeschrieben.

> [!AUFGABEN|nr=2.7|zusammen|klasse=werte] Das letzte Jahr der CNC-Fräse
> 6. In ihrem letzten Jahr steht die CNC-Fräse noch mit 4.000,00 € in den Büchern. Berechne für beide Fälle die letzte Abschreibung. **(Hilfe)**
>
>    | | Saitgig nutzt sie weiter | Saitgig nutzt sie nicht mehr |
>    |---|---|---|
>    | letzter Restbuchwert | 4.000,00 € | 4.000,00 € |
>    | letzte Abschreibung | [[3.999,00|32mm]] € | [[4.000,00|32mm]] € |
>    | Wert danach | [[1,00|32mm]] € | [[0,00|32mm]] € |

> [!MERKE|zusammen] Abschreibung am 31.12.
> **Die Abschreibung wirkt an zwei Stellen: Die Anlage steht mit weniger Wert in der Bilanz, und der Gewinn wird kleiner.**
>
> - Gebucht wird am 31.12., immer mit dem Betrag, der in dieses Jahr gehört.
> - Fahrzeuge, Computer und Möbel buchst du genauso. Statt `0700 MA` nimmst du ihr Konto.
> - Grundstücke werden nicht planmäßig abgeschrieben.

<div class="pause"><b>Pause.</b> Die Erarbeitung zu 2.7 ist geschafft. Die Übungen kannst du auch später machen.</div>
