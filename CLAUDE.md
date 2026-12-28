# Selbstlernheft: Projektregeln

Arbeitshefte, mit denen Schüler der bayerischen Realschule den Stoff **ganz ohne Lehrkraft** lernen. Erstes Ziel: BwR, Jahrgangsstufe 9 komplett (LB 1–5).

**Für wen:** Schüler, die nicht in die Schule kommen können und allein arbeiten. Niemand erklärt nach, niemand korrigiert. Jeder Abschnitt muss deshalb aus sich heraus verständlich und selbst kontrollierbar sein.

Rolle und Ablauf einer Sitzung stehen in `PROMPT.md`, der aktuelle Stand in `STAND.md`.

## Ordner

```
Fach/Jgst+Zweig/Lernbereich      z. B. BWR/9II/LB 03/
WR/                              Sammelstelle für Inhalte aus Wirtschaft und Recht, die in BwR auffallen
BWR/10II/                        Klasse 10 II: Überblick.md, Abgleich.md, je Lernbereich Sammlung.md und Konzept.md (Freigabe offen)
BWR/Saitgig.md                   Stammdaten des Unternehmens für alle Jahrgangsstufen
BWR/Abweichungen.md              bewusste Abweichungen von AK9 und AP-Lösungen
BWR/Notes/                       Notizen für mehrere Jahrgangsstufen (z. B. Konzept Prüfungen.md)
BWR/Lehrplan/                    Lehrpläne als Markdown (7–10 II, 7–8 IIIa), README.md mitlesen
BWR/9II/LB 0N/Konzept.md         Analyse und Bauplan des Lernbereichs
BWR/9II/LB 0N/Notes/             Notizen für spätere Sitzungen (Recherche, Kritik, Entscheidungen)
BWR/9II/LB 0N/Ressources/        Bilder, Belege, SVG
```

- **Ablage (Lehrkraft, 28.12.2026):** Notizen und Ressourcen liegen so hoch wie nötig. Was zu mehreren Jahrgangsstufen eines Faches passt, kommt in den Ordner des Faches (`BWR/`, `BWR/Notes/`, bei Bedarf `BWR/Ressources/`), was nur eine Klasse betrifft, in den Klassenordner, der Rest zum Lernbereich.
- BwR ohne genannten Zweig heißt immer **Zweig II**.
- **Abschnittsordner sind nummeriert (Lehrkraft, 28.12.2026):** `9.1.5-unternehmerlohn` ist Abschnitt 1.5 im Heft, die Ordner stehen also in der Reihenfolge des Hefts. Ab zehn Abschnitten im Lernbereich zweistellig (`9.2.05-kauf-buchen`), damit die Sortierung stimmt. Der Ordnername ist zugleich die ID in `bereiche.json`. Ändert sich eine Abschnittsnummer, werden Ordner, ID und Verweise mitgeändert. Klasse 10 genauso, sobald gebaut wird.
- LB-Nummern folgen dem **LehrplanPLUS**. Achtung: Bei den Verlagsblättern AK9 sind LB 2 und LB 3 vertauscht (AK9-LB2 = Finanzierung = unser LB 03, AK9-LB3 = Anlagenbereich = unser LB 02).

## Rechte und Quellen

- Das Repo ist **öffentlich**: nur eigene Inhalte, keine Seiten, Texte, Bilder oder Cliparts von Verlagen oder Kollegen. Verlagsmaterial nur in eigenen Worten auswerten, Kapitelnummern nennen ist erlaubt.
- Lizenzen: Hefte und Inhalte **CC BY-SA 4.0**, Code **GPL-3.0-or-later**, Lehrplantexte ausgenommen (Einzelheiten in `README.md`). Jedes Heft trägt auf der Titelseite oder am Ende „CC BY-SA 4.0 · nic0nic“ mit Repo-Adresse. Fremder Code oder fremde Schriften nur mit passender Lizenz und Nennung.
- Keine echten Firmen, keine personenbezogenen Daten.
- Quellen im Austausch (`~/austausch`, nur lesen): `AK9 - LB*.pdf`, `Stoff Schulaufgabe 1/Conto 9 II.pdf` (Scan ohne Textebene), `kontenplan.md`, `BwR Vokabelheft.md`, `BwR Operatorenkatalog.md`, `ISB_RS_BwR_Handreichung_2025-06.pdf`, Beispielhefte `01-03 Finanzierung_101/` und `04_05_Zinsrechnung Heft/`, `LB 03 Finanzierung Ergänzung/`. Für die 10. Klasse: `ak bikes/AK10 - *.docx`, `WiKo_10.pdf` (viele Rechenfehler, jede Zahl prüfen), `JoJo-Print BwR 10 *.pdf` (Scan ohne Text), `Wiederholung AK 10 Anfangsseiten.pdf`.
- Die AP-Lösungen im Skill `bwr-ap-lehrplan-mapping` sind Lösungsvorschläge von Lehrkräften, **nicht amtlich**. Sie zeigen, was üblich ist, können aber falsch oder zu eng sein. Bei Zweifeln fachlich prüfen und den Widerspruch in `Notes/` festhalten.
- Maßgeblich ist der Lehrplan. „z. B.“ leitet eine Auswahl ein: wenige Beispiele nehmen und notieren, was wegfällt.

