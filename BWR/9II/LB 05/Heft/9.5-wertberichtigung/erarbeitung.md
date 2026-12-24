## 5.4 Was sind die Forderungen am 31.12. wert?

> [!DAS IST DER FALL|zusammen]
> Es ist der 31.12.{{GJ}}. Miriam, die Leiterin der Verwaltung, zählt für den Jahresabschluss alle offenen Forderungen zusammen: 171.360,00 €. „So viel kommt nie herein“, sagt sie. „Fest steht aber noch bei keinem Kunden ein Verlust.“ Was sind die Forderungen wert? Du rechnest es für Jakob aus und buchst.

> [!ZUR ERINNERUNG|zusammen] Wann ändert sich die Umsatzsteuer? (aus 5.3)
> **Die Umsatzsteuer steht seit dem Verkauf im Konto.**
> 1. Steht fest, dass Geld verloren ist → Umsatzsteuer des verlorenen Teils ins **Soll**.
> 2. Kommt abgeschriebenes Geld doch noch → Umsatzsteuer darauf ins **Haben**.
> 3. In allen anderen Fällen → Umsatzsteuer **nicht anfassen**.

> [!AUFGABEN|nr=5.4|zusammen] Teil A: Der schlimmste Fall
> Bei drei Kunden ist die Zahlung unsicher. Ihre Forderungen stehen auf `2470 ZWFO` (zweifelhafte Forderungen). Einer davon ist Griffbrett Hollerbach. Der Laden schuldet Saitgig 5.950,00 € brutto, also mit 19 % Umsatzsteuer.
> 1. Angenommen, es steht fest: Hollerbach zahlt gar nichts.
>    <div class="bz"><b>a)</b> Berechne, wie viel Jakob dann wirklich verliert.</div>
>
>    [[5.950,00 : 1,19|60mm]] = [[5.000,00|28mm]] €
>
>    <div class="bz"><b>b)</b> Begründe, warum er nicht die ganzen 5.950,00 € verliert.</div>
>
>    [[linien 2]]
>    Lösung: Bei einem Ausfall wird die Umsatzsteuer korrigiert. Verloren ist nur der Nettobetrag.

> [!AUFGABEN|nr=5.4|zusammen|klasse=werte] Drei Kunden, drei Schätzungen
> In Wirklichkeit steht noch bei keinem Kunden etwas fest. Miriam schätzt deshalb für jeden **einzeln**, wie viel Prozent ausfallen (Spalte „Ausfall“). Verlieren kann Jakob nur den Nettobetrag, deshalb rechnet man die Prozente immer vom **Nettobetrag**.
> 2. Berechne die geschätzten Ausfälle in Euro und ihre Summe ①. **(Hilfe)**
>
>    | Kunde | brutto | netto | Ausfall | in € |
>    |---|---|---|---|---|
>    | **Griffbrett Hollerbach e. K.** (Straubing)<br>Das Insolvenzverfahren läuft. | 5.950,00 € | [[5.000,00|23mm]] € | 60 % | [[3.000,00|23mm]] € |
>    | **Musikhaus Taktstrich GmbH** (Rosenheim)<br>Dreimal gemahnt, bittet um Aufschub. | 19.040,00 € | [[16.000,00|23mm]] € | 25 % | [[4.000,00|23mm]] € |
>    | **Klampfenstadl Zirngibl e. K.** (Cham)<br>Insolvenzantrag, fast kein Vermögen mehr. | 3.570,00 € | [[3.000,00|23mm]] € | 90 % | [[2.700,00|23mm]] € |
>    | **Summe** | **28.560,00 €** | | | ① [[9.700,00|23mm]] € |

