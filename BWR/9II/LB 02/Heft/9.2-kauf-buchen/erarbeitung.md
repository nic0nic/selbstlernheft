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
> Jakob gibt dir einen Auftrag: „Klär bitte, ob das alles auf ein Konto kommt oder ob wir die Fracht extra buchen.“

> [!AUFGABEN|nr=2.5|zusammen] Was hat die Fräse gekostet?
> 1. Berechne die AK der CNC-Fräse mit den Beträgen aus der Rechnung.
>    <div class="bz"><b>a)</b> Listenpreis – Rabatt + Fracht + Montage = <span class="a" style="min-width:36mm">80.000,00</span> € ①</div>
>    <div class="bz"><b>b)</b> Vergleiche ① mit dem Listenpreis. Erkläre mit Beträgen aus der Rechnung, was dir auffällt.</div>
>
>    [[linien 1]]
>    Lösung: Beide sind gleich, denn der Rabatt ist so hoch wie Fracht und Montage zusammen (4.000,00 €).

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
> 3. Im Buchungsprogramm steht schon ein Entwurf: `0700 MA` an `4400 VE` 95.200,00 €. Erkläre den Fehler in einem Satz.
>
>    [[linien 1]]
>    Lösung: Die Umsatzsteuer gehört nicht zu den AK, denn Saitgig bekommt sie als Vorsteuer zurück.
> 4. Bilde den richtigen Buchungssatz. Du brauchst die AK ①, die Umsatzsteuer und den Rechnungsbetrag. **(Hilfe)**
>
>    ```buchung luecke
>    0700 MA | 80.000,00
>    2600 VORST | 15.200,00
>    an 4400 VE | 95.200,00
>    ```

> [!AUFGABEN|nr=2.5|zusammen] Eine Karte für jede Anlage
> Zu jeder Anlage gehört eine **Anlagenkarte**, oft im Computer. Sie ist der Lebenslauf der Anlage: Was ist es, was hat es gekostet, was ist es noch wert?
> 5. Die Karte für die CNC-Fräse ist schon angelegt, aber **zwei** Einträge sind falsch. Vergleiche mit der Rechnung und mit Aufgabe 2.5.4. Streiche die Fehler durch und schreibe daneben, was dort stehen muss.
>
>    | Anlagenkarte | Inventar-Nr. 57 | Berichtigung |
>    |---|---|---|
>    | Bezeichnung | CNC-Fräse | |
>    | Konto | `0870 BGA` | [[0700 MA|42mm]] |
>    | Lieferer | Maschinenbau Kolbinger | |
>    | Anschaffungsdatum | 10.04.{{GJ}} | |
>    | Nutzungsdauer | 5 Jahre, linear, 20 % im Jahr | |
>    | Anschaffungskosten | 95.200,00 € | [[80.000,00|32mm]] € |

> [!MERKE|zusammen|braucht=2.5.7] Eine Anlage kaufen und buchen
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

<div class="pause"><b>Pause.</b> Die Erarbeitung zu 2.5 ist geschafft. Die Übungen kannst du auch später machen.</div>
