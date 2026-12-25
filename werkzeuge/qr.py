#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""QR-Codes zu den Online-Lösungen (braucht qrencode).

  python3 qr.py 1.5.3 --gj 2026 > code.svg

  adresse('1.5.3', 2026)     https://vl.nimals.de/heft/bwr9/#1.5.3-26
  svg('1.5.3', 2026)         SVG-Text (ohne Ruhezone, die lässt das Heft rundherum frei)
  einsetzen(md, 2026)        setzt in jeden Aufgabenkasten den Code zur ersten normalen Aufgabe (Aussehen: .qr und .qrlink in heft.css)
  hilfe(md, 2026)            macht aus **(Hilfe)** in einer Aufgabe den Knopf .hk am rechten Rand ihrer ersten Zeile (bei einer
                             Teilaufgabe „b)“: in deren Zeile), je Aufgabe einer, mit Link
                             zur Online-Hilfe dieser Aufgabe (ohne Jahr: nur der Knopf, z. B. ohne QR-Codes und in auswahl.py)
  bloecke(md)                Aufgabenkästen einer Quelle: [(Titel, ['1.5.3', …])]

„-26“ ist das Geschäftsjahr des gedruckten Hefts. Ohne den Zusatz nimmt die Seite das Jahr nach dem heutigen
Datum, und ab August hätten Heft und Lösung verschiedene Jahreszahlen. Hinter dem # bleibt die Adresse kurz
(QR-Version 3, 29 Module), und der Browser schickt weder Nummer noch Jahr an den Server.
"""
import argparse, re, subprocess

import zwischen
from einstellungen import ADRESSE

KASTEN = zwischen.KASTEN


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
    return [k for _, k, _ in zwischen.punkte(kopf, inhalt)[1]] if re.search(r'\bnr=[\d.]+', kopf) else []


def fuer_code(nr):
    """Welche Nummer steht im Code des Kastens? Die erste normale Aufgabe, damit der Code immer gleich bleibt, ob Z-Aufgaben
    gewählt sind oder nicht. Nur in reinen Z-Kästen die erste Z-Aufgabe, bei zu langer Adresse (42 Zeichen) ihr Abschnitt."""
    n = next((x for x in nr if not x.startswith('Z')), nr[0])
    return '.'.join(n[1:].split('.')[:2]) if n.startswith('Z') and len(f'{ADRESSE}#{n}-26') > 42 else n


def bloecke(md):
    return [(m[2].strip(), nummern(m[1], m[3])) for m in KASTEN.finditer(md)]


def einsetzen(md, gj):
    def kasten(m):
        nr = nummern(m[1], m[3])
        if not nr:
            return m[0]
        erste = fuer_code(nr)
        link = adresse(erste, gj).removeprefix('https://')
        code = f'<span class="qr">{svg(erste, gj)}</span><span class="qrlink">{link}</span>'
        return f'{m[1]} {code}{m[2].strip()}\n{m[3]}'
    return KASTEN.sub(kasten, md)


def hilfe(md, gj=None):
    def kasten(m):
        p = re.search(r'\bnr=([\d.]+)', m[1])
        out = []
        for t in re.split(rf'^(?=> {zwischen.PUNKT}\. )', m[3], flags=re.M):
            n = re.match(rf'> ({zwischen.PUNKT})\. ', t)
            if n and '(Hilfe)' in t:
                z = t.split('\n')
                # Steht (Hilfe) bei einer Teilaufgabe („b)“), kommt der Knopf in deren Zeile, sonst in die erste
                stelle = wo = next(i for i, x in enumerate(z) if '(Hilfe)' in x)
                anfang = re.match(r'>\s+(?:<div class="bz">)?(?=(?:\*\*|<b>)(?:[a-z]|z[\d.]+)\))', z[wo])
                wo, anfang = (wo, anfang[0]) if anfang else (0, n[0])
                # .hkp merkt sich die alte Stelle: Bräuchte die Aufgabe durch den Knopf eine Zeile mehr, rückt
                # umbruch-regel.js ihn dorthin (rechter Rand der letzten Zeile)
                z = [re.sub(r'[ \u00a0]*(?:\*\*\(Hilfe\)\*\*|<b>\(Hilfe\)</b>)', '<i class="hkp"></i>' if i == stelle else '', x) for i, x in enumerate(z)]
                knopf = f'<a class="hk" href="{adresse(zwischen.voll(p[1], n[1]), gj)}">Hilfe</a> ' if gj and p else '<span class="hk">Hilfe</span> '
                z[wo] = anfang + knopf + z[wo][len(anfang):]
                t = '\n'.join(z)
            out.append(t)
        return f'{m[1]}{m[2]}\n{"".join(out)}'
    return KASTEN.sub(kasten, md)


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('nummer')
    a.add_argument('--gj', type=int, required=True)
    o = a.parse_args()
    print(svg(o.nummer, o.gj))
