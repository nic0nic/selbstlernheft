#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Baut aus den Bausteinen das Heft und die Datei „Hilfen und Lösungen“ (HTML + PDF nach Ausgabe/).

  python3 bauen.py                                  alles, was es gibt
  python3 bauen.py --gj 2027                        anderes Geschäftsjahr
  python3 bauen.py --nur 9.1-privatkonto            nur diese Abschnitte (Komma trennt)
  python3 bauen.py --ohne uebungen                  Teile weglassen: erarbeitung, uebungen, zusammenfassung
  python3 bauen.py --lehrkraft                      zusätzlich das Heft mit ausgefüllten Lücken
  python3 bauen.py --ohne-qr                        ohne QR-Codes zu den Online-Lösungen

„Beta“ in der Fußzeile und die Adresse der Online-Lösungen stehen in werkzeuge/einstellungen.py.

Bausteine je Abschnitt im Ordner <ID>/: erarbeitung.md, uebungen.md, dazu hilfen-loesungen.md (zur Erarbeitung)
und uebungen-hilfen-loesungen.md (zu den Übungen). Je Bereich: bereich-<name>.md, zusammenfassung-<name>.md.
vorspann.md (Vorstellung von Saitgig, „So arbeitest du“) steht immer nach der ersten Überschrift, egal was gewählt ist.
In den Lösungsdateien trennt die Zeile „# Lösungen“ die Hilfen von den Lösungen.
Aufgabennummern stehen fest in den Quellen und werden hier nur geprüft.
"""
import argparse, datetime, glob, os, re, subprocess, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
AUS = HIER / 'Ausgabe'
sys.path.insert(0, str(HIER.parents[3] / 'werkzeuge'))
import einstellungen, qr

NAME = 'LB 01 Heft'
FUSS = ('Beta · ' if einstellungen.BETA else '') + 'CC BY-SA 4.0 · nic0nic · https://github.com/nic0nic/selbstlernheft'

# Empfohlene Reihenfolge: Bereich → [(ID, Nummer, AP-Verweis)]
BEREICHE = [
    ('fuehrung', [('9.1-fuehrungsaufgaben', '1.1', ''), ('9.1-leitungssysteme', '1.2', 'AP 2023 NT 2.2, AP 2024 NT 6.1.1 bis 6.1.3'),
                  ('9.1-fuehrungsstile', '1.3', 'AP 2023 HT 3.4.3, AP 2023 NT 2.1, AP 2024 HT 2.1.3, AP 2024 NT 6.2, AP 2025 HT 3.3.1'), ('9.1-fuehrungstechniken', '1.4', '')]),
    ('geld', [('9.1-unternehmerlohn', '1.5', ''),
              ('9.1-privatkonto', '1.6', 'AP 2024 NT 6.3.1 und 6.3.2'),
              ('9.1-privatabschluss', '1.7', 'AP 2023 HT 5.2.1, AP 2024 NT 6.3.3, AP 2025 HT 5.2.1')]),
]


def standard_gj():
    h = datetime.date.today()
    return h.year if h.month >= 8 else h.year - 1


def finde_blatt():
    if os.environ.get('BLATT_JS'):
        return os.environ['BLATT_JS']
    treffer = glob.glob(str(Path.home() / '.claude/plugins/**/html-arbeitsblatt/scripts/blatt.js'), recursive=True)
    if not treffer:
        sys.exit('blatt.js nicht gefunden. Pfad in der Umgebungsvariablen BLATT_JS angeben.')
    return max(treffer, key=os.path.getmtime)


def lies(p, gj):
    if not p.exists():
        return ''
    return re.sub(r'\{\{GJ\s*([+-]\s*\d+)?\s*\}\}', lambda m: str(gj + int((m[1] or '0').replace(' ', ''))), p.read_text(encoding='utf-8')).replace(' €', '\u00a0€').strip()


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--gj', type=int, default=standard_gj())
    a.add_argument('--nur', default='')
    a.add_argument('--ohne', default='')
    a.add_argument('--lehrkraft', action='store_true')
    a.add_argument('--ohne-qr', action='store_true')
    a.add_argument('--vorschau', action='store_true')
    a.add_argument('-o', default=str(AUS))
    o = a.parse_args()
    nur, ohne = [set(x for x in s.split(',') if x) for s in (o.nur, o.ohne)]
    bekannt = {i for _, l in BEREICHE for i, _, _ in l}
    if nur - bekannt or ohne - {'erarbeitung', 'uebungen', 'zusammenfassung'}:
        sys.exit(f'Unbekannt: {nur - bekannt or ohne}')

    heft, hilfen, loesungen = [], [], []
    for bereich, abschnitte in BEREICHE:
        teile = []
        for ident, nr, ap in abschnitte:
            if nur and ident not in nur:
                continue
            d, da = HIER / ident, False
            for art, lsg in (('erarbeitung', 'hilfen-loesungen'), ('uebungen', 'uebungen-hilfen-loesungen')):
                text = '' if art in ohne else lies(d / f'{art}.md', o.gj)
                if not text:
                    continue
                da = True
                # „## 1.5 Titel“ → Nummer als Marke
                teile.append(re.sub(r'^(## )(\d+\.\d+) ', r'\1<span class="nr">\2</span> ', text, flags=re.M))
                l = lies(d / f'{lsg}.md', o.gj)
                if l:
                    h, _, s = l.partition('# Lösungen')
                    hilfen.append(h.replace('# Hilfen', '').strip())
                    loesungen.append(s.strip())
            if da and ap:
                teile.append(f'<div class="ap">Jetzt lösbar: <b>{ap}</b></div>')
        if teile:
            z = '' if 'zusammenfassung' in ohne else lies(HIER / f'zusammenfassung-{bereich}.md', o.gj)
            heft += [lies(HIER / f'bereich-{bereich}.md', o.gj), *teile, z]
    if not heft:
        sys.exit('Keine Bausteine gefunden.')
    # Beginnt die Auswahl nicht mit Abschnitt 1, sagt der Kopf, dass nichts fehlt
    erste = re.search(r'^## <span class="nr">([\d.]+)', '\n'.join(heft), flags=re.M)
    start = f'Dieses Heft beginnt mit Abschnitt {erste[1]}. Es fehlt nichts. ' if erste and not erste[1].endswith('.1') else ''
    beispiel = f'{erste[1]}.2' if erste else '1.5.2'
    heft[0] += '\n\n' + lies(HIER / 'vorspann.md', o.gj).replace('{{START}}', start).replace('{{BEISPIEL}}', beispiel).replace('{{QR}}', '' if o.ohne_qr else ' Oder scanne den **QR-Code** neben der Aufgabe.')
    heft, hilfen, loesungen = ['\n\n'.join(x for x in t if x) for t in (heft, hilfen, loesungen)]
    fehler = pruefen(heft, hilfen, loesungen)
    if not o.ohne_qr:
        heft = qr.einsetzen(heft, o.gj)

    vor = f'---\nfach: BwR 9 II · Lernbereich 1\nkopf: nein\nnummern: nein\nfuss: BwR 9 II, LB 1, %s · {FUSS}\n---\n\n'
    dateien = {NAME: (vor % 'Heft' + heft, 'schueler'),
               'LB 01 Hilfen und Lösungen': (vor % 'Hilfen und Lösungen' + '# Hilfen\n\n' + zusammenhalten(hilfen) + '\n\n# Lösungen {neue-seite}\n\n' + zusammenhalten(loesungen), 'loesung')}
    if o.lehrkraft:
        dateien[NAME + ' ausgefüllt'] = (vor % 'Heft ausgefüllt' + heft, 'loesung')
    aus = Path(o.o).resolve()
    aus.mkdir(parents=True, exist_ok=True)
    code = 1 if fehler else 0
    for name, (text, fassung) in dateien.items():
        # Quelle liegt kurz neben den Bausteinen, damit ../../Ressources/ stimmt
        tmp = HIER / '_bau'
        tmp.mkdir(exist_ok=True)
        md = tmp / f'{name}.md'
        md.write_text(text + '\n', encoding='utf-8')
        try:
            code |= subprocess.run(['nice', '-n', '19', 'node', finde_blatt(), str(md), '--nur', fassung, '--nacheinander',
                                    '--skin', str(HIER / 'heft.css'), '-o', str(aus), *(['--vorschau'] if o.vorschau else [])]).returncode
        finally:
            md.unlink()
            tmp.rmdir()
        # blatt.js hängt an die Lösungsfassung „_Loesung“ an
        for alt in aus.glob(f'*/{name}_Loesung*'):
            alt.replace(alt.with_name(alt.name.replace('_Loesung', '', 1)))
    sys.exit(code)


def zusammenhalten(md):
    """Fließtext zwischen Überschriften und Kästen als INFO|zusammen, damit Konto und Erklärung nicht getrennt werden."""
    out, puffer = [], []
    def leeren():
        while puffer and not puffer[-1].strip():
            puffer.pop()
        while puffer and not puffer[0].strip():
            puffer.pop(0)
        if puffer:
            out.extend(['', '> [!INFO|zusammen]', *('> ' + z for z in puffer), ''])
        puffer.clear()
    for z in md.split('\n'):
        if z.startswith(('#', '>')):
            leeren()
            out.append(z)
        elif out and out[-1].startswith('>') and not puffer and not z.strip():
            out.append(z)
        else:
            puffer.append(z)
    leeren()
    return '\n'.join(out)


def aufgabennummern(md):
    """Nummern so, wie blatt.js sie vergibt: nr=… des Kastens und die erste Ziffer der Liste, dann weiter."""
    out = []
    for m in re.finditer(r'^> \[!AUFGABEN\|([^\]]*)\].*\n((?:>.*\n?)*)', md, flags=re.M):
        p = re.search(r'nr=([\d.]+)', m[1])
        if not p:
            sys.exit('Aufgabenkasten ohne nr=…: ' + m[0][:80])
        z = [int(x) for x in re.findall(r'^> (\d+)\. ', m[2], flags=re.M)]
        if z != list(range(z[0], z[0] + len(z))):
            sys.exit(f'Nummern in einem Kasten müssen fortlaufen: {p[1]} {z}')
        out += [(f'{p[1]}.{n}', '(Hilfe)' in t) for n, t in zip(z, re.split(r'^> \d+\. ', m[2], flags=re.M)[1:])]
    return out


def pruefen(heft, hilfen, loesungen):
    nr = aufgabennummern(heft + '\n')
    alle = [n for n, _ in nr]
    f = [f'{n} doppelt' for n in set(alle) if alle.count(n) > 1]
    H, L = re.findall(r'^### Hilfe ([\d.]+)', hilfen, flags=re.M), re.findall(r'^### Lösung ([\d.]+)', loesungen, flags=re.M)
    f += [f'Lösung {n} fehlt' for n in alle if n not in L] + [f'Lösung {n} ohne Aufgabe' for n in L if n not in alle]
    f += [f'Hilfe {n} fehlt' for n, h in nr if h and n not in H] + [f'Hilfe {n} ohne „(Hilfe)“ im Heft' for n in H if (n, True) not in nr]
    print(f'{len(alle)} Aufgaben, {len(H)} Hilfen, {len(L)} Lösungen' + (': ' + '; '.join(f) if f else ', Verweise stimmen'), flush=True)
    return f


if __name__ == '__main__':
    main()
