# SPDX-License-Identifier: GPL-3.0-or-later
"""Einstellungen für alle Hefte (bauen.py), die Online-Lösungen (loesungen-web.py) und die HTML-Auswahl (auswahl.py)."""

from pathlib import Path

HEFTE = Path(__file__).resolve().parent.parent / 'BWR/9II'

# Von der Lehrkraft freigegebene Lernbereiche: ohne „Beta“ in der Fußzeile, Aufgabennummern ändern sich nicht mehr.
FREI = [1, 2]

# Lernbereiche mit freigegebenem Deckblatt (deckblatt.py). Alle anderen Hefte werden ohne gebaut.
# LB 05: Entwurf liegt vor. Nach dem Haken der Lehrkraft hier die 5 ergänzen, mehr ist nicht nötig.
DECKBLATT = [1, 2, 3, 4]

# Steht gedruckt auf Papier: nie ändern. Veröffentlichte Aufgabennummern nicht neu vergeben.
ADRESSE = 'https://vl.nimals.de/heft/bwr9/'

# Nur diese Abschnitte erscheinen online. Erst eintragen, wenn sie fachlich geprüft sind.
ONLINE = ['1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '1.7', '1.8',
          '2.1', '2.2', '2.3', '2.4', '2.5', '2.6', '2.7', '2.8', '2.9', '2.10', '2.11', '2.12', '2.13',
          '3.1', '3.2', '3.3', '3.4', '3.5', '3.6', '3.7', '3.8', '3.9', '3.10', '3.11', '3.12',
          '4.1', '4.2', '4.3', '4.4', '4.5', '4.6', '4.7', '4.8',
          '5.1', '5.2', '5.3', '5.4', '5.5', '5.6', '5.7']

# Diese Lernbereiche stehen in der HTML-Auswahl „Heft zusammenstellen“: alle, die es auf diesem Branch als Heft gibt.
AUSWAHL = [n for n in range(1, 6) if (HEFTE / f'LB {n:02d}/Heft/bereiche.json').exists()]


def beta_hinweis():
    """Hinweis für HTML-Auswahl und Lösungsseite, leer, wenn alles freigegeben ist."""
    offen = [str(n) for n in AUSWAHL if n not in FREI]
    return f'<p class="beta">Beta: Im Lernbereich {", ".join(offen)} können sich Nummern und Inhalte noch ändern.</p>' if offen else ''
