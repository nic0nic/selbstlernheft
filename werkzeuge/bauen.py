#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Baut für einen Lernbereich das Heft und die Datei „Hilfen und Lösungen“ (HTML + PDF nach BWR/9II/LB 0N/Heft/Ausgabe/).

  python3 bauen.py --lb 2                           alles, was es gibt
  python3 bauen.py --lb 2 --gj 2027                 anderes Geschäftsjahr
  python3 bauen.py --lb 1 --nur 9.1.6-privatkonto     nur diese Abschnitte (Komma trennt)
  python3 bauen.py --lb 2 --ohne uebungen           Teile weglassen: erarbeitung, uebungen, zusammenfassung
  python3 bauen.py --lb 2 --lehrkraft               zusätzlich das Heft mit ausgefüllten Lücken
  python3 bauen.py --lb 2 --pruefung                mit der Prüfung am Ende (Bereich mit "optional": true)
  python3 bauen.py --lb 2 --ohne-qr                 ohne QR-Codes zu den Online-Lösungen
  python3 bauen.py --lb 2 --ohne-vorspann           ohne Vorstellung von Saitgig und „So arbeitest du“

  python3 bauen.py --lb 2 --z                       mit allen Z-Aufgaben (zwischen.py), nach Ausgabe/Z/
  python3 bauen.py --lb 2 --z Z2.1.3,2.1.4z1        nur mit diesen

  python3 bauen.py --lb 2 --zf-im-heft              Zusammenfassungen im Heft, auch wenn sie sonst Merkblätter sind
  python3 bauen.py --lb 2 --deckblatt sw            Deckblatt in Schwarz-Weiß, farbe (Standard) oder ohne
  python3 bauen.py --lb 2 --ohne-erinnert           ohne die Seite „Kurz erinnert“ (Grundwissen aus 7 und 8)

Für alle Lernbereiche gelten vorspann.md und kurz-erinnert.md (einmal je Datei, nach der ersten Überschrift), heft.css und
umbruch-regel.js (Überschrift und Fall eines Abschnitts bleiben beim ersten Kasten).
„Beta“ in der Fußzeile und die Adresse der Online-Lösungen stehen in einstellungen.py.
Das Deckblatt (deckblatt.py) steht vor Seite 1 und zählt nicht mit. Es gibt es für die Lernbereiche unter DECKBLATT in einstellungen.py.

Bausteine in LB 0N/Heft/, je Abschnitt im Ordner <ID>/: erarbeitung.md, uebungen.md, dazu hilfen-loesungen.md
(zur Erarbeitung) und uebungen-hilfen-loesungen.md (zu den Übungen). Je Bereich: bereich-<name>.md (Überschrift),
zusammenfassung-<name>.md. In den Lösungsdateien trennt die Zeile „# Lösungen“ die Hilfen von den Lösungen.
Aufgabennummern stehen fest in den Quellen und werden hier nur geprüft. Aus **(Hilfe)** in einer Aufgabe wird der
Knopf „Hilfe“ an ihrer ersten Zeile (qr.py). Was noch fehlt, wird übersprungen.

LB 0N/Heft/bereiche.json beschreibt den Lernbereich in der empfohlenen Reihenfolge. Freiwillig neben „bereiche“:
  "merkblaetter": true          Zusammenfassungen kommen nicht ins Heft, sondern in die eigene Datei „LB 0N Merkblätter“
  "bereich_im_vorspann": true   Der Kasten „Für diesen Bereich“ des ersten Bereichs wird Teil von „So arbeitest du“
Aufbau:
  {"lernbereich": 2, "titel": "Anlagenbereich", "bereiche": [
    {"name": "kauf",                 wie in bereich-kauf.md
     "titel": "Vor dem Kauf",
     "abschnitte": [
       {"id": "9.2.01-investition",     Ordner
        "nr": "2.1",                 fest, wird nie neu vergeben
        "titel": "…",                genau wie in „## 2.1 …“, wird geprüft
        "thema": "…",                Fachbegriff für Inhaltsverzeichnis und Auswahl
        "voraussetzungen": ["ID"],   ohne sie nicht lösbar (Hinweis, wenn sie bei --nur fehlen)
        "hilfreich": ["ID"],         empfohlen, kein Hinweis
        "ap": ["AP 2024 HT 4.1"],    mit diesem Abschnitt lösbar
        "ap_mit": [{"ap": "AP 2023 NT 3.1", "braucht": ["ID"]}]}]}]}
                                     freiwillig: erscheint nur, wenn alle Abschnitte unter „braucht“ mitgedruckt werden
