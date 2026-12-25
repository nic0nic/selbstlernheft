# Hilfen

### Hilfe 1.6.2 Vier Schubladen

Stelle zu jedem Vorgang zwei Fragen:

1. **Passiert das für den Betrieb oder für Jakob und seine Familie?** Damit hast du die Zeile.
2. **Hat Saitgig danach weniger oder mehr?** Damit hast du die Spalte. Auch Sachen zählen, nicht nur Geld.

Die vier Namen stehen im Merkkasten „Betrieblich oder privat?“ vor der Aufgabe.

### Hilfe 1.6.3 Die Seiten

1. Frage dich: Macht eine Entnahme das Eigenkapital größer oder kleiner?
2. Schau beim Konto `3000 EK` nach, auf welcher Seite das steht.
3. Schreibe das Wort bei `3001 P` auf dieselbe Seite.
4. Probe mit dem Hinweis: Aus der Kasse geht Geld hinaus, `2880 KA` steht also im Haben. Dann bleibt für `3001 P` die andere Seite.

### Hilfe 1.6.5 Jetzt du

Frage zuerst: **Kommt etwas in den Betrieb, oder geht etwas hinaus?**

- Geht Geld hinaus, steht `2800 BK` im Haben. Kommt Geld herein, steht `2800 BK` im Soll.
- Das zweite Konto ist immer `3001 P`. Es steht auf der anderen Seite.
- Bei c) kommt kein Geld, sondern ein Auto. Statt `2800 BK` nimmst du das Konto für den Fuhrpark.

# Lösungen

### Lösung 1.6.1 Ist der Urlaub ein Aufwand?

Richtig ist die **zweite** Antwort: [[Nein. Der Urlaub hat mit dem Gitarrenbau nichts zu tun.]]

**Warum die anderen falsch sind:** Weniger Geld auf der Bank heißt nicht automatisch weniger Gewinn. Ein Aufwand entsteht nur, wenn etwas **für den Betrieb** verbraucht wird, zum Beispiel Holz oder Strom.

### Lösung 1.6.2 Vier Schubladen

> [!LÖSUNG|zusammen]
> | | Eigenkapital sinkt | Eigenkapital steigt |
> |---|---|---|
> | **betrieblich** | [[E: Aufwand]] | [[B: Ertrag]] |
> | **privat** | [[A, D: Privatentnahme]] | [[C, F: Privateinlage]] |

- **A** Die Krankenversicherung schützt Jakob, nicht den Betrieb.
- **B** Der Verkauf von Gitarren ist die Aufgabe des Betriebs.
- **C** Die Erbschaft hat Saitgig nicht verdient. Sie ist deshalb kein Ertrag, obwohl das Eigenkapital steigt.
- **D** Die Spende hilft der Musikschule. Saitgig bekommt nichts dafür. Bei einem Einzelunternehmen gilt sie als private Ausgabe des Inhabers.
- **E** Der Betrieb braucht den Lack für die Herstellung. Werkstoffe buchst du schon beim Kauf als Aufwand.
- **F** Auch eine Sache kann eine Einlage sein. Der Betrieb besitzt jetzt mehr.

**Typischer Fehler:** D bei „Aufwand“ eingeordnet, weil Saitgig überweist. Es zählt nicht, von welchem Konto das Geld kommt, sondern **wofür** es ist.

### Lösung 1.6.3 Die Seiten

> [!LÖSUNG|zusammen]
> | Konto | Soll | Haben |
> |---|---|---|
> | `3000 EK` | – (Minderung) | + (Mehrung) |
> | `3001 P` | [[Entnahmen]] | [[Einlagen]] |

Eine Entnahme macht das Eigenkapital kleiner. Minderungen stehen beim Eigenkapital im Soll, also auch die Entnahmen. Bei den Einlagen ist es umgekehrt.

**Zum Hinweis:** Nimmt Jakob 100,00 € aus der Kasse, wird `2880 KA` weniger und steht im Haben. `3001 P` steht dann im Soll.

**Typischer Fehler:** Seiten vertauscht, weil bei `2800 BK` die Mehrung im Soll steht. Die Bank ist ein **aktives** Konto, das Eigenkapital ein **passives**. Dort ist alles spiegelverkehrt.

### Lösung 1.6.4 Die erste Entnahme

**a)** `2800 BK` steht im [[Haben]], `3001 P` im [[Soll]].

**b)** Buchungssatz:

```buchung luecke
3001 P | 2.250,00
an 2800 BK | 2.250,00
```

**Typischer Fehler:** `6200 LG` (Löhne und Gehälter) statt `3001 P`. Jakob ist nicht angestellt, er bekommt kein Gehalt.

### Lösung 1.6.5 Drei Buchungen

**a)** Urlaub. Damit weiß Aylin, wie sie die Zeile im Kontoauszug bucht.

```buchung luecke
3001 P | 1.800,00
an 2800 BK | 1.800,00
```

**b)** Erbschaft. Geld kommt herein, `2800 BK` steht im Soll.

```buchung luecke
2800 BK | 20.000,00
an 3001 P | 20.000,00
```

**c)** Kastenwagen. Der Fuhrpark ist ein aktives Bestandskonto und nimmt zu, also Soll.

```buchung luecke
0840 FP | 4.500,00
an 3001 P | 4.500,00
```

**Typische Fehler:** Bei b) und c) die Seiten vertauscht. Mach die Probe: Eine Einlage lässt das Eigenkapital steigen, also gehört `3001 P` ins Haben. Oder bei a) Vorsteuer gebucht: Die gibt es nur bei Käufen für den Betrieb.
