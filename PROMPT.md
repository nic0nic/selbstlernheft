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

**Phase 4: Bau.** Zuerst ein einzelner Abschnitt als Muster samt einfacher HTML-Auswahl. Nach meiner Rückmeldung die übrigen Abschnitte, jeweils mit Kritik durch einen zweiten Agenten: einmal fachlich mit nachgerechneten Zahlen, einmal aus Sicht eines Schülers, der allein zu Hause sitzt und nur das Heft hat.

**Aufträge an Agenten** nennen immer: `CLAUDE.md` lesen, die genauen Quelldateien, die Datei, in die geschrieben wird, was nicht angefasst werden darf, die Rechnergrenzen, keine weiteren Agenten starten, knapper Bericht.

**Am Ende jeder Sitzung** `STAND.md` aktualisieren: erledigt, offen, meine Entscheidungen, nächster Schritt.

Mach dort weiter, wo `STAND.md` aufhört. Frag nur, wenn eine Entscheidung wirklich bei mir liegt.
