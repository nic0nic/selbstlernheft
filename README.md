# Selbstlernheft

Arbeitshefte, mit denen Schülerinnen und Schüler der bayerischen Realschule den Stoff selbstständig und ohne Lehrkraft lernen. Im Aufbau: Betriebswirtschaftslehre/Rechnungswesen, Jahrgangsstufe 9 (Wahlpflichtfächergruppe II).

| Lernbereich | Stand |
|---|---|
| 1 Unternehmensführung, 2 Anlagenbereich | freigegeben (Branch `main`) |
| 3 Finanzierung, 4 Kapitalanlage, 5 Forderungen | Beta (Branch `beta`) |

Gebaut wird mit `werkzeuge/bauen.py` (Heft und Lösungen als HTML und PDF) und `werkzeuge/auswahl.py` (Seite zum Zusammenstellen). Das Deckblatt gibt es in Farbe (Standard), in Schwarz-Weiß oder gar nicht: `bauen.py --deckblatt farbe|sw|ohne`.

## Lizenz

Copyright (c) 2026 nic0nic

| Was | Lizenz |
|---|---|
| **Hefte und Inhalte:** Texte, Aufgaben, Lösungen, Grafiken, Belege, Konzepte und Notizen, auch als HTML oder PDF | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de), Text in `LICENSE-CC-BY-SA-4.0` |
| **Code:** Skripte, JavaScript, CSS und die HTML-Auswahl zum Zusammenstellen der Hefte | GPL-3.0-or-later, Text in `LICENSE` |
| **Schriften** der Deckblätter in `werkzeuge/schrift/` (Gloock, Instrument Sans) | SIL Open Font License 1.1, Texte daneben |
| **Lehrplantexte** in `BWR/Lehrplan/` | keine dieser Lizenzen. Sie stammen vom ISB (LehrplanPLUS), siehe die README dort |

Enthält eine HTML-Datei beides, gilt für die Inhalte CC BY-SA 4.0 und für den Programmcode die GPL.

Namensnennung für die Hefte: „Selbstlernheft, nic0nic, CC BY-SA 4.0, https://github.com/nic0nic/selbstlernheft“. Änderungen bitte kenntlich machen.
