## 5.3 Wie viel hat Jakob wirklich verloren?

> [!DAS IST DER FALL|zusammen]
> Es ist der 20. Juli {{GJ}}. Das Bandwerk Ottenhofer schuldet Saitgig 9.520,00 €. Im Juni hat es Insolvenz beantragt, seitdem ist die Forderung zweifelhaft und umgebucht. Heute schreibt das Amtsgericht: Der Antrag ist **mangels Masse** abgewiesen, das Vermögen reicht nicht einmal für die Kosten des Verfahrens. Herr Ottenhofer muss auch mit seinem eigenen Geld für die Firma einstehen (er **haftet** privat). Aber er hat selbst kein Vermögen mehr. Der Auszubildende Ben sagt: „Dann haben wir 9.520,00 € verloren.“ Aylin aus der Buchhaltung sagt: „Nein, 8.000,00 €.“ Du klärst, wer recht hat.

> [!AUFGABEN|nr=5.3|zusammen] Teil A: Zurück zum Verkauf
> Im Februar hat Saitgig dem Bandwerk Gitarren und Bässe für 9.520,00 € verkauft. In diesem Betrag stecken 19 % Umsatzsteuer.
> 1. Ergänze, was Aylin damals gebucht hat. Berechne dafür zuerst den Nettobetrag.
>
>    [[9.520,00 : 1,19|60mm]] = [[8.000,00|30mm]] €
>
>    ```buchung
>    2400 FO | 9.520,00
>    an 5000 UEFE | ?8.000,00
>    4800 UST | ?1.520,00
>    ```

> [!AUFGABEN|nr=5.3|zusammen|klasse=werte] Drei Möglichkeiten im Vergleich
> Die Umsatzsteuer gehört nicht Saitgig, sondern dem Finanzamt. Sie steht deshalb als Schuld auf `4800 UST` im Haben. Vergleiche drei Möglichkeiten:
>
> - **Zeile A:** Der Kunde zahlt alles.
> - **Zeile B:** Der Kunde zahlt nichts. Das Finanzamt will die Umsatzsteuer trotzdem.
> - **Zeile C:** Der Kunde zahlt nichts. Das Finanzamt verzichtet auf die Umsatzsteuer.
>
> 2. Finde heraus, wie Ben und Aylin auf ihre Zahlen kommen. **(Hilfe)**
>    <div class="bz"><b>a)</b> Ergänze die Tabelle. Zeile A ist fertig. In der letzten Spalte vergleichst du immer mit Zeile A.</div>
>
>    | | Kunde zahlt | – Finanzamt bekommt | = Saitgig bleiben | So viel fehlt gegenüber Zeile A |
>    |---|---|---|---|---|
>    | A | 9.520,00 | 1.520,00 | 8.000,00 | 0,00 |
>    | B | 0,00 | [[1.520,00|26mm]] | [[–1.520,00|26mm]] | [[9.520,00|26mm]] |
>    | C | 0,00 | [[0,00|26mm]] | [[0,00|26mm]] | [[8.000,00|26mm]] |
>
>    <div class="bz"><b>b)</b> Ben denkt an Zeile <span class="a" style="min-width:14mm">B</span>, Aylin an Zeile <span class="a" style="min-width:14mm">C</span>.</div>

> [!AUFGABEN|nr=5.3|zusammen] Den Ausfall buchen
> **Es gilt Zeile C, Aylin hat recht.** Steht fest, dass das Geld nicht mehr kommt, wird die Umsatzsteuer korrigiert. Hat Saitgig sie schon ans Finanzamt gezahlt, wird sie verrechnet.
>
> Für die Buchung drehst du den Buchungssatz vom Verkauf um: Forderung und Umsatzsteuer wechseln die Seite. Nur die Umsatzerlöse bleiben, denn verkauft hat Saitgig ja. An ihre Stelle tritt ein Aufwand, `6950 ABFO` (Abschreibungen auf Forderungen). Man sagt: Die Forderung wird **abgeschrieben**.
> 3. Bilde den Buchungssatz für den Ausfall der Forderung an das Bandwerk Ottenhofer. Überlege zuerst, auf welchem Konto sie seit Juni steht. **(Hilfe)**
>
>    ```buchung luecke
>    6950 ABFO | 8.000,00
>    4800 UST | 1.520,00
>    an 2470 ZWFO | 9.520,00
>    ```

