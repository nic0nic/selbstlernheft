## 1.7 Hat sich Miriam verrechnet?

> [!DAS IST DER FALL]
> Es ist der 31.12.{{GJ}}. Miriam Achatz macht bei **Saitgig** den Jahresabschluss. Inhaber Jakob Seite wundert sich: „Am 1. Januar hatte ich 312.000,00 € Eigenkapital. Dazu kommen 100.000,00 € Gewinn. Miriam schreibt aber nur 377.000,00 € in die Bilanz. Hat sie sich verrechnet?“

> [!AUFGABEN|nr=1.7|zusammen] Teil 1: Das Privatkonto
> 1. Berechne, wie viel Eigenkapital Jakob erwartet und wie viel ihm fehlt.
>
>    Erwartet: [[312.000,00 + 100.000,00|55mm]] = [[412.000,00|32mm]] €
>
>    Es fehlen: [[35.000,00|30mm]] €

> [!MATERIAL|zusammen|klasse=liste] Was im Jahr {{GJ}} privat war
> | Vorgang | Weg | € im Jahr |
> |---|---|---|
> | Geld für den Haushalt auf Jakobs Girokonto (12 · 2.250,00 €) | Bank | 27.000,00 |
> | Jakobs Krankenversicherung und Altersvorsorge | Bank | 21.000,00 |
> | Jakobs Einkommen- und Kirchensteuer | Bank | 10.800,00 |
> | Spende an die Jugendmusikschule | Bank | 500,00 |
> | Bargeld für Lottes Geburtstag | Kasse | 200,00 |
> | Jakob zahlt eine Erbschaft ein. | Bank | 20.000,00 |
> | Jakob gibt seinen Kastenwagen in den Betrieb. | Fuhrpark | 4.500,00 |
>
> Rechne nur mit diesen sieben Posten, nicht mit anderen Beispielen aus dem Heft.

> [!AUFGABEN|nr=1.7] Konto füllen und Saldo bilden
> 2. Übertrage die sieben Beträge in das Konto `3001 P`. Schreibe das Gegenkonto davor. Lass auf der **rechten** Seite die dritte Zeile frei und ganz unten die Zeile für die Summen. **(Hilfe)**
>    ```tkonto luecke
>    titel: 3001 P
>    soll: 2800 BK | 27.000,00
>    soll: 2800 BK | 21.000,00
>    soll: 2800 BK | 10.800,00
>    soll: 2800 BK | 500,00
>    soll: 2880 KA | 200,00
>    haben: 2800 BK | 20.000,00
>    haben: 0840 FP | 4.500,00
>    saldo: 3000 EK
>    ```
> 3. Berechne den **Saldo**. Das ist der Unterschied zwischen den beiden Seiten.
>
>    Summe der Entnahmen (Soll): [[59.500,00|32mm]] €
>
>    Summe der Einlagen (Haben): [[24.500,00|32mm]] €
>
>    Saldo: [[35.000,00|32mm]] €
>
>    Vergleiche den Saldo mit Aufgabe 1.7.1. Er ist [[genauso groß|35mm]] wie der Betrag, der Jakob fehlt.

> [!AUFGABEN|nr=1.7] Wohin mit dem Saldo?
> 4. Beim Abschluss wandert der Saldo auf ein anderes Konto. Drei kommen infrage. Ergänze die Begründungen mit den Wörtern **Erfolg**, **Unterkonto** und der richtigen Kontonummer. **(Hilfe)**
>
>    Nicht auf `8020 GUV`, da Privates kein [[Erfolg|28mm]] des Unternehmens ist.
>
>    Nicht direkt auf `8010 SBK`, da `3001 P` nur ein [[Unterkonto|32mm]] ist.
>
>    Sondern auf [[3000 EK|30mm]], denn dazu gehört das Privatkonto.
> 5. Trage den Saldo jetzt in die freie Zeile bei Aufgabe 1.7.2 ein, davor das Konto aus 1.7.4. Schreibe unter beide Seiten die gleiche Summe. Bilde dann den Buchungssatz. **(Hilfe)**
>    ```buchung luecke
>    3000 EK | 35.000,00
>    an 3001 P | 35.000,00
>    ```

<div class="pause"><b>Pause.</b> Teil 1 ist geschafft. Vergleiche mit Lösung 1.7.5. Teil 2 dauert ungefähr 60 Minuten.</div>

