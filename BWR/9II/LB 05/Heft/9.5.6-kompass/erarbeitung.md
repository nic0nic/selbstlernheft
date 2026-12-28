## 5.6 Welcher Buchungssatz ist es?

> [!DAS IST DER FALL|zusammen]
> Zum Jahresende liegt ein Stapel Vorgänge auf dem Tisch von Ben, dem Auszubildenden. Alle haben mit Forderungen zu tun. Wie in der Prüfung steht nicht dabei, zu welchem Kapitel sie gehören. Du baust Ben einen Entscheidungsbaum, der immer zum richtigen Buchungssatz führt.

> [!MATERIAL|zusammen] Die acht Buchungskarten
> | | Anlass | Soll | Haben | Brutto oder netto? |
> |---|---|---|---|---|
> | **A** | **Zahlung:** Der Kunde zahlt alles, oder einen Teil und der Rest ist noch offen. | `2800 BK` | `2400 FO`<br>(oder&nbsp;`2470 ZWFO`) | gezahlter Betrag, brutto |
> | **B** | **Verzugszinsen und Mahngebühren** | `2400 FO` | `5710 ZE`<br>`5430 ASBE` | Zinsen und Gebühr, wie sie sind |
> | **C** | **Umbuchung:** Die Zahlung wird unsicher. | `2470 ZWFO` | `2400 FO` | ganze Forderung, brutto |
> | **D** | **Ausfall ganz:** Es kommt nichts mehr. | `6950 ABFO`<br>`4800 UST` | `2470 ZWFO`<br>(oder&nbsp;`2400 FO`) | Aufwand netto |
> | **E** | **Ausfall teilweise:** Ein Teil kommt, der Rest ist verloren. | `2800 BK`<br>`6950 ABFO`<br>`4800 UST` | `2470 ZWFO`<br>(oder&nbsp;`2400 FO`) | Aufwand netto, nur vom Rest |
> | **F** | **Spätere Zahlung:** Ein Kunde zahlt auf eine abgeschriebene Forderung. | `2800 BK` | `5495 EFO`<br>`4800 UST` | Ertrag netto |
> | **G** | **31.12., zweifelhafte Forderungen** | `6950 ABFO` | `3670 EWB` | netto |
> | **H** | **31.12., einwandfreie Forderungen** | `6950 ABFO` | `3680 PWB` | netto |

> [!ZUR ERINNERUNG|zusammen] Wann ändert sich die Umsatzsteuer? (aus 5.3)
> **Die Umsatzsteuer steht seit dem Verkauf im Konto.**
> 1. Steht fest, dass Geld verloren ist → Umsatzsteuer des verlorenen Teils ins **Soll**.
> 2. Kommt abgeschriebenes Geld doch noch → Umsatzsteuer darauf ins **Haben**.
> 3. In allen anderen Fällen → Umsatzsteuer **nicht anfassen**.

> [!AUFGABEN|nr=5.6|zusammen] Acht Karten sortieren
> 1. Ordne jede Buchungskarte danach ein, was mit dem Geld passiert ist. Trage ihren Buchstaben in die passende Zeile ein. Kontrolliere dich mit den drei Regeln zur Umsatzsteuer: Passt die Umsatzsteuer auf der Karte dazu? **(Hilfe)**
>
>    | Das ist passiert | Karten |
>    |---|---|
>    | Der Verlust steht fest. | [[D, E|70mm]] |
>    | Abgeschriebenes Geld kommt doch. | [[F|70mm]] |
>    | Keines von beiden. | [[A, B, C, G, H|70mm]] |

> [!AUFGABEN|nr=5.6|zusammen] Der Entscheidungsbaum
> Der Baum gilt für alles, was **nach dem Verkauf** passiert. Passieren zwei Dinge, gehst du zweimal durch.
> 2. Ergänze die vier gestrichelten Enden mit den passenden Buchungssätzen, ohne Beträge. Die Karten helfen dir. **(Hilfe)**
>
>    ![Entscheidungsbaum: Er beginnt mit der Frage Kommt Geld? und endet bei acht Buchungssätzen, vier davon sind leer|100%](../../Ressources/entscheidungsbaum.svg)