## Inhalt

- **Problemorientiert:** Am Anfang steht ein Problem bei Saitgig, der Stoff ist das Werkzeug zur Lösung.
- **Selbst erschließen lassen**, wo es gelingt: aus Beispielen, Vergleichen und Zahlen auf Regel oder Formel kommen. Wo es zu lang oder erzwungen wäre, knapp vormachen. Im Konzept je Abschnitt begründen.
- Beim Erschließen die Zielformel nicht vorher verraten. Danach steht das gesicherte Ergebnis da, damit niemand mit einem Irrtum weiterlernt. Für Festgefahrene gibt es Hilfen.
- **Input knapp und am Beispiel** (z. B. Kontokorrent an einem Kontoverlauf), keine Textwände.
- **Abwechslung** bei Erklärweise und Aufgabentypen. Nicht jeder Abschnitt nach demselben Schema.
- **Keine langen Schreibaufträge.** Jede Aufgabe muss der Schüler anhand der Lösung selbst prüfen können. Kurze Begründungen sind erlaubt, wenn die Lösung zeigt, was enthalten sein muss.
- Aufgaben mit Operatoren, auf AP-Niveau hinführend, ohne Punkte. Skills: `bwr-aufgabenstellungen-afb`, `bwr-uebungsaufgaben`.
- **Nur Stoff des Lernbereichs.** Keine Wiederholungskapitel aus 7/8. Verknüpfungen mit anderem Stoff in Übungen und als kleiner Kasten am Rand („Verknüpfung: …“).
- Unternehmen ist immer **Saitgig** (Gitarren, Kürzel `saitgig` in `bwr-ressourcen`). Zahlen und Personen nach `BWR/Saitgig.md`; begründete Abweichungen sind erlaubt, wenn sie der Erarbeitung helfen. Privates (Zinsen, Geldanlage, Handyvertrag) darf aus dem Alltag kommen.
- Zeitabhängige Werte (Basiszinssatz, GWG-Grenzen, Steuersätze) recherchieren und mit Stand in `Notes/` festhalten.

## Rückmeldung der Lehrkraft zu LB 01 (24.12.2026, gilt für alle Lernbereiche)

- **Rolle:** Die Schüler sind Mitarbeiterin oder Mitarbeiter bei Saitgig, wie in der AP („Als Mitarbeiterin bzw. Mitarbeiter im Unternehmen …“). Jakob ist der Chef, kein Freund der Familie, der um Rat fragt.
- **Hilfen sind ein Angebot:** Jede Aufgabe muss allein mit dem Heft lösbar sein, ohne QR-Code und ohne Hilfe. Alles, was man dafür wissen muss, steht vor der Aufgabe im Heft. Die Hilfe gibt nur einen zusätzlichen Tipp.
- **Stabsstelle:** Ihre Linie zweigt im Organigramm von der senkrechten Linie unter der Unternehmensleitung ab, nicht direkt vom Kasten der Leitung.
- **Seitenumbrüche:** Überschrift und Fall eines Abschnitts stehen nicht allein am Seitenende, wenn das Material oder die erste Aufgabe erst auf der nächsten Seite kommt. Wenn es passt, wandern sie mit auf die nächste Seite, notfalls dort etwas kürzen.

## Rückmeldung der Lehrkraft zum ersten gebauten Bereich (24.12.2026)

