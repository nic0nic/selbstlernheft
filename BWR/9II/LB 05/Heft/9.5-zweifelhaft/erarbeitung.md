## 5.2 Auf welches Geld kann Jakob noch zählen?

> [!DAS IST DER FALL]
> Es ist der 15. Juni {{GJ}}. Vier Kunden haben ihre Rechnungen noch nicht bezahlt. Zusammen schulden sie Saitgig 53.786,35 €. Jakob will mit dem Geld Holz kaufen. Aylin aus der Buchhaltung bremst ihn: „So viel ist es nur auf dem Papier.“ Du gehst die Akten der Kunden durch und klärst, womit Jakob rechnen kann.

> [!MATERIAL|zusammen] Fünf Kundenakten
> <div class="karten k2"><div><b>A: Musikhaus Notenschlüssel OHG</b><p><b>17.850,00 €</b>, fällig am 30. Juni</p><p>Stammkunde. Hat bisher jede Rechnung pünktlich bezahlt.</p></div><div><b>B: Musikhaus Dreiklinger GmbH</b><p><b>14.516,35 €</b> (mit Verzugszinsen und Mahngebühr), fällig seit 25. April</p><p>Am 10. Juni zum ersten Mal gemahnt. Antwort: „Das Geld kommt noch in diesem Monat.“ Hat bisher jede Rechnung bezahlt, manchmal erst nach der ersten Mahnung.</p></div><div><b>C: Gitarrenstube Wiesgruber e. K.</b><p><b>11.900,00 €</b>, fällig seit 10. März</p><p>Im April und im Mai gemahnt, keine Antwort. Verzugszinsen und Mahngebühren hat Jakob nicht berechnet. Am 12. Juni schreibt Herr Wiesgruber: „Ich kann zurzeit nicht zahlen. Bitte warten Sie bis zum Herbst.“</p></div><div><b>D: Bandwerk Ottenhofer KG</b><p><b>9.520,00 €</b>, fällig seit 20. März</p><p>Zeitung vom 13. Juni: „Das Bandwerk Ottenhofer kann seine Rechnungen nicht mehr bezahlen. Gestern hat es beim Amtsgericht einen <b>Insolvenzantrag</b> gestellt.“</p></div></div>
>
> <div class="karten k1"><div><b>E: ein Musikladen, alter Fall.</b> Der Laden ist aufgelöst, alles ist verkauft. Das Gericht schreibt: „Das Verfahren ist beendet. Für Saitgig ist kein Geld übrig.“ Diese Forderung ist in den 53.786,35 € nicht enthalten.</div></div>

> [!AUFGABEN|nr=5.2|zusammen] Teil A: Kommt das Geld noch?
> 1. Schätze jede Forderung ein: **kommt wohl**, **fraglich** oder **kommt sicher nicht mehr**. Unterstreiche in der Akte die Stelle, an der du es erkennst, und schreibe sie in Stichworten auf. **(Hilfe)**
>
>    | Akte | Einschätzung | Daran erkenne ich es |
>    |---|---|---|
>    | A | [[kommt wohl|46mm]] | [[noch nicht fällig, zahlt immer pünktlich|84mm]] |
>    | B | [[kommt wohl|46mm]] | [[erst einmal gemahnt, hat immer bezahlt|84mm]] |
>    | C | [[fraglich|46mm]] | [[zweimal gemahnt, bittet um Aufschub|84mm]] |
>    | D | [[fraglich|46mm]] | [[hat einen Insolvenzantrag gestellt|84mm]] |
>    | E | [[kommt sicher nicht mehr|46mm]] | [[Verfahren beendet, kein Geld übrig|84mm]] |

> [!MERKE|zusammen|braucht=5.2.2, 5.2.8, 5.2.9] Drei Arten von Forderungen
> | Forderung | Das Geld … | Daran erkennt man es |
> |---|---|---|
> | **einwandfrei** | kommt wohl | noch nicht fällig oder erst **einmal** gemahnt, Kunde hat bisher immer bezahlt |
> | **zweifelhaft** | ist fraglich | **mehrmals** gemahnt, Bitte um Aufschub (**Stundung**) oder Insolvenzantrag |
> | **uneinbringlich** | kommt sicher nicht mehr | Verfahren beendet oder Antrag abgewiesen, kein Vermögen mehr da |
>
> Wie sicher ein Kunde zahlen kann und zahlen wird, nennt man seine **Bonität** oder Kreditwürdigkeit.

