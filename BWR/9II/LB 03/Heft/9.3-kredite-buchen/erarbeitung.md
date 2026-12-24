## 3.7 Zwei Zahlen für einen Kredit

> [!DAS IST DER FALL|zusammen]
> Ein neuer Fall mit eigenen Zahlen: Saitgig hat für eine computergesteuerte Oberfräse (CNC-Fräse) ein Abzahlungsdarlehen aufgenommen. Heute ist das Geld da. Du hilfst Aylin in der Buchhaltung. Im Vertrag und auf dem Kontoauszug stehen verschiedene Zahlen:
>
> <div class="karten k1"><div><b>Darlehensvertrag</b><p>Disagio: 1 % ②, Darlehen: 80.000,00 € ③, Zinsen: 4,5 % im Jahr<br>Laufzeit: 5 Jahre, Tilgung: 16.000,00 € am Ende jedes Jahres</p></div></div>
>
> ```beleg kontoauszug
> inhaber: saitgig
> nr: 31
> datum: 05.05.{{GJ}}
> alt: 39.000,00
> buchung: 04.05. | Auszahlung Darlehen ① | CNC-Fräse | 79.200,00
> ```

> [!AUFGABEN|nr=3.7|zusammen] Welche Zahl gehört auf das Schuldenkonto?
> Darlehen über mehr als ein Jahr stehen auf `4250 LBKV` (langfristige Bankverbindlichkeiten). Auf diesem Konto stehen neue Schulden im **Haben**, jede Tilgung steht im **Soll**.
> 1. Aylin trägt zur Probe die Zahl vom Kontoauszug ① ein. In den 5 Jahren kommen dann fünf Tilgungen dazu.
>    <div class="bz"><b>a)</b> Berechne, wie viel Saitgig insgesamt tilgt, und trage es ein.</div>
>
>    ```tkonto
>    titel: 4250 LBKV
>    soll: 5 Tilgungen zu 16.000,00 € | ?80.000,00
>    haben: Auszahlung ① | 79.200,00
>    ```
>
>    <div class="bz"><b>b)</b> Berechne, wie viel Saitgig damit mehr getilgt hätte, als im Haben steht. Gib dann an, welcher Betrag von Anfang an im Haben stehen muss.</div>
>
>    [[80.000,00 – 79.200,00|44mm]] = [[800,00|22mm]] € zu viel, ins Haben gehören [[80.000,00|28mm]] €

> [!ZUR ERINNERUNG|zusammen|klasse=vor] Soll an Haben
> Vor „an“ steht das Soll, nach „an“ das Haben.\
> Bank und Forderungen: mehr im Soll, weniger im Haben. Schulden: umgekehrt.\
> Aufwand im Soll, Ertrag im Haben.

> [!AUFGABEN|nr=3.7|zusammen] Die Auszahlung buchen
> Das **Disagio** ist der Teil, den die Bank gleich einbehält. Es zählt wie Zinsen, die Saitgig im Voraus zahlt. Zinsen sind Aufwand, dafür gibt es das Konto `7510 ZAW` (Zinsaufwendungen).
> 2. Bereite die Buchung der Auszahlung vor und bilde den Buchungssatz. **(Hilfe)**
>    <div class="bz"><b>a)</b> Berechne das Disagio: 1 % vom Darlehen.</div>
>
>    [[80.000,00 · 1 : 100|52mm]] = [[800,00|28mm]] € ②
>
>    <div class="bz"><b>b)</b> Bilde den Buchungssatz. Überlege bei ①, ② und ③, auf welches Konto und auf welche Seite der Betrag gehört.</div>
>
>    ```buchung luecke
>    2800 BK | 79.200,00
>    7510 ZAW | 800,00
>    an 4250 LBKV | 80.000,00
>    ```

> [!AUFGABEN|nr=3.7|zusammen] Die erste Rate
> Ein Jahr später bucht die Bank die erste Rate vom Konto ab: 19.600,00 €. Darin stecken 3.600,00 € Zinsen und 16.000,00 € Tilgung.
> 3. Bilde den Buchungssatz. Die Tilgung macht die Schulden kleiner. **(Hilfe)**
>
>    ```buchung luecke
>    7510 ZAW | 3.600,00
>    4250 LBKV | 16.000,00
>    an 2800 BK | 19.600,00
>    ```

> [!AUFGABEN|nr=3.7|zusammen] Was ändert sich?
> Nur Aufwendungen und Erträge ändern den Gewinn. Wer Schulden zurückzahlt, hat keinen Aufwand.
> 4. Trage ein, was steigt (**+**), was sinkt (**–**) und was gleich bleibt (**0**). Die erste Zeile ist fertig.
>
>    | Vorgang | Bankguthaben | Schulden | Gewinn |
>    |---|---|---|---|
>    | Auszahlung mit Disagio | + | + | – |
>    | Zinsen zahlen | [[–]] | [[0]] | [[–]] |
>    | Tilgung zahlen | [[–]] | [[–]] | [[0]] |

> [!AUFGABEN|nr=3.7|zusammen] Ein kurzer Kredit
> Läuft ein Kredit höchstens ein Jahr, steht er auf `4200 KBKV` (kurzfristige Bankverbindlichkeiten).
> 5. Saitgig nimmt für 6 Monate einen Kredit über 10.000,00 € auf, ohne Disagio. Das Geld ist auf dem Bankkonto. Bilde den Buchungssatz.
>
>    ```buchung luecke
>    2800 BK | 10.000,00
>    an 4200 KBKV | 10.000,00
>    ```

> [!MERKE|zusammen] Kredite buchen
> **Auf dem Schuldenkonto steht immer der ganze Kreditbetrag**, denn so viel muss man zurückzahlen.
>
> | Vorgang | Buchungssatz |
> |---|---|
> | Auszahlung mit Disagio | **2800 BK** (Auszahlungsbetrag) und **7510 ZAW** (Disagio) an **4250 LBKV** (Kreditbetrag) |
> | Zinsen | **7510 ZAW** an **2800 BK** |
> | Tilgung | **4250 LBKV** an **2800 BK** |
>
> Laufzeit bis zu einem Jahr: **4200 KBKV** statt 4250 LBKV
>
> Zinsen und Disagio sind Aufwand und senken den Gewinn. Die Tilgung ist **kein** Aufwand.
>
> <p class="klein">Wir buchen das Disagio wie in der Abschlussprüfung sofort ganz als Aufwand. In der 10. Klasse lernst du die Rechnungsabgrenzung. Mit ihr ordnet man Zahlungen dem richtigen Geschäftsjahr zu.</p>