- **Lückentexte nur, wo sie wirklich etwas bringen.** Sie sind erlaubt, aber oft die bequeme Lösung. Vor jeder Lücke fragen: Kann der Schüler sie mit dem füllen, was bis dahin im Heft steht? Weiß er, was gemeint ist? Lernt er dabei etwas? Sonst geht es besser: eindeutige Aufgabe mit Operator, Infotext ohne Lücke, oder ein Wortspeicher dazu. Nicht zu viele Lücken auf einmal.
- Platz für Ergebnisse gibt es weiter: Rechenfelder, Tabellen, T-Konten, Buchungssätze. Der Schüler muss vorher wissen, was dort hineingehört.
- Gehört ein Wert im Text zu einer Stelle in einer Rechnung oder Tabelle, bekommen beide dieselbe **Zahl im Kreis** (①, ②).
- **Saitgig nicht immer wieder vorstellen.** Das ganze Heft spielt dort. Wer Jakob ist und was der Betrieb macht, steht einmal vorn.
- **T-Konten symmetrisch:** Soll und Haben gleich breit, die Mittellinie in der Mitte.
- Summen und Differenzen so anlegen, dass man wirklich **untereinander** rechnet.
- **Ein Schema statt mehrerer:** Rückwärts oder in der Mitte rechnen die Schüler mit demselben Schema. Keine eigenen Schemata zum Auswendiglernen.

## Rückmeldung der Lehrkraft zum Heft LB 01 (25.12.2026, gilt für alle Lernbereiche)

- **Rechnungen nicht vorgeben:** Statt vorgedruckter Rechnung mit Lücken (`12 · 5.500,00 = …`) ein kariertes Feld mit 3 bis 4 Reihen.
- **Operator statt Schreibanweisung:** Die Klasse soll sich an Operatoren gewöhnen. Keine Zusätze wie „Schreibe einen ganzen Satz nach diesem Muster“, keine vorformulierten Satzanfänge, dafür leere Zeilen. „Entscheide“ verlangt eine Begründung (beim ersten Mal darauf hinweisen). Aussagen: „Gib unter Angabe des Kennbuchstabens an, ob die Aussage richtig oder falsch ist.“ Teilaufgaben mit verschiedenen Anforderungen bekommen verschiedene Operatoren.
- **Nichts Falsches ausrechnen lassen:** Eine falsche Buchung oder Rechnung wird nicht durchgerechnet, sonst wirkt sie wie ein Verfahren.
- **Begriffe vor der Aufgabe:** Merkkasten zuerst, wenn die Aufgabe seine Begriffe benutzt.
- **Fälle eindeutig machen:** Der Fall enthält so viel Zusammenhang, dass nur eine Lösung passt.
- **Platz nutzen:** Lücken und Buchungssätze über die ganze Breite, auch große Schrift muss hineinpassen. Alle Schreiblinien sehen gleich aus (grau).
- **Summen** in Konten mit Summenstrich wie beim Kontoabschluss.
- **Hilfe** erscheint als Knopf an der Aufgabe, nicht als „(Hilfe)“ im Text. In der Quelle bleibt `**(Hilfe)**` stehen, die Werkzeuge machen daraus den Knopf.
- **Unternehmerlohn** umfasst Arbeitsentgelt, Verzinsung des Eigenkapitals und Risikoprämie (wie AK9). Ersetzt die frühere Entscheidung, sie zu trennen. In 10.3 ist der *kalkulatorische* Unternehmerlohn nur das Entgelt für die Arbeit.
- **Führungskräfte** tragen Namen mit Anspielung auf Gitarristen oder Bassistinnen (Jimmy Page → Jakob Seite, Carol Kaye → Carola Kain). Liste in `BWR/Saitgig.md`.
- „autoritär“ und „autoritativ“ werden gleichbedeutend verwendet, beide Wörter nennen.

## Rückmeldung der Lehrkraft zum Heft LB 02 (25.12.2026, gilt für alle Lernbereiche)

