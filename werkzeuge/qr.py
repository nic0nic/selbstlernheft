#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""QR-Codes zu den Online-Lösungen (braucht qrencode).

  python3 qr.py 1.5.3 --gj 2026 > code.svg

  adresse('1.5.3', 2026)     https://vl.nimals.de/heft/bwr9/#1.5.3-26
  svg('1.5.3', 2026)         SVG-Text (ohne Ruhezone, die lässt das Heft rundherum frei)
  einsetzen(md, 2026)        setzt in jeden Aufgabenkasten den Code zur ersten Aufgabe (Aussehen: .qr und .qrlink in heft.css)
  bloecke(md)                Aufgabenkästen einer Quelle: [(Titel, ['1.5.3', …])]

„-26“ ist das Geschäftsjahr des gedruckten Hefts. Ohne den Zusatz nimmt die Seite das Jahr nach dem heutigen
Datum, und ab August hätten Heft und Lösung verschiedene Jahreszahlen. Hinter dem # bleibt die Adresse kurz
(QR-Version 3, 29 Module), und der Browser schickt weder Nummer noch Jahr an den Server.
"""
import argparse, re, subprocess

from einstellungen import ADRESSE

KASTEN = re.compile(r'^(> \[!AUFGABEN\|[^\]]*\])(.*)\n((?:>.*(?:\n|$))*)', re.M)


def adresse(nummer, gj):
    return f'{ADRESSE}#{nummer}-{gj % 100:02d}'


def svg(nummer, gj):
    # ASCII: zwei Zeichen je Modul
    zeilen = subprocess.run(['qrencode', '-l', 'M', '-m', '0', '-t', 'ASCII', adresse(nummer, gj)],
                            check=True, capture_output=True, text=True).stdout.splitlines()
    n, d = len(zeilen), ''
    for y, z in enumerate(zeilen):
        for m in re.finditer(r'(?:##)+', z):
            b = len(m[0]) // 2
            d += f'M{m.start() // 2} {y}h{b}v1h-{b}z'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" shape-rendering="crispEdges" role="img" '
            f'aria-label="QR-Code zur Lösung {nummer}"><path d="{d}"/></svg>')


def nummern(kopf, inhalt):
    p = re.search(r'\bnr=([\d.]+)', kopf)
    return [f'{p[1]}.{n}' for n in re.findall(r'^> (\d+)\. ', inhalt, flags=re.M)] if p else []


def bloecke(md):
    return [(m[2].strip(), nummern(m[1], m[3])) for m in KASTEN.finditer(md)]


def einsetzen(md, gj):
    def kasten(m):
        nr = nummern(m[1], m[3])
        if not nr:
            return m[0]
        link = adresse(nr[0], gj).removeprefix('https://')
        code = f'<span class="qr">{svg(nr[0], gj)}</span><span class="qrlink">{link}</span>'
        return f'{m[1]} {code}{m[2].strip()}\n{m[3]}'
    return KASTEN.sub(kasten, md)


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('nummer')
    a.add_argument('--gj', type=int, required=True)
    o = a.parse_args()
    print(svg(o.nummer, o.gj))