> [!MERKE|zusammen|braucht=5.3.7, 5.3.13] Wann ändert sich die Umsatzsteuer?
> **Die Umsatzsteuer steht seit dem Verkauf im Konto.**
>
> 1. Steht fest, dass Geld verloren ist → Umsatzsteuer des verlorenen Teils ins **Soll**.
> 2. Kommt abgeschriebenes Geld doch noch → Umsatzsteuer darauf ins **Haben**.
> 3. In allen anderen Fällen → Umsatzsteuer **nicht anfassen**.
>
> <p class="klein">Die Regel gilt für alle Buchungen in diesem Lernbereich, die nach dem Verkauf kommen.</p>

> [!GUT ZU WISSEN|zusammen] Ausfall ohne Vorwarnung
> Manchmal fällt eine Forderung aus, die noch als einwandfrei gilt. Dann wurde sie nie umgebucht. Im Haben steht `2400 FO` statt `2470 ZWFO`, sonst bleibt alles gleich.

<div class="pause"><b>Pause.</b> Teil A ist geschafft, für heute reicht das. Teil B dauert ungefähr 50 Minuten.</div>

> [!AUFGABEN|nr=5.3|zusammen|klasse=geld doppelt] Teil B: 10. Dezember: Ein Teil kommt doch
> Die Gitarrenstube Wiesgruber schuldet Saitgig 11.900,00 €, die Forderung steht auf `2470 ZWFO`. Jetzt ist das Insolvenzverfahren zu Ende. Die **Insolvenzquote** beträgt 40 %: So viel Prozent der Forderung überweist der Insolvenzverwalter. Mehr kommt nicht.
>
> Verloren ist nur, was nicht bezahlt wird. Dieser **Bruttoausfall** enthält noch Umsatzsteuer, er entspricht 119 %. Der **Nettoausfall** entspricht 100 %.
> 4. Berechne, wie viel ankommt und wie viel verloren ist. Zur Kontrolle: Der Nettoausfall beträgt 6.000,00 €. **(Hilfe)**
>
>    | | Forderung an Wiesgruber | Anteil | € |
>    |---|---|---|---|
>    | | Zweifelhafte Forderung ④ | 100 % | 11.900,00 |
>    | – | Zahlungseingang ① | 40 % | [[4.760,00]] |
>    | = | Bruttoausfall | 60 % | [[7.140,00]] |
>    | – | Nettoausfall (Bruttoausfall : 1,19) ② | | [[6.000,00]] |
>    | = | Umsatzsteuer im Ausfall ③ | | [[1.140,00]] |

> [!AUFGABEN|nr=5.3|zusammen] Prüfen und buchen
> 5. Emil aus dem Verkauf rechnet die Umsatzsteuer anders: „19 % von 7.140,00 € sind 1.356,60 €.“ Erkläre, was er falsch macht. **(Hilfe)**
>
>    [[linien 2]]
>    Lösung: 7.140,00 € sind schon mit Umsatzsteuer, also 119 %. Die 19 % gelten aber vom Nettobetrag (100 %).
> 6. Am 10. Dezember geht der Anteil von Saitgig auf dem Bankkonto ein, der Rest fällt aus. Bilde dafür einen einzigen Buchungssatz. Schreibe die Kreiszahlen ① bis ④ an die Beträge. **(Hilfe)**
>
>    ```buchung luecke
>    2800 BK | 4.760,00
>    6950 ABFO | 6.000,00
>    4800 UST | 1.140,00
>    an 2470 ZWFO | 11.900,00
>    ```