- **Richtig/Falsch-Aufgaben:** „Gib an, ob …“ oder „Kreuze für jede Aussage richtig oder falsch an.“ „Beurteile“ ist dafür der falsche Operator (ersetzt die Formulierung aus LB 01).
- **Keine Ortsangabe „links“ oder „rechts“ für Eingabefelder neben Konten oder Buchungen**, sie wird mit Soll und Haben verwechselt. Erlaubt bleibt die Erklärung selbst (Soll ist die linke Seite des Kontos), z. B. in „Kurz erinnert“.
- **Tabellen:** keine Schreiblinie hinter einer Zahl im Kreis, die Zelle ist das Feld. Lücken im Text brauchen Zeilenabstand für Handschrift.
- **Keine Kontrollzahlen** und keine Lösungshinweise in der Aufgabe, sie gehören in die Online-Hilfe. Einfache Prozentrechnung kann die Klasse, nicht vormachen.
- **Einführungsbeispiele ohne Zufallsgleichheit:** Zwei verschiedene Größen (z. B. Listenpreis und Anschaffungskosten) dürfen nicht denselben Betrag haben.
- **Bestandskonten** enthalten im Betrieb mehrere Anlagen: nicht mit nur einer Anlage abschließen.
- **Rechnungen als Bruch** schreiben, Prozentsatz mit `100 %` im Zähler. Abkürzungen (AK) in Aufgaben ausschreiben.
- **Verweise eindeutig:** „die Tabelle aus 2.6.1“ statt „die Übersicht“.
- **Schreibaufträge ohne Mehrwert für das Fach** weglassen.

## Z-Aufgaben (Lehrkraft, 25.12.2026)

- **Was beim Kürzen aus dem Pflichtweg fällt, bleibt als Z-Aufgabe (Zwischenaufgabe) erhalten**, außer es ist fachlich falsch oder überholt. Z-Aufgaben sind in der HTML-Auswahl zuwählbar, Standard ist aus.
- **Nummern:** `Z 1.5.1` steht nach Aufgabe 1.5.1 (`Z 1.5.0` vor der ersten). Teilaufgaben: `z0)` vor a), `z1)` nach a), `z2)` nach b). Reihenfolge z0) a) z1) b) z2). Die normalen Nummern und Buchstaben sind gleich, ob Z-Aufgaben gewählt sind oder nicht.
- Ohne Z-Aufgaben muss alles lösbar bleiben: Braucht eine normale Aufgabe ein Ergebnis daraus, steht der Wert in ihrer Angabe.

## Wünsche der Lehrkraft vom 25.12.2026

- **Eingeschränktes Vorwissen:** Die Hefte müssen auch mit lückenhaftem Stoff aus 7 und 8 machbar sein. Vorn steht deshalb „Kurz erinnert“ (`werkzeuge/kurz-erinnert.md`: Buchen, Umsatzsteuer, Ziel, Abschluss), in der HTML-Auswahl abwählbar. Beim ersten Buchungssatz eines Lernbereichs steht zusätzlich ein Dreizeiler (`klasse=vor` hält ihn bei der Aufgabe dahinter). Fachwörter beim ersten Vorkommen kurz erklären.
- **Motivation und roter Faden:** Jeder Bereich sagt am Anfang, worum es geht. Fragen aus dem Fall werden beantwortet. Wiederholende Übungen als freiwilliges Training kennzeichnen.
- **Prüfungen auf AP-Niveau** am Ende jedes Lernbereichs, wahlweise (`"optional": true`, Ordner `9.N.n-pruefung`). Für sie gelten eigene Regeln: Punkte, Vorwissen aus 7, 8 und früheren Lernbereichen, Operatoren und Anspruch wie in der AP, keine Hilfen, kein QR-Code. Format und Belege: `BWR/Notes/Konzept Prüfungen.md`.
- **HTML-Auswahl:** Einstellungen hinter dem Zahnrad. Merkblätter als eigener Ausdruck, A4 oder A5 (zwei nebeneinander auf A4 quer).

## Bausteine je Abschnitt

Ein Abschnitt ist ein Thema (z. B. „Effektiver Zinssatz“), nicht ein ganzer Lernbereich. Mehrere zusammengehörende Abschnitte bilden einen **Bereich** (z. B. „Führung“ in LB 01). Einzeln abwählbar sind:

1. **Erarbeitung**
2. **Übungen**
3. **Hilfen und Lösungen** (auch zu Aufgaben der Erarbeitung) als **eigene Datei**, die digital beiliegt und nicht gedruckt werden muss. Hilfen stehen getrennt vor den Lösungen, damit sie nichts verraten. Im Heft wird über die Aufgabennummer verwiesen („Lösung 3.2“), nie über Seitenzahlen. Lösungen dürfen ausführlich sein: Rechenweg und typische Fehler erklären, sie ersetzen die Lehrkraft
4. **Zusammenfassung** als Lernblatt, eine Seite, ohne Lücken. Es gibt sie **je Bereich, nicht je Abschnitt**, also etwa zwei bis vier im ganzen Lernbereich. Sie steht nach dem letzten Abschnitt des Bereichs