> [!MERKE|zusammen] Das weißt du aus Teil 1
> Die Entnahmen sind um 35.000,00 € größer als die Einlagen. Der Saldo steht auf der **kleineren** Seite von `3001 P`, hier im Haben. Das Privatkonto **verringert** das Eigenkapital um diesen Saldo. Jetzt kann Miriam das Konto `3000 EK` abschließen.

> [!AUFGABEN|nr=1.7] Teil 2: Das Eigenkapital
> 6. Vervollständige das Konto (**AB** heißt Anfangsbestand): Trage den Gewinn (Gegenkonto `8020 GUV`) und den Saldo aus dem Privatkonto (Gegenkonto `3001 P`) ein. Berechne dann den Schlussbestand. Er geht an `8010 SBK`. **(Hilfe)**
>    ```tkonto
>    titel: 3000 EK
>    soll: ?3001 P | ?35.000,00
>    soll: ?8010 SBK | ?377.000,00
>    haben: AB | 312.000,00
>    haben: ?8020 GUV | ?100.000,00
>    ```
>    <div class="summen"><span>Summe: <span class="a" style="min-width:34mm">412.000,00</span></span><span>Summe: <span class="a" style="min-width:34mm">412.000,00</span></span></div>
> 7. Bilde die beiden Buchungssätze.
>    <div class="bz"><b>a)</b> Der Gewinn geht auf das Eigenkapital.</div>
>
>    ```buchung luecke
>    8020 GUV | 100.000,00
>    an 3000 EK | 100.000,00
>    ```
>
>    <div class="bz"><b>b)</b> Das Konto <code>3000 EK</code> wird abgeschlossen.</div>
>
>    ```buchung luecke
>    3000 EK | 377.000,00
>    an 8010 SBK | 377.000,00
>    ```

**Miriam hat richtig gerechnet.** Jakob hat übersehen, dass er privat mehr entnommen als eingelegt hat. Das kannst du ihm auch ohne Konten zeigen.

> [!AUFGABEN|nr=1.7|zusammen|klasse=geld] Dieselbe Rechnung untereinander
> 8. Ergänze die Vorzeichen und die Beträge. Berechne dann, um wie viel sich das Eigenkapital verändert hat. **(Hilfe)**
>
>    | | Eigenkapital im Jahr {{GJ}} | € |
>    |---|---|---|
>    | | Eigenkapital am 01.01. | 312.000,00 |
>    | [[+]] | Gewinn | [[100.000,00]] |
>    | [[–]] | Entnahmen | [[59.500,00]] |
>    | [[+]] | Einlagen | [[24.500,00]] |
>    | **=** | **Eigenkapital am 31.12.** | [[377.000,00]] |
>
>    Eigenkapitalveränderung im Jahr: [[377.000,00 – 312.000,00|55mm]] = [[65.000,00|32mm]] €
>
>    Das Eigenkapital ist also [[gestiegen|32mm]].

> [!AUFGABEN|nr=1.7|zusammen] Und wenn die Einlagen größer sind?
> 9. Angenommen, Jakobs Erbschaft wäre 71.000,00 € gewesen. Alles andere bleibt gleich. Schließe `3001 P` mit den Summen ab und bilde den Buchungssatz. Berechne das Eigenkapital am 31.12. **(Hilfe)**
>    ```tkonto
>    titel: 3001 P
>    soll: Entnahmen | 59.500,00
>    soll: ?3000 EK | ?16.000,00
>    haben: Einlagen | ?75.500,00
>    ```
>    <div class="summen"><span>Summe: <span class="a" style="min-width:34mm">75.500,00</span></span><span>Summe: <span class="a" style="min-width:34mm">75.500,00</span></span></div>
>
>    ```buchung luecke
>    3001 P | 16.000,00
>    an 3000 EK | 16.000,00
>    ```
>
>    Eigenkapital: [[312.000,00 + 100.000,00 + 16.000,00|85mm]] = [[428.000,00|32mm]] €