> [!MERKE|zusammen|klasse=rechne|braucht=5.3.10, 5.3.11, 5.3.12] Ein Schema für alle Ausfälle
> | | Beispiel: Forderung 2.380,00 € | Quote 20 % | alles fällt aus |
> |---|---|---|---|
> | | Forderung | 2.380,00 | 2.380,00 |
> | – | Zahlungseingang | 476,00 | 0,00 |
> | = | **Bruttoausfall** (119 %) | 1.904,00 | 2.380,00 |
> | – | **Nettoausfall** (Bruttoausfall : 1,19) | 1.600,00 | 2.000,00 |
> | = | **Umsatzsteuer im Ausfall** | 304,00 | 380,00 |

> [!AUFGABEN|nr=5.3|zusammen] 20. Dezember: Eine Überraschung
> Auf dem Bankkonto sind 3.570,00 € eingegangen. Herr Ottenhofer, der für das Bandwerk privat haftet, hat geerbt und zahlt einen Teil der alten Rechnung. **Abschreiben heißt nicht verzichten:** Er schuldet das Geld weiter. Auf `2470 ZWFO` steht von Ottenhofer aber seit Juli nichts mehr.
> 7. Entwickle den Buchungssatz. **(Hilfe)**
>    <div class="bz"><b>a)</b> Suche im Kontenplan bei den Erträgen das passende Konto: <span class="a" style="min-width:42mm">5495 EFO</span></div>
>    <div class="bz"><b>b)</b> Lies im Merkkasten „Wann ändert sich die Umsatzsteuer?“ nach. Es gilt Regel Nr. <span class="a" style="min-width:12mm">2</span>, die Umsatzsteuer steht also im <span class="a" style="min-width:24mm">Haben</span>.</div>
>    <div class="bz"><b>c)</b> Berechne den Nettobetrag der Zahlung und die Umsatzsteuer.</div>
>
>    [[3.570,00 : 1,19|60mm]] = [[3.000,00|30mm]] €
>
>    [[3.570,00 – 3.000,00|60mm]] = [[570,00|30mm]] €
>
>    <div class="bz"><b>d)</b> Bilde den Buchungssatz.</div>
>
>    ```buchung luecke
>    2800 BK | 3.570,00
>    an 5495 EFO | 3.000,00
>    4800 UST | 570,00
>    ```
> 8. Wie viel hat Jakob wirklich verloren? Rechne mit den Nettobeträgen. An Ottenhofer hat Saitgig am Ende <span class="a" style="min-width:52mm">8.000,00 – 3.000,00</span> = <span class="a" style="min-width:26mm">5.000,00</span> € verloren, an Wiesgruber <span class="a" style="min-width:26mm">6.000,00</span> €.

> [!MERKE|zusammen|braucht=5.3.9, 5.3.10, 5.3.11, 5.3.12, 5.3.13] Buchungskarten: Ausfall und spätere Zahlung
> | Anlass | Buchungssatz | Brutto oder netto? | Umsatzsteuer |
> |---|---|---|---|
> | **Ausfall ganz:** Es kommt nichts mehr. | `6950 ABFO`,&nbsp;`4800 UST`<br>an&nbsp;`2470 ZWFO` (oder&nbsp;`2400 FO`) | Aufwand netto, Forderung brutto | Soll |
> | **Ausfall teilweise:** Ein Teil kommt, der Rest ist verloren. | `2800 BK`, `6950 ABFO`,&nbsp;`4800 UST`<br>an&nbsp;`2470 ZWFO` (oder&nbsp;`2400 FO`) | Bank, was ankommt. Aufwand netto, Forderung brutto | Soll, nur vom verlorenen Teil |
> | **Spätere Zahlung:** Abgeschriebenes Geld kommt doch. | `2800 BK`<br>an&nbsp;`5495 EFO`,&nbsp;`4800 UST` | Bank brutto, Ertrag netto | Haben |

> [!VERKNÜPFUNG|klasse=vk]
> Zieht ein Kunde Skonto ab, bekommt Saitgig auch weniger Geld als vereinbart. Auch dann wird die Umsatzsteuer korrigiert.