> [!AUFGABEN|nr=5.2|zusammen] Zweifelhafte Forderungen ziehen um
> Zweifelhafte Forderungen stehen auf einem eigenen Konto: `2470 ZWFO`. Dann sieht Jakob auf einen Blick, bei welchem Geld er vorsichtig sein muss. Auf beiden Forderungskonten steht ein Zugang im Soll und ein Abgang im Haben.
> 2. Am 15. Juni stehen die vier Rechnungen A bis D noch alle auf `2400 FO`. **(Hilfe)**
>    <div class="bz"><b>a)</b> Trage in die T-Konten ein, welche Forderungen umziehen.</div>
>
>    ```tkonto
>    titel: 2400 FO
>    soll: A bis D | 53.786,35
>    haben: ?2470 ZWFO | ?11.900,00
>    haben: ?2470 ZWFO | ?9.520,00
>    ---
>    titel: 2470 ZWFO
>    soll: ?2400 FO | ?11.900,00
>    soll: ?2400 FO | ?9.520,00
>    ```
>
>    <div class="bz"><b>b)</b> Bilde für jeden der beiden Kunden den Buchungssatz.</div>
>
>    ```buchung luecke
>    2470 ZWFO | 11.900,00
>    an 2400 FO | 11.900,00
>    ---
>    2470 ZWFO | 9.520,00
>    an 2400 FO | 9.520,00
>    ```
>
>    <div class="bz"><b>c)</b> Berechne, wie viel jetzt noch auf <code>2400 FO</code> steht. Mit diesem Geld kann Jakob am ehesten rechnen.</div>
>
>    [[53.786,35 – 11.900,00 – 9.520,00|82mm]] = [[32.366,35|30mm]] €
> 3. In den Rechnungen steckt Umsatzsteuer. Schuldet Wiesgruber nach dem Umzug weniger als vorher? Begründe damit, warum du den ganzen Betrag umbuchst und die Umsatzsteuer nicht anfasst.
>
>    [[linien 2]]
>    Lösung: Nein, er schuldet weiter alles. Verloren ist noch nichts. Die ganze Forderung wechselt nur das Konto.

<div class="pause"><b>Pause.</b> Teil A ist geschafft, für heute reicht das. Teil B dauert ungefähr 50 Minuten.</div>

> [!AUFGABEN|nr=5.2|zusammen] Teil B: 1. August: Wiesgruber ist zahlungsunfähig
> <div class="textbild halb"><div><p>Auch Herr Wiesgruber hat Insolvenz beantragt. Er ist der <b>Schuldner</b>, er muss zahlen. Alle, denen er noch Geld schuldet, sind seine <b>Gläubiger</b>.</p><p>Was er noch besitzt, ist zusammen <b>110.000,00 €</b> wert.</p></div><table class="t"><tr><th>Gläubiger</th><th style="text-align:right">Forderung in €</th></tr><tr><td>Großhandel für Instrumente</td><td style="text-align:right">110.000,00</td></tr><tr><td>Vermieterin des Ladens</td><td style="text-align:right">55.000,00</td></tr><tr><td>Finanzamt</td><td style="text-align:right">45.100,00</td></tr><tr><td>Stadtwerke</td><td style="text-align:right">18.000,00</td></tr><tr><td>Saitgig</td><td style="text-align:right">11.900,00</td></tr><tr><td><b>alle Schulden zusammen</b></td><td style="text-align:right"><b>240.000,00</b></td></tr></table></div>
> 4. Angenommen, es gibt keine Regeln. Der Großhandel ist am schnellsten und holt sich alles, was Wiesgruber ihm schuldet. **(Hilfe)**
>    <div class="bz"><b>a)</b> Für die anderen vier Gläubiger bleiben zusammen <span class="a" style="min-width:32mm">0,00</span> €.</div>
>    <div class="bz"><b>b)</b> Kreuze an, wie man die 110.000,00 € gerecht verteilt. Prüfe jeden Vorschlag an Saitgig und am Großhandel.</div>
>
>    ```ankreuzen
>    [ ] Alle fünf bekommen gleich viel, also 22.000,00 €.
>    [x] Alle bekommen den gleichen Anteil von dem, was Wiesgruber ihnen schuldet.
>    [ ] Die kleinsten Forderungen werden zuerst ganz bezahlt.
>    ```

> [!AUFGABEN|nr=5.2|zusammen] Was bekommt Saitgig?
> Damit es gerecht zugeht, gibt es das **Insolvenzverfahren** beim Amtsgericht. Zuerst werden die Kosten des Verfahrens bezahlt, hier 14.000,00 €. Vom Rest bekommen alle Gläubiger den gleichen Prozentsatz ihrer Forderung. Er heißt **Insolvenzquote**.
> 5. Berechne, wie viel Saitgig bekommt. **(Hilfe)**
>    <div class="bz"><b>a)</b> So viel wird verteilt: <span class="a" style="min-width:62mm">110.000,00 – 14.000,00</span> = <span class="a" style="min-width:30mm">96.000,00</span> €</div>
>    <div class="bz"><b>b)</b> Insolvenzquote: <span class="a" style="min-width:72mm">96.000,00 · 100 : 240.000,00</span> = <span class="a" style="min-width:20mm">40</span> %</div>
>    <div class="bz"><b>c)</b> Anteil für Saitgig: <span class="a" style="min-width:67mm">11.900,00 · 40 : 100</span> = <span class="a" style="min-width:30mm">4.760,00</span> €</div>
>
>    <p class="klein">Vereinfacht: In Wirklichkeit werden manche Gläubiger vor den anderen bezahlt. Ein Verfahren dauert außerdem oft mehrere Jahre. In diesem Heft endet es noch im selben Jahr.</p>

