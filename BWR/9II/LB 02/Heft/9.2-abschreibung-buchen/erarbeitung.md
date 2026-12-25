## 2.7 Der Wertverlust kommt ins Buch

> [!DAS IST DER FALL|zusammen]
> Es ist der 31.12.{{GJ}}. Die CNC-Fräse steht mit 80.000,00 € auf `0700 MA`. Seit April hat sie 12.000,00 € an Wert verloren. Aylin sagt: „So darf sie nicht in die Bilanz. Buch bitte die Abschreibung und schließ die Konten ab.“

> [!GUT ZU WISSEN|zusammen|klasse=vor] Kurz erinnert: Buchen
> **Aktive Konten** (Maschinen, Bank): Zugang im Soll, Abgang im Haben. **Aufwand** steht im Soll.\
> **Buchungssatz: Soll an Haben.**

> [!AUFGABEN|nr=2.7|stil=--spalte:'Das passiert'] Soll oder Haben?
> 1. Der Wertverlust einer Anlage ist für den Betrieb ein **Aufwand**. Kreuze an, auf welcher Seite gebucht wird. **(Hilfe)**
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
>
> Auf `0700 MA` stehen **alle Maschinen** zusammen. Schon eingetragen sind der Anfangsbestand (AB), der Kauf der CNC-Fräse (`4400 VE`) und 48.000,00 € Abschreibung für die übrigen Maschinen. Auf `6520 ABSA` stehen außerdem 30.000,00 € für andere Anlagen, zum Beispiel Fahrzeuge. **Es fehlt nur noch die Abschreibung der CNC-Fräse.**
> 3. Führe die vier Konten. **(Hilfe)**
>    <div class="bz"><b>a)</b> Trage den Buchungssatz aus Aufgabe 2.7.2 in <code>0700 MA</code> und <code>6520 ABSA</code> ein.</div>
>    <div class="bz"><b>b)</b> Berechne den Saldo ② von <code>0700 MA</code>. So viel sind alle Maschinen zusammen noch wert. Trage ihn auf der kleineren Seite ein, bilde die Summen und übertrage ihn auf <code>8010 SBK</code>.</div>
>    <div class="bz"><b>c)</b> Schließe <code>6520 ABSA</code> ab und übertrage den Saldo auf <code>8020 GUV</code>.</div>
>
>    ```tkonto
>    titel: 0700 MA
>    soll: AB | 260.000,00
>    soll: 4400 VE | 80.000,00
>    haben: 6520 ABSA | 48.000,00
>    haben: ?6520 ABSA | ?12.000,00
>    haben: ?8010 SBK | ?280.000,00
>    summe: ?
>    ---
>    titel: 6520 ABSA
>    soll: 0700 MA | 48.000,00
>    soll: mehrere | 30.000,00
>    soll: ?0700 MA | ?12.000,00
>    haben: ?8020 GUV | ?90.000,00
>    summe: ?
>    ```
>
>    ```tkonto
>    titel: 8010 SBK
>    soll: ?0700 MA | ?280.000,00
>    ---
>    titel: 8020 GUV
>    soll: ?6520 ABSA | ?90.000,00
>    ```

> [!AUFGABEN|nr=2.7|zusammen] Die Konten abschließen
> 4. Bilde die beiden Buchungssätze für den Abschluss.
>    <div class="bz"><b>a)</b> <code>6520 ABSA</code> wird abgeschlossen.</div>
>
>    ```buchung luecke
>    8020 GUV | 90.000,00
>    an 6520 ABSA | 90.000,00
>    ```
>
>    <div class="bz"><b>b)</b> <code>0700 MA</code> wird abgeschlossen.</div>
>
>    ```buchung luecke
>    8010 SBK | 280.000,00
>    an 0700 MA | 280.000,00
>    ```

> [!AUFGABEN|nr=2.7|zusammen] Eine Fräse für 1,00 €
> In der Werkstatt steht noch die alte Fräse. Ihre Nutzungsdauer ist längst vorbei, aber Goran nutzt sie noch für kleine Arbeiten. In den Büchern steht sie mit 1,00 €.
> Z4. Kreuze an, warum sie nicht mit 0,00 € in den Büchern steht.
>
>    ```ankreuzen
>    [ ] Für 1,00 € könnte Saitgig sie verkaufen.
>    [x] So sieht man in den Büchern, dass Saitgig sie noch besitzt und nutzt.
>    [ ] Der letzte Euro folgt im nächsten Jahr.
>    ```

> [!NEUES WORT|zusammen] Erinnerungswert
> Nutzt der Betrieb eine Anlage nach der Nutzungsdauer weiter, bleibt **1,00 €** in den Büchern stehen: der **Erinnerungswert**. Er zeigt, dass die Anlage noch da ist. Die letzte Abschreibung ist dann um 1,00 € kleiner. Nutzt er die Anlage nicht mehr, wird sie bis auf 0,00 € abgeschrieben.

> [!AUFGABEN|nr=2.7|zusammen|klasse=werte] Das letzte Jahr der CNC-Fräse
> 5. In ihrem letzten Jahr steht die CNC-Fräse noch mit 4.000,00 € in den Büchern. Berechne für beide Fälle die letzte Abschreibung. **(Hilfe)**
>
>    | | Saitgig nutzt sie weiter | Saitgig nutzt sie nicht mehr |
>    |---|---|---|
>    | letzter Restbuchwert | 4.000,00 € | 4.000,00 € |
>    | letzte Abschreibung | [[3.999,00|34mm!important]] € | [[4.000,00|34mm!important]] € |
>    | Wert danach | [[1,00|34mm!important]] € | [[0,00|34mm!important]] € |

> [!MERKE|zusammen] Abschreibung am 31.12.
> **Die Abschreibung wirkt an zwei Stellen: Die Anlage steht mit weniger Wert in der Bilanz, und der Gewinn wird kleiner.**
>
> - Gebucht wird am 31.12., immer mit dem Betrag, der in dieses Jahr gehört.
> - Fahrzeuge, Computer und Möbel buchst du genauso. Statt `0700 MA` nimmst du ihr Konto.
> - Grundstücke werden nicht planmäßig abgeschrieben.
