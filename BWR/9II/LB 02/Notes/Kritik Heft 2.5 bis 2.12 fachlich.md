# Kritik Heft 2.5 bis 2.12, fachlich

Viktor, Fachprüfer, 24.12.2026. Geprüft: alle Quellen von 2.5 bis 2.12, beide Zusammenfassungen, das Heft-PDF (S. 16 bis 37, Stand 13:08 Uhr) am Bild, das Lösungs-PDF nur auf Seitenumbrüche, dazu die Änderungen in 2.1 bis 2.4.

**Urteil:** fachlich richtig und ohne Hilfe lösbar. **0 Muss, 3 Sollte, 5 Kann.** In den Quellen habe ich nichts geändert, weil kein eindeutiger Fehler dabei war.

## Sollte

**S1. 2.11.2 ist nicht eindeutig.** Gefragt ist nach „einer Zeile“, die auf einem Beleg fehlt. Auf Beleg C fehlen aber zwei: „netto“ und „19 % USt“. Ersatz:

> 2\. Vergleiche die Beträge auf den drei Belegen. Auf einem ist keine Umsatzsteuer ausgewiesen. Nenne den Beleg und das Konto, das du dort deshalb nicht brauchst.
>
> Beleg [[C]] Konto [[2600 VORST]]

In der Lösung entfällt dann „Zeile 19 % USt“.

**S2. „Refinanzierung“ fehlt in 2.10.** Der Lehrplan verlangt wörtlich die „Refinanzierung über den Abschreibungskreislauf“, AK9 überschreibt sein Blatt genauso. Ergänzung im Kasten „Abschreibungskreislauf“, erster Satz:

> Mit der neuen Maschine beginnt der Weg von vorn, daher der Name **Abschreibungskreislauf**. Dass die Anlage so ihren Ersatz bezahlt, heißt **Refinanzierung**. Der Kreislauf hat zwei Wirkungen:

S. 31 ist fast voll, nach dem Bauen den Umbruch ansehen.

**S3. `Abweichungen.md`, Zeile „Selbstfinanzierung“: Der Beleg ist jetzt da.** Es ist keine Abweichung, denn AK9 und Lehrplan verwenden das Wort ebenfalls doppelt. Vorschlag für die Spalten:

| Spalte | Text |
|---|---|
| AK9 / AP | **AK9 LB 3 quer, Blatt 3.4.1 (S. 2):** „Selbstfinanzierung der Anlagegüter“ über den Abschreibungskreislauf. **AK9 LB 2 hoch, Blatt 2.2 (S. 8):** Selbstfinanzierung = Einbehaltung (Thesaurierung) von Gewinnen. **AP 2023 NT 7.3:** Selbstfinanzierung durch Gewinnthesaurierung |
| Heft | LB 02 wie AK9 LB 3, LB 03 wie AK9 LB 2 und AP. Beide Stellen sagen, dass es zwei Bedeutungen gibt |
| Grund | Keine Abweichung, nur ein Wort mit zwei Bedeutungen. Der Lehrplan nennt bei den Abschreibungen „Selbstfinanzierung/Substanzerhaltung“ |

## Kann

**K1. 2.9.8 C steht fast wörtlich im Merkkasten derselben Seite** („Vorsteuer gibt es nur beim Notar“), A ebenso. A ist nah an der AP und kann bleiben. Bei B und D muss man selbst weiterdenken. Ersatz für C:

> **C** Die Umsatzsteuer auf der Rechnung des Notars erhöht die Anschaffungskosten.

Lösung: falsch. Saitgig bekommt sie als Vorsteuer zurück, sie steht auf `2600 VORST`.

**K2. 2.10.6 E steht ebenfalls im Merkkasten** („senkt den Gewinn und damit die Steuer“), C fast. A, B und D verlangen einen eigenen Schluss. Ersatz für E:

> **E** Ist eine Anlage ganz abgeschrieben, senkt sie den Gewinn trotzdem jedes Jahr weiter.

Lösung: falsch. Ohne Abschreibung entsteht kein Aufwand mehr. Wer die Merkkästen ans Ende stellt, braucht K1 und K2 nicht.

**K3. Rolle in 2.5 und 2.10:** „Jakob fragt dich: …“ Es sind Sachfragen, kein Bitten um Rat. Deutlicher als Auftrag:

- 2.5: „Jakob gibt dir einen Auftrag: ‚Klär bitte, ob das alles auf ein Konto kommt oder ob wir die Fracht extra buchen.‘“
- 2.10: „Jakob gibt dir einen Auftrag: ‚Finde heraus, ob ich dann wieder zur Bank muss oder ob das Geld bis dahin schon im Betrieb ist.‘“ In 2.10.4 b) dann „Antworte Jakob in einem Satz.“

**K4. `bereiche.json`, 2.7:** AP 2025 HT 4.5.2 braucht den zeitanteiligen Betrag (3 Monate). Wer 2.6 abwählt, kann sie nicht lösen. Besser unter `ap_mit` mit `"braucht": ["9.2.06-zeitanteilig"]`.

**K5. 2.9.4, Gebäudeabschreibung:** 3 % gelten nur, wenn der Bauantrag nach dem 31.03.1985 gestellt wurde (steht in `Recherche.md`). Länge fast gleich: „Das Steuerrecht gibt den Satz vor, **hier 3 % der AK im Jahr**.“

## Geprüft und in Ordnung

- **Zahlen:** 125 Werte per Skript, kein Fehler. Darunter Rechnungen, Monatsregel, Restbuchwerte bis zum letzten Jahr, Erinnerungswert (3.999,00 € und 1.499,00 €), GWG-Fälle, Nebenkosten (20/80 und 30/70), Geldvergleich (100.000,00 € und 190.000,00 €), Amortisation 2.12 (3,00 Jahre), typische Fehler und die neuen Zahlen in 2.4.
- **Buchungen:** alle Konten stimmen mit dem Kontenplan überein, der Abschluss läuft richtig über 8010 und 8020. Kauf, Abschreibung, GWG, Immobilie, Werbefolie und Reparatur wie in der AP.
- **Aktivierung:** Fracht, Montage und Überführung ja, Werbefolie und Wartungsvertrag nein.
- **GWG:** Grenzen 250,00 € und 800,00 € netto je Stück, voller Abzug im Kaufjahr, Monitor nicht allein nutzbar.
- **Immobilie:** keine Umsatzsteuer beim Kauf „in der Regel“, Vorsteuer nur beim Notar, Grundbuch ohne Umsatzsteuer, Grunderwerbsteuer 3,5 % vom Kaufpreis auf 4830. Abschreibung von den AK mit Nebenkosten.
- **Versicherung:** ohne Umsatzsteuer, die Versicherungsteuer ist richtig erklärt.
- **Steuerersparnis:** als Annahme gekennzeichnet.
- **2.9.1** wiederholt nur, die Antwort steht mit Grund schon im Merkkasten 2.3. Als Einstieg in Ordnung.
- **Ohne Hilfe lösbar:** Alles Nötige steht vor der Aufgabe oder ist Stoff der 7. und 8. Klasse. Bei 2.10.1 führt der Satz „keine neue Anlage“ zu 0,00 €.
- **AP-Verweise im Original gelesen und lösbar:** 2023 HT 4.4.3, 4.5, 5.1.2, 6.4; 2024 HT 4.5, 8.2; 2024 NT 5.3.1, 5.3.3, 7.1.4; 2025 HT 4.4, 4.5; 2025 NT 2.2.2, 2.3. Zu 2024 HT 8.2.1 und 2023 HT 6.4 fehlt der Beleg im Skill, geprüft ist dort nur der Lösungsvorschlag.
- **T-Konten** symmetrisch, im Lösungs-PDF ist keine Tabelle von ihrer Überschrift getrennt.

## Geänderte Stellen in 2.1 bis 2.4

- **Merkkasten 2.1:** richtig. Er nennt wieder die Begriffe zu 2.1.2 und 2.1.5, die auf der Seite gegenüber stehen. Wen das stört, der kann Merkkästen in der HTML-Auswahl ans Ende stellen.
- **Satz vor 2.4.12**: richtig und nötig, weil der Merkkasten die drei Teile nicht mehr nennt. Er hilft auch bei 2.4.14, die Rechnung bleibt dort zu tun.
- **Emmas Punkte:** Die neue Rechnung zum zusätzlichen Gewinn (63.200,00 – 48.800,00 = 14.400,00 €; Angebot 2: 9.200,00 €), 2.3.4 b), die degressive Beschreibung und die Übersicht in 2.4.11 b) stimmen.

## Nicht geprüft

- Gesetze und AfA-Tabellen habe ich nicht selbst geöffnet, nur mit `Recherche.md` abgeglichen.
- Online-Lösungen und QR-Ziele habe ich nicht aufgerufen.