> [!AUFGABEN|nr=5.4|zusammen] Buchen wie beim Ausfall?
> Aylin aus der Buchhaltung fragt: „Soll ich Miriams Schätzung buchen wie einen Ausfall?“ Fällt eine Forderung ganz aus, heißt der Buchungssatz: `6950 ABFO` und `4800 UST` an `2470 ZWFO`.
> 3. Prüfe Aylins Vorschlag am Beispiel Hollerbach. **(Hilfe)**
>    <div class="bz"><b>a)</b> Steht der Verlust schon fest? Begründe kurz.<br><span class="a" style="min-width:160mm">Nein, er ist nur geschätzt.</span></div>
>    <div class="bz"><b>b)</b> Darf die Forderung vom Konto <code>2470 ZWFO</code> verschwinden? Begründe kurz.<br><span class="a" style="min-width:160mm">Nein, Hollerbach schuldet das Geld weiter und zahlt vielleicht doch.</span></div>
>    <div class="bz"><b>c)</b> Welche der drei Regeln zur Umsatzsteuer gilt hier? Gib an, was das für <code>4800 UST</code> bedeutet.<br><span class="a" style="min-width:160mm">Regel Nr. 3: Die Umsatzsteuer nicht anfassen.</span></div>

> [!NEUES WORT|zusammen] Einzelwertberichtigung
> Die Forderungen bleiben also auf `2470 ZWFO` stehen. Was davon wohl fehlen wird, kommt auf ein eigenes Konto daneben, `3670 EWB`. Es ist ein **Gegenposten**: Was die Forderungen wohl wert sind, sieht man erst, wenn man ihn in Gedanken von ihnen abzieht. Weil man jeden Kunden einzeln schätzt, heißt das **Einzelwertberichtigung**.
>
> ![Links das Konto 2470 ZWFO mit 28.560,00 Euro im Soll, rechts daneben als Gegenposten das Konto 3670 EWB mit der Summe der geschätzten Ausfälle im Haben|88%](../../Ressources/gegenposten.svg)
>
> Der geschätzte Verlust ist ein Aufwand, genau wie beim Ausfall. Er kommt auf `6950 ABFO` (Abschreibungen auf Forderungen).

> [!AUFGABEN|nr=5.4|zusammen] Die Schätzung buchen
> 4. Bilde den Buchungssatz für die Einzelwertberichtigung ① für alle drei Kunden zusammen. **(Hilfe)**
>
>    ```buchung luecke
>    6950 ABFO | 9.700,00
>    an 3670 EWB | 9.700,00
>    ```

> [!MERKE|zusammen|braucht=5.4.10, 5.4.11, 5.4.14] Buchungskarte: Einzelwertberichtigung (EWB)
> | Anlass | Buchungssatz | Brutto oder netto? | Umsatzsteuer |
> |---|---|---|---|
> | **31.12., zweifelhafte Forderungen** | `6950 ABFO`<br>an `3670 EWB` | netto, davon der geschätzte Ausfall in %, für jeden Kunden einzeln | nicht anfassen, der Verlust ist nur geschätzt |
>
> Beim Ausfall verschwindet die Forderung selbst vom Konto. Das ist eine **direkte Abschreibung**. Bei der Wertberichtigung bleibt sie stehen und bekommt einen Gegenposten. Das ist eine **indirekte Abschreibung**.

<div class="pause"><b>Pause.</b> Teil A ist geschafft, für heute reicht das. Teil B dauert ungefähr 30 Minuten.</div>

> [!AUFGABEN|nr=5.4|zusammen|klasse=werte] Teil B: Auch einwandfreie Kunden zahlen manchmal nicht
> Die übrigen Kunden gelten als einwandfrei. Trotzdem fällt später meist ein kleiner Teil aus. Miriam hat nachgesehen, wie das in zwei früheren Jahren war. Ob von den Forderungen aus {{GJ-1}} alle bezahlt werden, steht noch nicht fest.
> 5. Werte die beiden Jahre aus.
>    <div class="bz"><b>a)</b> Berechne die Summen.</div>
>
>    | | einwandfreie Forderungen (netto) | davon später ausgefallen |
>    |---|---|---|
>    | 31.12.{{GJ-3}} | 90.000,00 € | 810,00 € |
>    | 31.12.{{GJ-2}} | 110.000,00 € | 1.190,00 € |
>    | **zusammen** | [[200.000,00|30mm]] € | [[2.000,00|30mm]] € |
>
>    <div class="bz"><b>b)</b> Berechne, wie viel Prozent in beiden Jahren zusammen ausgefallen sind.</div>
>
>    [[2.000,00 · 100 : 200.000,00|70mm]] = [[1|20mm]] %
>
>    <div class="bz"><b>c)</b> Begründe, warum Miriam hier nicht jeden Kunden einzeln schätzen kann.<br><span class="a" style="min-width:160mm">Niemand weiß, welcher einwandfreie Kunde später nicht zahlt.</span></div>

