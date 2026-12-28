# Hilfen

### Hilfe 2.12.1 Zwei Ziele

Sozial: Wem geht es danach besser? Ökonomisch: Wo spart Saitgig Geld?

### Hilfe 2.12.2 Anschaffungskosten

Frage dich bei jedem Betrag: Fällt er einmal an, bis die Anlage läuft, oder jedes Jahr wieder?

### Hilfe 2.12.3 Amortisationszeit

1. Rückfluss = Abschreibung + kalkulatorische Zinsen + zusätzlicher Gewinn.
2. Die kalkulatorischen Zinsen rechnest du nur von den halben Anschaffungskosten.
3. Die Formeln für die Zinsen und die Amortisationszeit stehen im Merkkasten von Abschnitt 2.4, die für die Abschreibung in 2.3.

### Hilfe 2.12.4 Kauf buchen

Im Soll stehen zwei Konten: die Anlage und die Vorsteuer. Bezahlt ist noch nichts.

### Hilfe 2.12.5 Anlagenkarte

Im ersten Jahr zählen nur die Monate Oktober bis Dezember. Im zweiten Jahr ist es ein volles Jahr.

### Hilfe 2.12.6 Jahresende

Aufwandskonto an Anlagekonto. Der Betrag ① steht in der Anlagenkarte aus Aufgabe 2.12.5.

# Lösungen

### Lösung 2.12.1 Zwei Ziele

Zum Beispiel:

- [[Saitgig verfolgt mit der Absauganlage ein soziales Ziel, da die Mitarbeiter keinen Holzstaub mehr einatmen.]]
- [[Saitgig verfolgt mit der Absauganlage ein ökonomisches Ziel, da weniger nachgearbeitet werden muss und das Kosten spart.]]

**Das muss drinstehen:** der Name des Ziels und ein Grund aus dem Fall, der dazu passt. Nachlesen: 2.1

### Lösung 2.12.2 Anschaffungskosten

> [!RECHNUNG|zusammen|klasse=geld]
> | | Absauganlage | € |
> |---|---|---|
> | | Listenpreis | 25.000,00 |
> | – | Rabatt (25.000,00 · 10 : 100) | [[2.500,00]] |
> | + | Montage | 1.500,00 |
> | **=** | **Anschaffungskosten** | [[24.000,00]] |

**Typische Fehler:** Hast du 24.300,00 €? Dann hast du den Wartungsvertrag mitgerechnet. Er kostet jedes Jahr Geld und gehört nicht dazu. Hast du 23.850,00 €? Dann hast du den Rabatt auch auf die Montage gegeben. Nachlesen: 2.2

### Lösung 2.12.3 Amortisationszeit

> [!RECHNUNG|zusammen|klasse=geld]
> | | im Jahr | € |
> |---|---|---|
> | | Abschreibung (24.000,00 : 6) | [[4.000,00]] |
> | + | kalkulatorische Zinsen (24.000,00 : 2 · 3 : 100) | [[360,00]] |
> | + | zusätzlicher Gewinn | 3.640,00 |
> | **=** | **Rückfluss** | [[8.000,00]] |

24.000,00 : 8.000,00 = [[3,00]] Jahre

Nach 3 Jahren ist das Geld wieder da. Genutzt wird die Anlage 6 Jahre. Der Kauf lohnt sich.

**Typische Fehler:** Hast du 6,59 Jahre? Dann hast du nur durch den Gewinn geteilt. Hast du 2,87 Jahre? Dann hast du die Zinsen von den vollen 24.000,00 € berechnet. Nachlesen: 2.3 und 2.4

### Lösung Z 2.12.3 Zwei Gründe

- [[Die Anlage ist leiser. Das schont das Gehör der Mitarbeiter.]]
- [[Sie saugt mehr Staub ab. Das ist gesünder und hält den Lack sauber.]]

**Typischer Fehler:** Lieferzeit oder Stromverbrauch. Dort ist die andere Anlage besser.

### Lösung 2.12.4 Kauf buchen

Anschaffungskosten aus Aufgabe 2.12.2: 24.000,00 €. Umsatzsteuer: \frac{24.000,00 · 19}{100} = [[4.560,00]] €

```buchung
0700 MA | 24.000,00
2600 VORST | 4.560,00
an 4400 VE | 28.560,00
```

Nachlesen: 2.5

### Lösung 2.12.5 Anlagenkarte

Volles Jahr: 24.000,00 : 6 = 4.000,00 €

Im Jahr {{GJ}}, 3 Monate: \frac{4.000,00 · 3}{12} = 1.000,00 € ①

| Datum | Abschreibung in € | Restbuchwert in € |
|---|---|---|
| 06.10.{{GJ}} (Kauf) | – | [[24.000,00]] |
| 31.12.{{GJ}} | ① [[1.000,00]] | [[23.000,00]] |
| 31.12.{{GJ+1}} | [[4.000,00]] | [[19.000,00]] |

**Typischer Fehler:** zwei Monate, also 666,67 €. Der Oktober zählt ganz mit. Nachlesen: 2.6

### Lösung 2.12.6 Jahresende

```buchung
6520 ABSA | 1.000,00
an 0700 MA | 1.000,00
```

**Typischer Fehler:** 4.000,00 €. Gebucht wird nur der Teil für die drei Monate von {{GJ}}.

Nachlesen: 2.7

### Lösung Z 2.12.6 Selbsttest

| Satz | Antwort | Grund | Nachlesen |
|---|---|---|---|
| A | [[richtig]] | „Ersatz“ heißt: neu für alt. | 2.1 |
| B | [[falsch]] | Saitgig bekommt sie als Vorsteuer zurück. | 2.2 |
| C | [[richtig]] | Sie gehört zu den Anschaffungskosten. | 2.5 |
| D | [[falsch]] | \frac{100 %}{8} = 12,5 % | 2.3 |
| E | [[falsch]] | Fixe Kosten bleiben gleich. Variable Kosten steigen. | 2.4 |
| F | [[richtig]] | Sie muss auch kürzer sein als die Nutzungsdauer. | 2.4 |
| G | [[falsch]] | Der Monat des Kaufs zählt ganz, egal an welchem Tag. | 2.6 |
| H | [[richtig]] | Sie ist Aufwand. | 2.7 |
| I | [[falsch]] | Bestandskonten schließt man über `8010 SBK` ab. | 2.7 |
| J | [[richtig]] | Das ist der Erinnerungswert. | 2.7 |

**9 oder 10 richtig:** Du bist fit für die Prüfungsaufgaben. **Weniger:** Lies die genannten Abschnitte noch einmal und löse dort eine Übung neu.