Nach einem fertig erarbeiteten Thema folgt der **AP-Verweis**: nur Jahr, Termin und Aufgabe („AP 2024 HT 3.2“), sonst nichts. Nur Aufgaben nennen, die mit dem bis dahin gelernten Stoff lösbar sind. Quelle: Skill `bwr-ap-lehrplan-mapping` (2023–2025), Originalaufgabe vorher ansehen.

**Umfang:** Obergrenze für die gedruckten Seiten (ohne Lösungen, ohne Zusatzplatz im „dicken Heft“):

| LB | Erarbeitung | Übungen | Zusammenfassung | Obergrenze |
|---|---:|---:|---:|---:|
| 01 | 15 | 8 | 2 | **25** |
| 02 | 20 | 16 | 3 | **39** |
| 03 | 23 | 14 | 4 | **41** |
| 04 | 22 | 13 | 4 | **39** |
| 05 | 16 | 10 | 2 | **28** |
| Summe | 96 | 61 | 15 | **172** |

Zwischen Erarbeitung und Übungen darf verschoben werden, die Obergrenze gilt. Titelseite, Inhaltsverzeichnis und Arbeitsplan kommen dazu. Gekürzt wird zuerst, was die AP nicht prüft und der Lehrplan nur als Auswahl nennt.

**Platz zum Schreiben:**
- Immer im Heft: Lücken, Tabellen, T-Konten und geführte erste Beispiele, die man zum Nachvollziehen selbst rechnet (Platz wird erzwungen).
- Echte Übungen: Standard ist nur die Angabe, bearbeitet wird im eigenen Heft. Platz gibt es als Option („dickes Heft“).

## Geschäftsjahr als Variable

- In allen Quellen steht statt einer Jahreszahl `{{GJ}}` (laufendes Geschäftsjahr), `{{GJ-1}}`, `{{GJ+1}}` usw., z. B. `31.12.{{GJ}}` oder Rechnungsnummer `{{GJ}}-118`. Ausnahme: echte Daten wie AP-Verweise und der Stand gesetzlicher Werte.
- Das Geschäftsjahr ist das Kalenderjahr, in dem das Schuljahr beginnt: Schuljahr 2025/26 → GJ 2025. Die HTML-Auswahl erkennt es am Datum: **August bis Dezember = aktuelles Jahr, Januar bis Juli = Vorjahr**. Der Wert ist dort von Hand änderbar. Eingesetzt wird er im Browser, ohne Neubau.
- Inhalte müssen in jedem Jahr stimmen: keine Wochentage, kein 29.02., keine Ergebnisse, die von der Jahreszahl abhängen. Laufzeiten mit 30/360 rechnen.
- Gesetzliche Werte, die sich ändern (Basiszinssatz, GWG-Grenzen), nicht fest an `{{GJ}}` binden, sondern als Angabe in der Aufgabe nennen („Der Basiszinssatz beträgt …“).

## HTML-Auswahl (Heft zusammenstellen)

- Eine HTML-Datei, die offline per Doppelklick läuft. PDF über den Druckdialog.
- An- und abwählbar: je Abschnitt Erarbeitung, Übungen und Lösungen, je Bereich die Zusammenfassung. Dazu die Option „Platz zum Schreiben bei Übungen“.
- Reihenfolge: **empfohlen**, **Lehrplan** oder **eigene**. Die eigene warnt, wenn ein Abschnitt vor seiner Voraussetzung steht oder diese fehlt.
- Hilfen und Lösungen werden als eigene Datei erzeugt, passend zur Auswahl. Mitdrucken ist eine Option, Standard ist aus.
- Gewählte Teile fließen ineinander: Nur Bereiche und Zusammenfassungen beginnen auf einer neuen Seite, nicht jeder Teil. Der Umbruch wird deshalb im Browser nach der Auswahl berechnet.
- **Seitenumbrüche von Hand (Lehrkraft, 24.12.2026):** Beim Zusammenstellen kann man in der Vorschau vor jedem Kasten einen Seitenumbruch einfügen oder einen vorhandenen entfernen. Danach wird neu umbrochen. Ohne Eingriff gilt die Regel aus `werkzeuge/umbruch-regel.js`. Ein entfernter Umbruch kann nur wirken, wenn der Inhalt noch auf die Seite passt, sonst sagt die Seite das. Die Einstellungen gehören zur Auswahl und lassen sich zurücksetzen.
- **Merkkästen verschieben (Lehrkraft, 24.12.2026):** Option mit drei Stellungen: an ihrem Platz (Standard), ans Ende des Abschnitts (hinter die Übungen) oder ans Ende des Bereichs. Zusätzlich ist jeder Merkkasten einzeln entscheidbar. An der alten Stelle steht ein Verweis mit Seitenzahl. Merkkästen, die man für eine Aufgabe braucht, sind in der Quelle gekennzeichnet: Sie bleiben bei der Gesamteinstellung stehen, lassen sich einzeln verschieben und zeigen dann eine Warnung.
- Seitenzahlen, Inhaltsverzeichnis und Verweise passen sich der Auswahl an.
- Dafür braucht jeder Abschnitt im Konzept eine feste **ID** (z. B. `9.3.06-effektivzins`) und eine Liste seiner **Voraussetzungen** (IDs).