> [!AUFGABEN|nr=1.7|zusammen] Rückwärts: Wie hoch war der Gewinn?
> Emils Schwester hat einen kleinen Laden. Sie kennt ihren Gewinn nicht, nur ihr Eigenkapital: am 01.01. waren es 180.000,00 €, am 31.12. sind es 195.000,00 €.
> 10. Ermittle den Gewinn in drei Schritten. **(Hilfe)**
>     <div class="bz"><b>a)</b> Das Eigenkapital ist um <span class="a" style="min-width:32mm">15.000,00</span> € gestiegen.</div>
>     <div class="bz"><b>b)</b> Sie hat im Jahr 40.000,00 € privat entnommen. Entnahmen verkleinern das Eigenkapital, sind aber kein Aufwand. Musst du sie dazurechnen oder abziehen? <span class="a" style="min-width:36mm">dazurechnen</span></div>
>     <div class="bz">Rechnung: <span class="a" style="min-width:55mm">15.000,00 + 40.000,00</span> = <span class="a" style="min-width:32mm">55.000,00</span> €</div>
>     <div class="bz"><b>c)</b> In den Unterlagen findet sie eine Einlage von 30.000,00 €. Einlagen vergrößern das Eigenkapital, sind aber kein Ertrag. Dazurechnen oder abziehen? <span class="a" style="min-width:36mm">abziehen</span></div>
>     <div class="bz">Rechnung: <span class="a" style="min-width:55mm">55.000,00 – 30.000,00</span> = <span class="a" style="min-width:32mm">25.000,00</span> € <b>Gewinn</b></div>

> [!MERKE|zusammen] Privatkonto abschließen und Eigenkapital berechnen
> <div class="faelle"><div><b>Fall 1: Entnahmen größer als Einlagen</b><table class="tk"><tr class="tt"><td>Soll</td><th colspan="2">3001 P</th><td class="r">Haben</td></tr><tr><td colspan="2">Entnahmen</td><td colspan="2" class="m">Einlagen</td></tr><tr><td colspan="2"></td><td colspan="2" class="m sal"><b>Saldo</b></td></tr></table><p><code>3000 EK</code> <b>an</b> <code>3001 P</code><br>Das Privatkonto <b>verringert</b> das Eigenkapital um den Saldo.</p></div><div><b>Fall 2: Einlagen größer als Entnahmen</b><table class="tk"><tr class="tt"><td>Soll</td><th colspan="2">3001 P</th><td class="r">Haben</td></tr><tr><td colspan="2">Entnahmen</td><td colspan="2" class="m">Einlagen</td></tr><tr><td colspan="2" class="sal"><b>Saldo</b></td><td colspan="2" class="m"></td></tr></table><p><code>3001 P</code> <b>an</b> <code>3000 EK</code><br>Das Privatkonto <b>erhöht</b> das Eigenkapital um den Saldo.</p></div></div>
>
> Gewinn: `8020 GUV` **an** `3000 EK`, bei Verlust umgekehrt. Zum Schluss: `3000 EK` **an** `8010 SBK`
>
> Ob das Eigenkapital im ganzen Jahr steigt oder sinkt, hängt vom Privatkonto **und** vom Gewinn oder Verlust ab.
>
> <div class="faelle"><div><b>Vorwärts: Eigenkapital gesucht</b><table class="sch"><tr><td></td><td>Eigenkapital am 01.01.</td></tr><tr><td>+</td><td>Gewinn (bei Verlust: –)</td></tr><tr><td>–</td><td>Entnahmen</td></tr><tr><td>+</td><td>Einlagen</td></tr><tr class="e"><td>=</td><td>Eigenkapital am 31.12.</td></tr></table></div><div><b>Rückwärts: Gewinn gesucht</b><table class="sch"><tr><td></td><td>Eigenkapital am 31.12.</td></tr><tr><td>–</td><td>Eigenkapital am 01.01.</td></tr><tr><td>+</td><td>Entnahmen</td></tr><tr><td>–</td><td>Einlagen</td></tr><tr class="e"><td>=</td><td>Gewinn (negativ: Verlust)</td></tr></table></div></div>
>
> Die Rechnung rückwärts heißt **Eigenkapitalvergleich**. Suchst du das Eigenkapital am 01.01., gehst du genauso vor: vom 31.12. aus zurückrechnen und jedes Vorzeichen umdrehen.

> [!VERKNÜPFUNG|klasse=vk]
> Das Muster kennst du schon: Auch andere Unterkonten schließt du über ihr Hauptkonto ab, zum Beispiel `6001 BZKR` über `6000 AWR`.
