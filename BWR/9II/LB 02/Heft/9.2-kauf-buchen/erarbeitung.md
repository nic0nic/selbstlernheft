## 2.5 Die Rechnung kommt

> [!DAS IST DER FALL|zusammen]
> Die computergesteuerte Oberfräse (CNC-Fräse) steht in der Werkstatt. Du sollst die Rechnung buchen:
>
> ```beleg rechnung
> von: kolbinger
> an: saitgig
> nr: {{GJ}}-118
> datum: 10.04.{{GJ}}
> pos: 1 | computergesteuerte Oberfräse (CNC-Fräse) | 80.000,00
> rabatt: 5
> zusatz: Fracht | 1.500,00
> zusatz: Montage | 2.500,00
> ziel: 30
> ohne: netto
> ```
>
> Jakob fragt dich: „Kommt das alles auf ein Konto? Oder buchen wir die Fracht extra?“

> [!AUFGABEN|nr=2.5|zusammen] Was hat die Fräse gekostet?
> 1. Berechne die AK der CNC-Fräse mit den Beträgen aus der Rechnung.
>
>    Listenpreis – Rabatt + Fracht + Montage = [[80.000,00|36mm]] € ①

> [!AUFGABEN|nr=2.5|zusammen] Ein Konto oder zwei?
> Maschinen haben das Konto `0700 MA`. Aylin aus der Buchhaltung gibt dir eine Regel mit: „Auf dem Konto einer Anlage müssen die **vollen AK** stehen.“
> 2. Prüfe beide Möglichkeiten. **(Hilfe)**
>    <div class="bz"><b>a)</b> Berechne, wie viel jeweils auf <code>0700 MA</code> steht.</div>
>
>    | | auf `0700 MA` | auf einem Aufwandskonto |
>    |---|---|---|
>    | **Weg 1:** Fracht extra als Aufwand | [[78.500,00|32mm]] € | 1.500,00 € |
>    | **Weg 2:** alles auf ein Konto | [[80.000,00|32mm]] € | 0,00 € |
>
>    <div class="bz"><b>b)</b> Entscheide mit Aylins Regel, welcher Weg richtig ist: Weg <span class="a" style="min-width:14mm">2</span></div>

> [!NEUES WORT|zusammen] Aktivierung
> Erfasst man Kosten auf dem Konto einer Anlage, heißt das **Aktivierung**. Die AK stehen dann bei den Aktiva der Bilanz. Welches Konto passt, hängt von der Anlage ab:
>
> | Maschinen | Fahrzeuge | Computer, Drucker | Möbel, Regale |
> |---|---|---|---|
> | `0700 MA` | `0840 FP` | `0860 BM` | `0870 BGA` |

> [!AUFGABEN|nr=2.5|zusammen] Buchen wie beim Einkauf
> Beim Einkauf von Werkstoffen auf Ziel buchst du den Aufwand und die Vorsteuer an die Verbindlichkeiten. Hier ist es genauso. Nur steht statt des Aufwandskontos das Konto der Anlage.
> 3. Schreibe auf der Rechnung ② neben die Umsatzsteuer und ③ neben den Rechnungsbetrag.
> 4. Bilde den Buchungssatz für die Rechnung. Du brauchst ①, ② und ③. **(Hilfe)**
>
>    ```buchung luecke
>    0700 MA | 80.000,00
>    2600 VORST | 15.200,00
>    an 4400 VE | 95.200,00
>    ```

> [!AUFGABEN|nr=2.5|zusammen] Eine Karte für jede Anlage
> Zu jeder Anlage gehört eine **Anlagenkarte**, oft im Computer. Sie ist der Lebenslauf der Anlage: Was ist es, was hat es gekostet, was ist es noch wert?
> 5. Lege die Karte für die CNC-Fräse an. Du findest alles auf der Rechnung und in Aufgabe 2.5.4.
>
>    | Anlagenkarte | Inventar-Nr. 57 | | |
>    |---|---|---|---|
>    | Bezeichnung | [[CNC-Fräse|42mm]] | Nutzungsdauer | 5 Jahre |
>    | Konto | [[0700 MA|42mm]] | Abschreibungssatz | 20 % |
>    | Lieferer | [[Maschinenbau Kolbinger|42mm]] | Verfahren | linear |
>    | Anschaffungsdatum | [[10.04.{{GJ}}|42mm]] | AK ① | [[80.000,00|32mm]] € |

> [!MERKE|zusammen] Eine Anlage kaufen und buchen
> Fracht und Montage sind Teil der AK. Sie kommen auf **dasselbe Konto wie die Anlage**.
>
> Beispiel: Ein Drucker kostet netto 1.200,00 €, das Aufstellen 100,00 €. Saitgig kauft auf Ziel.
>
> ```buchung
> 0860 BM | 1.300,00
> 2600 VORST | 247,00
> an 4400 VE | 1.547,00
> ```
>
> Zahlt Saitgig sofort, steht im Haben `2800 BK` oder `2880 KA`.

> [!VERKNÜPFUNG|klasse=vk]
> Den Einkauf von Werkstoffen auf Ziel kennst du aus der 8. Klasse.