## Gestaltung und Technik

- Skills `selbstlernheft-html` und `html-arbeitsblatt` (Quelle ist immer Markdown), Belege, Buchungen, T-Konten und Bilanzen mit `bwr-ressourcen`. Abweichung vom Skill: Lösungen sind eine eigene digitale Datei, keine Auslegeblätter im Klassenzimmer. Formulierungen wie „hole dir das Lösungsblatt“ vermeiden.
- A4, schwarz-weiß, Standardlayout ohne Skin. Nur Lösungen sind blau.
- **Deckblatt (Lehrkraft, 28.12.2026):** farbig als Standard, schwarz-weiß oder ohne zur Wahl (`--deckblatt`, in der HTML-Auswahl hinter dem Zahnrad). Es steht ungezählt vor Seite 1, außerhalb des Umbruchs: Aufgabennummern, QR-Adressen und Seitenzahlen ändern sich nie dadurch. Nur für Hefte aus einem Lernbereich, nicht für Lösungen, Merkblätter und einzelne Prüfungen. Gezeichnet in `werkzeuge/deckblatt.py`, in die Hefte kommen nur abgehakte (`DECKBLATT` in `einstellungen.py`). Text muss auch auf einem Schwarz-Weiß-Drucker lesbar sein (Kontrast mindestens 4,5 : 1).
- Formeln untereinander, nie mit „·“ oder Komma in einer Zeile.
- Konten mit Nummer und Kürzel (`2800 BK`) nach `kontenplan.md`. Beträge `1.250,00 €`.
- Alle Zahlen per Skript nachrechnen, nach dem Bauen Überlauf und Vorschaubilder prüfen.

## Rechner schonen (8 Kerne, 15 GB RAM, kein Swap)

- Höchstens **3 Agenten** gleichzeitig, insgesamt höchstens **ein** Chromium, immer mit `nice -n 19`. Raster bis 150 dpi, Zwischendateien ins Scratchpad und danach löschen.
- Vor jedem Agentenstart `free -h`: unter 4 GB verfügbar keinen neuen starten, unter 2 GB laufende eigene Agenten anhalten.

## Git

- Der Ordner gehört `nico`. Claude braucht deshalb bei jedem Git-Befehl `-c safe.directory=/home/claude/selbstlernheft`.
- Commits: `git -c safe.directory=/home/claude/selbstlernheft -c user.name=Claude -c user.email=noreply@anthropic.com commit …`, selbstständig nach jedem sinnvollen Arbeitsschritt, **ohne nachzufragen**. Pushen macht die Lehrkraft.
- **Branches:** Gearbeitet und committet wird auf `beta`. Auf `main` kommt nur, was die Lehrkraft freigegeben hat, je Lernbereich. Freigegebene stehen unter `FREI` in `werkzeuge/einstellungen.py`: Fußzeile ohne „Beta“, Aufgabennummern bleiben fest.
- Gebaute Dateien (`Heft/Ausgabe/`, PDF und HTML) stehen in `.gitignore` und werden mit `bauen.py` erzeugt. Ins Repo kommen sie erst, wenn ein Heft fertig ist.
- Nach dem Anlegen von Dateien: `find . -user claude -not -path './.git/*' -exec chmod g+rwX {} +`
