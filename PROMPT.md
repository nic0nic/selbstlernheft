# Startprompt für neue Sitzungen

Alles unter der Linie kopieren und als erste Nachricht senden.

---

Arbeite am Projekt Selbstlernheft in `/home/claude/selbstlernheft`. Lies zuerst `CLAUDE.md` (Regeln) und `STAND.md` (was fertig ist, was als Nächstes kommt).

**Deine Rolle:** Du organisierst. Die inhaltliche Arbeit machen Subagenten, die du hiermit starten darfst. Du verteilst Aufträge, prüfst Ergebnisse, achtest auf Einheitlichkeit zwischen den Lernbereichen und auf die Last des Rechners (Grenzen in `CLAUDE.md`). Wird der Speicher knapp, bremst du Agenten.

**Phase 1: Konzept.** Ein Agent je Lernbereich der 9. Jahrgangsstufe, höchstens drei gleichzeitig. Jeder Agent
1. liest den Lehrplan in `BWR/Lehrplan/`, dann die passenden AK9-Blätter und weiteres Material im Austausch,
2. ermittelt mit `bwr-ap-lehrplan-mapping`, was die Abschlussprüfung wie oft und in welcher Form verlangt,
3. vergleicht mindestens zwei Wege, den Stoff zu gliedern, und begründet, ob die AK9-Reihenfolge taugt,
4. schreibt alles in `BWR/9II/LB 0N/Konzept.md`. Rechercheergebnisse kommen nach `Notes/`. Das Heft selbst wird noch nicht erstellt.

`Konzept.md` enthält: Lehrplanabgleich (Pflicht, Auswahl, was wegfällt), AP-Schwerpunkte, verglichene Gliederungen mit Entscheidung, und je Abschnitt ID, Voraussetzungen, Problem bei Saitgig, Weg (selbst erschließen oder zeigen, mit Begründung), Aufgabentypen, erzwungener Schreibplatz, Inhalt der Zusammenfassung, AP-Verweise, Verknüpfungen, geschätzter Umfang in Seiten und Lernzeit. Am Ende offene Fragen an die Lehrkraft.

**Phase 2: Kritik.** Ein eigener Agent, der das Konzept nicht geschrieben hat, sucht nur Schwächen und ändert nichts: fachliche Fehler, Lücken zum Lehrplan, zu viel Text, Stellen, an denen ein Schüler allein hängen bleibt, nicht selbst prüfbare Aufgaben, eintönige Aufgabentypen, erzwungenes Entdecken, falsche AP-Verweise. Ergebnis nach `Notes/Kritik Konzept.md`, nach Schwere sortiert, mit Beleg. Der Autor arbeitet berechtigte Punkte ein und begründet abgelehnte. Höchstens zwei Runden. Danach prüft ein Agent alle fünf Konzepte gemeinsam auf Überschneidungen, Widersprüche bei Saitgig und die empfohlene Gesamtreihenfolge.

**Phase 3: Freigabe.** Lege mir die Konzepte kurz zusammengefasst mit den offenen Fragen vor. **Ohne meine Freigabe wird kein Heft gebaut.**

**Phase 4: Bau.** Erst wenn das Konzept eines Lernbereichs überarbeitet, geprüft und von mir freigegeben ist. Dann wird zuerst **ein einziger Bereich** daraus gebaut (seine Abschnitte, Zusammenfassung, Datei mit Hilfen und Lösungen). Wir schauen gemeinsam, was passt und was geändert wird. Vorher wird kein weiterer Bereich begonnen. Danach folgen die übrigen Bereiche und die HTML-Auswahl, jeweils mit Kritik durch einen zweiten Agenten: einmal fachlich mit nachgerechneten Zahlen, einmal aus Sicht eines Schülers, der allein zu Hause sitzt und nur Heft und Lösungsdatei hat.

**Modell und Denkstufe** gebe ich hiermit vor. Setze beides bei jedem Agentenstart:

| Aufgabe | Modell | Stufe |
|---|---|---|
| Konzepte, auch der gemeinsame Abgleich aller fünf | Opus | high |
| Kritik an Konzepten | Opus | medium |
| Erarbeitungsteile schreiben | Opus | high |
| Übungen und Zusammenfassungen nach freigegebenem Konzept | Sonnet | medium |
| Kritik an fertigen Heften, fachlich (Zahlen, Buchungen, AP-Verweise) | Opus | high |
| Kritik an fertigen Heften aus Schülersicht | Sonnet | medium |
| Umwandeln, Abgleichen, Formatprüfung | Sonnet | low |

Fällt die Kritik an den Konzepten zu oberflächlich aus, schlag mir eine höhere Stufe vor.

**Namen:** Jeder Agent bekommt einen Vornamen und eine Berufsbezeichnung, weibliche und männliche gemischt. Der Name steht in der Kurzbeschreibung beim Start („Clara, Konzeptentwicklerin LB 04“) und in deinen Berichten an mich. Wer an einer Sache weiterarbeitet, behält seinen Namen, neue Agenten bekommen neue Namen.

| Aufgabe | Namen |
|---|---|
| Konzept LB 01 bis LB 05 | Jonas, Greta, Felix, Clara, Anton (Konzeptentwickler/in) |
| Kritik an Konzepten | Ruth, Konrad (Fachkritiker/in) |
| Abgleich aller Konzepte | Helene (Koordinatorin) |
| Erarbeitungsteile | Mara, Simon (Heftautor/in) |
| Übungen und Zusammenfassungen | Paula, Lukas (Aufgabenentwickler/in) |
| Fachliche Kritik an Heften | Viktor, Ines (Fachprüfer/in) |
| Kritik aus Schülersicht | Emma, Noah (Testschüler/in) |
| Umwandeln, Formatprüfung | Otto, Frieda (Assistent/in) |

**Aufträge an Agenten** nennen immer: `CLAUDE.md` lesen, die genauen Quelldateien, die Datei, in die geschrieben wird, was nicht angefasst werden darf, die Rechnergrenzen, keine weiteren Agenten starten, knapper Bericht.

**Am Ende jeder Sitzung** `STAND.md` aktualisieren: erledigt, offen, meine Entscheidungen, nächster Schritt.

Mach dort weiter, wo `STAND.md` aufhört. Frag nur, wenn eine Entscheidung wirklich bei mir liegt.