> [!NEUES WORT|zusammen] Pauschalwertberichtigung
> Für alle einwandfreien Forderungen zusammen nimmt man **denselben Prozentsatz**. Das nennt man pauschal, daher der Name **Pauschalwertberichtigung**. Miriam rechnet auch für {{GJ}} mit 1 %. In Aufgaben ist der Prozentsatz angegeben. Der Gegenposten heißt `3680 PWB`.

> [!AUFGABEN|nr=5.4|zusammen|klasse=geld] Erst sortieren, dann rechnen
> Alle Forderungen zusammen betragen am 31.12.{{GJ}} 171.360,00 €. Die drei zweifelhaften machen davon 28.560,00 € aus.
> 6. Berechne die Pauschalwertberichtigung ②. **(Hilfe)**
>    <div class="bz"><b>a)</b> Fülle das Schema aus.</div>
>
>    | | | |
>    |---|---|---|
>    | | alle Forderungen (brutto) | 171.360,00 € |
>    | – | zweifelhafte Forderungen (brutto) | [[28.560,00 €]] |
>    | = | einwandfreie Forderungen (brutto) | [[142.800,00 €]] |
>    | | einwandfreie Forderungen netto (: 1,19) | [[120.000,00 €]] |
>    | | davon 1 % = Pauschalwertberichtigung ② | [[1.200,00 €]] |
>
>    <div class="bz"><b>b)</b> Begründe, warum die zweifelhaften Forderungen zuerst abgezogen werden.<br><span class="a" style="min-width:160mm">Sie sind schon einzeln berichtigt und würden sonst zweimal berichtigt.</span></div>
> 7. Bilde den Buchungssatz für die Pauschalwertberichtigung ②. Gehe vor wie bei der Einzelwertberichtigung.
>
>    ```buchung luecke
>    6950 ABFO | 1.200,00
>    an 3680 PWB | 1.200,00
>    ```

> [!MERKE|zusammen|braucht=5.4.12, 5.4.13, 5.4.14] Buchungskarte: Pauschalwertberichtigung (PWB)
> | Anlass | Buchungssatz | Brutto oder netto? | Umsatzsteuer |
> |---|---|---|---|
> | **31.12., einwandfreie Forderungen** | `6950 ABFO`<br>an `3680 PWB` | netto, davon ein Prozentsatz für alle zusammen | nicht anfassen, der Verlust ist nur geschätzt |
>
> **Reihenfolge:** zuerst EWB, dann PWB. Sonst wird dieselbe Forderung zweimal berichtigt.

> [!AUFGABEN|nr=5.4|zusammen|klasse=geld] Antwort für Jakob
> 8. Berechne, was die Forderungen am 31.12.{{GJ}} wert sind.
>
>    | | | |
>    |---|---|---|
>    | | alle Forderungen | 171.360,00 € |
>    | – | Einzelwertberichtigung ① | [[9.700,00 €]] |
>    | – | Pauschalwertberichtigung ② | [[1.200,00 €]] |
>    | = | **Wert der Forderungen** | [[160.460,00 €]] |
> 9. Aylin will wissen, was sich durch deine beiden Buchungen geändert hat. **(Hilfe)**
>    <div class="bz"><b>a)</b> Haben sich <code>2400 FO</code> und <code>2470 ZWFO</code> geändert? Begründe kurz.<br><span class="a" style="min-width:160mm">Nein, die Berichtigungen stehen auf eigenen Konten, 3670 EWB und 3680 PWB.</span></div>
>    <div class="bz"><b>b)</b> Berechne, um wie viel der Gewinn sinkt: <span class="a" style="min-width:52mm">9.700,00 + 1.200,00</span> = <span class="a" style="min-width:28mm">10.900,00</span> €</div>

> [!VERKNÜPFUNG|klasse=vk]
> Eine Maschine wird direkt abgeschrieben: Ihr Wertverlust geht vom Konto `0700 MA` weg (Lernbereich 2). Abschreibungen und Wertberichtigungen bucht man am 31.12., bevor man die Konten abschließt. In der Prüfung heißen sie deshalb **vorbereitende Abschlussbuchungen**. Weitere folgen in der 10. Klasse.