"""
import argparse, datetime, glob, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HIER = Path(__file__).resolve().parent
HEFTE = HIER.parent / 'BWR/9II'
sys.path.insert(0, str(HIER))
import deckblatt, einstellungen, qr, zwischen

FUSS = 'CC BY-SA 4.0 · nic0nic · https://github.com/nic0nic/selbstlernheft'


def standard_gj():
    h = datetime.date.today()
    return h.year if h.month >= 8 else h.year - 1


def finde_blatt():
    if os.environ.get('BLATT_JS'):
        return os.environ['BLATT_JS']
    nebenan = HIER.parent.parent / 'vibe-learning-skills/html-arbeitsblatt/scripts/blatt.js'
    if nebenan.exists():                    # Repo neben diesem: immer der neueste Stand, die Kopie von claude.ai kann älter sein
        return str(nebenan)
    treffer = glob.glob(str(Path.home() / '.claude/plugins/**/html-arbeitsblatt/scripts/blatt.js'), recursive=True)
    if not treffer:
        sys.exit('blatt.js nicht gefunden. Pfad in der Umgebungsvariablen BLATT_JS angeben.')
    return max(treffer, key=os.path.getmtime)


# Überschrift aller Übungen. In den Quellen steht noch die kurze Fassung „auf einem Block“, geändert wird nur hier.
UEBUNGEN = 'Übungen: Bearbeite sie auf einem Blockblatt oder im Heft'


def fest(text):
    """Festes Leerzeichen vor € und bei Zahlen vor %, in „Z 1.5.1“, Überschrift der Übungen."""
    text = re.sub(r'^### Übungen: Bearbeite sie auf einem Block$', '### ' + UEBUNGEN, text, flags=re.M)
    text = re.sub(r'\bZ (?=\d{1,2}\.\d{1,2}\.\d{1,2}(?![\d,]))', 'Z\u00a0', text)
    return re.sub(r'(?<=\d) %', '\u00a0%', text.replace(' €', '\u00a0€'))


def lies(p, gj):
    if not p.exists():
        return ''
    return fest(re.sub(r'\{\{GJ\s*([+-]\s*\d+)?\s*\}\}', lambda m: str(gj + int((m[1] or '0').replace(' ', ''))), p.read_text(encoding='utf-8'))).strip()


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--lb', type=int, required=True, help='Nummer des Lernbereichs')
    a.add_argument('--ohne-vorspann', action='store_true')
    a.add_argument('--gj', type=int, default=standard_gj())
    a.add_argument('--nur', default='')
    a.add_argument('--ohne', default='')
    a.add_argument('--lehrkraft', action='store_true')
    a.add_argument('--pruefung', action='store_true')
    a.add_argument('--deckblatt', choices=['farbe', 'sw', 'ohne'], default='farbe')
    a.add_argument('--ohne-erinnert', action='store_true')
    a.add_argument('--zf-im-heft', action='store_true')
    a.add_argument('--ohne-qr', action='store_true')
    a.add_argument('--vorschau', action='store_true')
    a.add_argument('--z', nargs='?', const='alle', default='')
    a.add_argument('-o', default='')
    o = a.parse_args()
    lb = HEFTE / f'LB {o.lb:02d}' / 'Heft'
    if not (lb / 'bereiche.json').exists():
        sys.exit(f'{lb}/bereiche.json fehlt. Aufbau: siehe oben in dieser Datei.')
    name = f'LB {o.lb:02d}'
    daten = json.loads(lies(lb / 'bereiche.json', o.gj))
    bereiche, eigene = daten['bereiche'], bool(daten.get('merkblaetter')) and not o.zf_im_heft
    alle = {x['id']: x for b in bereiche for x in b['abschnitte']}
    for x in alle.values():
        soll, ist = f"## {x['nr']} {x['titel']}", lies(lb / x['id'] / 'erarbeitung.md', o.gj).split('\n')[0]
        if ist and ist != soll:
            sys.exit(f"Überschrift verschieden:\n  bereiche.json  {soll}\n  {x['id']}  {ist}")
    for d in lb.glob('*/erarbeitung.md'):
        if d.parent.name not in alle:
            print(f'Hinweis: {d.parent.name} steht nicht in bereiche.json und fehlt deshalb.')
    nur, ohne = [set(x for x in s.split(',') if x) for s in (o.nur, o.ohne)]
    if nur - set(alle) or ohne - {'erarbeitung', 'uebungen', 'zusammenfassung'}:
        sys.exit(f'Unbekannt: {nur - set(alle) or ohne}')

    # Mitgedruckt wird, was gewählt ist und schon Bausteine hat
    wahlfrei = {x['id'] for b in bereiche if b.get('optional') for x in b['abschnitte']}
    dabei = {i for i in alle if (i in nur if nur else o.pruefung or i not in wahlfrei) and any((lb / i / f'{t}.md').exists() for t in {'erarbeitung', 'uebungen'} - ohne)}
    heft, hilfen, loesungen, merkblaetter = [], [], [], []
    luecke = False
    for bereich in bereiche:
        teile = []
        for x in bereich['abschnitte']:
            ident = x['id']
            if ident not in dabei:
                continue
            fehlt = set(x.get('voraussetzungen', [])) & set(alle) - dabei
            if fehlt:
                luecke = True
                print(f"Hinweis: {ident} setzt {', '.join(sorted(fehlt))} voraus.")
            ap = x.get('ap', []) + [m['ap'] for m in x.get('ap_mit', []) if set(m['braucht']) <= dabei]
            d = lb / ident
            for art, lsg in (('erarbeitung', 'hilfen-loesungen'), ('uebungen', 'uebungen-hilfen-loesungen')):
                text = '' if art in ohne else lies(d / f'{art}.md', o.gj)
                if not text:
                    continue
                # „## 1.5 Titel“ → Nummer als Marke
                teile.append(re.sub(r'^(## )(\d+\.\d+) ', r'\1<span class="nr">\2</span> ', text, flags=re.M))
                l = lies(d / f'{lsg}.md', o.gj)
                if l:
                    h, _, s = l.partition('# Lösungen')
                    hilfen.append(h.replace('# Hilfen', '').strip())
                    loesungen.append(s.strip())
            if ap:
                teile.append(f'<div class="ap">Jetzt lösbar: <b>{", ".join(a.replace(" ", "&nbsp;") for a in sorted(ap))}</b></div>')
        if teile:
            z = '' if 'zusammenfassung' in ohne else lies(lb / f'zusammenfassung-{bereich["name"]}.md', o.gj)
            if eigene and z:
                merkblaetter.append(z)
                z = ''
            heft += [lies(lb / f'bereich-{bereich["name"]}.md', o.gj), *teile, z]
    if not heft:
        sys.exit('Keine Bausteine gefunden.')
    # Beginnt die Auswahl nicht mit Abschnitt 1, sagt der Kopf, dass nichts fehlt
    erste = re.search(r'^## <span class="nr">([\d.]+)', '\n'.join(heft), flags=re.M)
    start = f'Dieses Heft beginnt mit Abschnitt {erste[1]}. {"" if luecke else "Es fehlt nichts. "}' if erste and not erste[1].endswith('.1') else ''
    beispiel = f'{erste[1]}.2' if erste else '1.5.2'
    if not o.ohne_vorspann:
        titel, _, rest = heft[0].partition('\n')
        vorspann = lies(HIER / 'vorspann.md', o.gj).replace('{{START}}', start).replace('{{BEISPIEL}}', beispiel).replace(
            '{{QR}}', '' if o.ohne_qr else ' Oder scanne den **QR-Code** neben der Aufgabe.')
        if daten.get('bereich_im_vorspann'):
            vorspann, rest = bereich_in_vorspann(vorspann, rest)
        erinnert = '' if o.ohne_erinnert else lies(HIER / 'kurz-erinnert.md', o.gj)
        heft[0] = '\n\n'.join(x for x in (titel, vorspann, erinnert, rest.strip()) if x)
    heft, hilfen, loesungen = ['\n\n'.join(x for x in t if x) for t in (heft, hilfen, loesungen)]
    fehler = pruefen(heft, hilfen, loesungen)              # mit allen Z-Aufgaben, auch wenn sie nicht gewählt sind
    z = True if o.z == 'alle' else {zwischen.kompakt(x) for x in o.z.split(',') if x}
    gibt = {x['k'] for x in zwischen.liste(heft, '')}
    if z is not True and z - gibt:
        sys.exit(f'Diese Z-Aufgaben gibt es hier nicht: {sorted(z - gibt)}. Vorhanden: {sorted(gibt)}')
    heft, hilfen, loesungen = [zwischen.anwenden(t + '\n', z).strip() for t in (heft, hilfen, loesungen)]
    if gibt and z is not True:
        print(f'{len(z)} von {len(gibt)} Z-Aufgaben gewählt.')
        fehler += pruefen(heft, hilfen, loesungen)
    fehler += verweise(heft, loesungen + hilfen)
    if not o.ohne_qr:                       # nicht bei Prüfungen, sonst liegt die Lösung daneben
        teile = re.split(r'(?=^# Prüfung zu Lernbereich)', heft, maxsplit=1, flags=re.M)
        heft = qr.hilfe(qr.einsetzen(teile[0], o.gj), o.gj) + ''.join(teile[1:])
    heft = zwischen.fuer_blatt(qr.hilfe(heft))   # ohne QR-Codes: Knopf ohne Link

    vor = f'---\nfach: BwR 9 II · Lernbereich {o.lb}\nkopf: nein\nnummern: nein\nfuss: BwR 9 II, LB {o.lb}, %s · {'' if o.lb in einstellungen.FREI else 'Beta · '}{FUSS}\n---\n\n'
    dateien = {f'{name} Heft': (vor % 'Heft' + heft, 'schueler'),
               f'{name} Hilfen und Lösungen': (vor % 'Hilfen und Lösungen' + ('# Hilfen\n\n' + zusammenhalten(hilfen) + '\n\n' if hilfen else '') + '# Lösungen {neue-seite}\n\n' + zusammenhalten(loesungen), 'loesung')}
    if merkblaetter:
        dateien[f'{name} Merkblätter'] = (vor % 'Merkblätter' + zwischen.anwenden('\n\n'.join(merkblaetter) + '\n', z), 'schueler')
    if o.lehrkraft:
        dateien[f'{name} Heft ausgefüllt'] = (vor % 'Heft ausgefüllt' + heft, 'loesung')
    # Kein Deckblatt auf einzelnen Prüfungen, Lösungen und Merkblättern
    deck = '' if o.deckblatt == 'ohne' or dabei <= wahlfrei else deckblatt.fertig(o.lb, daten['titel'], o.deckblatt)
    if not deck and o.deckblatt != 'ohne' and not dabei <= wahlfrei:
        print(f'Ohne Deckblatt: Für Lernbereich {o.lb} ist noch keins freigegeben (DECKBLATT in einstellungen.py).')
    aus = Path(o.o).resolve() if o.o else lb / 'Ausgabe' / ('Z' if o.z else '')
    aus.mkdir(parents=True, exist_ok=True)
    code = 1 if fehler else 0
    # Die Quelle liegt kurz neben den Bausteinen, damit ../../Ressources/ stimmt
    tmp = Path(tempfile.mkdtemp(prefix='_bau', dir=lb))
    umgebung = {k: v for k, v in os.environ.items() if k != 'DECKBLATT'}
    try:
        if deck:
            (tmp / 'deckblatt.json').write_text(json.dumps({'svg': deck, 'css': deckblatt.schrift_css() + deckblatt.CSS}), encoding='utf-8')
        for datei, (text, fassung) in dateien.items():
            md = tmp / f'{datei}.md'
            md.write_text(text + '\n', encoding='utf-8')
            code |= subprocess.run(['nice', '-n', '19', 'node', '-r', str(HIER / 'umbruch.js'), finde_blatt(), str(md), '--nur', fassung, '--nacheinander',
                                    '--skin', str(HIER / 'heft.css'), '-o', str(aus), *(['--vorschau'] if o.vorschau else [])],
                                   env={**umgebung, 'DECKBLATT': str(tmp / 'deckblatt.json')} if deck and datei.startswith(f'{name} Heft') else umgebung).returncode
            # blatt.js hängt an die Lösungsfassung „_Loesung“ an
            for alt in aus.glob(f'*/{datei}_Loesung*'):
                alt.replace(alt.with_name(alt.name.replace('_Loesung', '', 1)))
    finally:
        shutil.rmtree(tmp)
    if merkblaetter:
        seiten = len(re.findall(r'<div class="page[ "]', (aus / f'html/{name} Merkblätter.html').read_text(encoding='utf-8')))
        if seiten != len(merkblaetter):
            code = 1
            print(f'Merkblätter: {seiten} Seiten für {len(merkblaetter)} Zusammenfassungen, jede soll genau eine Seite füllen.')
    sys.exit(code)


def bereich_in_vorspann(vorspann, rest):
    """Hängt die Punkte aus „Für diesen Bereich“ an die Liste in „So arbeitest du“ an."""
    m = re.search(r'^> \[!FÜR DIESEN BEREICH[^\]]*\].*\n((?:>.*(?:\n|$))+)', rest, flags=re.M)
    return (f'{vorspann.rstrip()}\n{m[1].rstrip()}', rest[:m.start()] + rest[m.end():]) if m else (vorspann, rest)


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
    """Nummern so, wie sie gedruckt werden: nr=… des Kastens und die Ziffer der Aufgabe, bei Z-Aufgaben Z1.5.1."""
    out = []
    for m in re.finditer(r'^> \[!AUFGABEN\|([^\]]*)\].*\n((?:>.*\n?)*)', md, flags=re.M):
        p = re.search(r'nr=([\d.]+)', m[1])
        if not p:
            sys.exit('Aufgabenkasten ohne nr=…: ' + m[0][:80])
        alle = zwischen.punkte(f'|nr={p[1]}', m[2])[1]
        z = [int(n) for n, _, _ in alle if not n.startswith('Z')]
        if z and z != list(range(z[0], z[0] + len(z))):
            sys.exit(f'Nummern in einem Kasten müssen fortlaufen: {p[1]} {z}')
        out += [(k, '(Hilfe)' in t) for _, k, t in alle]
    return out


def verschluckt(md):
    """Aufgaben, bei denen nach „Lösung:“ eines Schreibfelds noch Inhalt kommt: Der ginge beim Umwandeln verloren."""
    out = []
    for m in re.finditer(r'^> \[!AUFGABEN\|([^\]]*)\].*\n((?:>.*\n?)*)', md, flags=re.M):
        for _, n, t in zwischen.punkte('|' + m[1], m[2])[1]:
            if re.search(r'\[\[(?:karo|linien) [\d.]+\]\]\s*\n(?:>\s*\n)*>\s*Lösung:.*\n(?:>\s*\n)+>\s*(?!Lösung:)\S', t):
                out.append(n)
    return out


def verweise(heft, texte):
    """Verweise auf Z-Aufgaben, die nicht gewählt sind"""
    da = {k for k, _ in aufgabennummern(heft + '\n')}
    weg = {zwischen.kompakt(n) for n in re.findall(r'\bZ[ \u00a0]\d{1,2}(?:\.\d{1,2}){2,3}(?![\d,])', heft + texte)} - da
    if weg:
        print(f'Verweis auf nicht gewählte Z-Aufgaben: {sorted(weg)}')
    return sorted(weg)


def pruefen(heft, hilfen, loesungen):
    nr = aufgabennummern(heft + '\n')
    alle = [n for n, _ in nr]
    f = [f'{n} doppelt' for n in set(alle) if alle.count(n) > 1]
    H, L = [[zwischen.kompakt(n) for n in re.findall(rf'^### {art} ({zwischen.NUMMER})', t, flags=re.M)] for art, t in (('Hilfe', hilfen), ('Lösung', loesungen))]
    f += zwischen.fehler(heft, hilfen + '\n' + loesungen)
    f += [f'Lösung {n} fehlt' for n in alle if n not in L] + [f'Lösung {n} ohne Aufgabe' for n in L if n not in alle]
    f += [f'Text nach dem Schreibfeld in {n} geht verloren (mittleres Feld als <div class="karo"> bzw. "ab" schreiben)' for n in verschluckt(zwischen.anwenden(heft + '\n', True))]
    f += [f'Hilfe {n} fehlt' for n, h in nr if h and n not in H] + [f'Hilfe {n} ohne „(Hilfe)“ im Heft' for n in H if (n, True) not in nr]
    print(f'{len(alle)} Aufgaben, {len(H)} Hilfen, {len(L)} Lösungen' + (': ' + '; '.join(f) if f else ', Verweise stimmen'), flush=True)
    return f


if __name__ == '__main__':
    main()
