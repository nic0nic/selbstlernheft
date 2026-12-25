# Zusammenfassung: Kauf und Jahresende {neue-seite}

> [!MERKE|zusammen|klasse=zf] 2.5 Kauf buchen
> **Aktivierung:** Alle AK kommen auf das Konto der Anlage, auch Fracht und Montage. Werbung nicht (`6870 WER`).
>
> | Maschinen | Fahrzeuge | Computer, Drucker | Möbel, Regale |
> |---|---|---|---|
> | `0700 MA` | `0840 FP` | `0860 BM` | `0870 BGA` |
>
> ```buchung
> 0700 MA | 80.000,00
> 2600 VORST | 15.200,00
> an 4400 VE | 95.200,00
> ```
>
> Wird sofort bezahlt, steht im Haben `2800 BK` oder `2880 KA`.

> [!MERKE|zusammen|klasse=zf] 2.6 Zeitanteilige Abschreibung
> **Monatsregel:** Der Monat des Kaufs zählt ganz, egal an welchem Tag. Was im ersten Jahr fehlt, folgt im letzten.
>
> Abschreibung im ersten Jahr = \frac{Abschreibung im vollen Jahr · Monate}{12}
>
> Restbuchwert = AK – alle bisherigen Abschreibungen
>
> CNC-Fräse, Kauf im April: 16.000,00 · 9 : 12 = 12.000,00 €. Restbuchwert: 80.000,00 – 12.000,00 = 68.000,00 €.

> [!MERKE|zusammen|klasse=zf] 2.7 Abschreibung buchen (31.12.)
> | Schritt | Buchungssatz |
> |---|---|
> | Abschreibung | `6520 ABSA` an `0700 MA` 12.000,00 € |
> | Abschluss Aufwand | `8020 GUV` an `6520 ABSA` 12.000,00 € |
> | Abschluss Anlagekonto | `8010 SBK` an `0700 MA` 68.000,00 € |
>
> **Erinnerungswert:** Wird eine Anlage nach der Nutzungsdauer weiter genutzt, bleibt 1,00 € stehen. Im Beispiel steht nur die CNC-Fräse auf `0700 MA`. Abgeschlossen wird immer mit dem Saldo des ganzen Kontos.

> [!MERKE|zusammen|klasse=zf] 2.8 Kleingüter und GWG
> | AK je Stück | Beim Kauf | Am 31.12. |
> |---|---|---|
> | bis 250,00 € | `6800 BMK` | nichts, ist schon Aufwand |
> | über 250,00 € bis 800,00 € | `0890 GWG` | `6540 ABGWG` an `0890 GWG`, voller Betrag |
> | über 800,00 € | Konto der Anlage | `6520 ABSA`, nach Monaten |
>
> **Vier Fallen:** ohne Umsatzsteuer, minus Rabatt, plus Nebenkosten (Fracht), für **ein** Stück. Kleingüter und GWG müssen beweglich, abnutzbar und allein nutzbar sein (ein Monitor ist `0860 BM`).