> [!AUFGABEN|nr=5.2|zusammen] Nicht jeder Antrag endet gleich
> Das Vermögen, das für die Gläubiger da ist, heißt **Masse**. „Mangels Masse“ bedeutet: Es ist zu wenig davon da.
>
> ![Ablauf: Antrag, Prüfung durch das Amtsgericht, dann Abweisung mangels Masse oder Eröffnung mit Sanierung oder Liquidation|100%](../../Ressources/insolvenz-ablauf.svg)
>
> <p class="klein">Auch ein eröffnetes Verfahren kann noch <b>mangels Masse eingestellt</b> werden, wenn das Geld doch nicht für die Kosten reicht. Dann gibt es ebenfalls keine Quote.</p>
>
> Drei Betriebe haben einen Antrag gestellt:
>
> - **Betrieb A** besitzt 3.000,00 €. Das Verfahren würde 8.000,00 € kosten.
> - **Betrieb B** kann die Kosten bezahlen. Er schließt zwei Filialen und macht mit den übrigen weiter.
> - **Betrieb C** kann die Kosten bezahlen, hat aber keine Zukunft. Lager und Maschinen werden versteigert.
>
> 6. Verfolge den Weg jedes Betriebs. **(Hilfe)**
>    <div class="bz"><b>a)</b> Schreibe A, B oder C in die Kästchen an den Pfeilen, die der Betrieb nimmt. An einem Pfeil können zwei Buchstaben stehen.</div>
>    <div class="bz"><b>b)</b> Bekommen die Gläubiger eine Quote? Schreibe ja oder nein. &nbsp;A: <span class="a" style="min-width:18mm">nein</span> &nbsp;B: <span class="a" style="min-width:18mm">ja</span> &nbsp;C: <span class="a" style="min-width:18mm">ja</span></div>

> [!AUFGABEN|nr=5.2|zusammen] Wen trifft die Insolvenz?
> 7. Ordne jede Folge einer Gruppe zu: **U** Unternehmer, der insolvent ist, **G** Lieferer als Gläubiger, **M** Mitarbeiter. Jeder Buchstabe kommt zweimal vor. **(Hilfe)**
>
>    | | Folge der Insolvenz |
>    |---|---|
>    | [[M|14mm]] | Arbeitsplatz in Gefahr |
>    | [[G|14mm]] | für gelieferte Ware nur die Quote |
>    | [[U|14mm]] | keine Entscheidung mehr über das eigene Vermögen, dafür ist jetzt der Insolvenzverwalter da |
>    | [[U|14mm]] | bei Einzelunternehmen: Haftung auch mit Haus und Erspartem |
>    | [[M|14mm]] | Insolvenzgeld von der Agentur für Arbeit für offenen Lohn der letzten drei Monate |
>    | [[G|14mm]] | kein Eintreiben des Geldes auf eigene Faust mehr |

> [!MERKE|zusammen|braucht=5.2.10, 5.2.11] Insolvenz
> - **Insolvenzquote** in % = \frac{(Vermögen – Kosten des Verfahrens) · 100}{alle Schulden}
> - **Mangels Masse** abgewiesen oder eingestellt: Das Vermögen reicht nicht einmal für die Kosten. Es gibt keine Quote.
> - **Sanierung:** Der Betrieb geht weiter. **Liquidation:** Der Betrieb wird aufgelöst, sein Vermögen verkauft.

> [!MERKE|zusammen|braucht=5.2.9] Buchungskarte: Umbuchung
> | Anlass | Buchungssatz | Brutto oder netto? | Umsatzsteuer |
> |---|---|---|---|
> | **Umbuchung:** Die Zahlung wird unsicher. | `2470 ZWFO`<br>an `2400 FO` | ganze Forderung, brutto | nicht anfassen |

> [!VERKNÜPFUNG|klasse=vk]
> Warum haftet Herr Wiesgruber auch mit Haus und Erspartem? Er ist Einzelunternehmer, genau wie Jakob. Das kennst du vom Unternehmerlohn (Lernbereich 1).
