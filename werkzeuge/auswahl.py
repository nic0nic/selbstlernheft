#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Baut „Heft zusammenstellen“: eine HTML-Datei, mit der sich Lehrkräfte offline ein Heft auswählen und drucken.

  python3 auswahl.py        → ausgabe/Heft zusammenstellen BwR 9 II.html

Welche Lernbereiche enthalten sind, steht in einstellungen.py unter AUSWAHL. Quellen sind dieselben wie bei bauen.py
(Markdown und bereiche.json in LB 0N/Heft/, vorspann.md, heft.css, umbruch-regel.js), nichts wird doppelt gepflegt.
Hier wird das Markdown nur in HTML-Stücke umgewandelt. Auswahl, Geschäftsjahr, QR-Codes und Seitenumbruch macht
auswahl.html im Browser, mit derselben Umbruchfunktion wie bauen.py.

Freiwillig in bereiche.json, neben „bereiche“: "lehrplan": ["ID", …], die Reihenfolge nach Lehrplan.
Fehlt sie, gilt die empfohlene Reihenfolge auch als Lehrplan-Reihenfolge.
Merkkästen lassen sich im Browser ans Ende des Abschnitts oder Bereichs verschieben. Braucht eine Aufgabe den Merkkasten,
steht in seiner Kopfzeile braucht= mit den Nummern dieser Aufgaben: > [!MERKE|zusammen|braucht=1.4.3, 1.4.4] Titel
Er bleibt dann bei der Gesamteinstellung stehen. Wer ihn einzeln verschiebt, bekommt eine Warnung. bauen.py ignoriert braucht=.
Ein Bereich mit "optional": true (Prüfung am Ende des Lernbereichs) ist zuerst nicht gewählt und bekommt keine QR-Codes.
Z-Aufgaben (zwischen.py) sind alle enthalten und markiert, der Browser nimmt heraus, was nicht gewählt ist.
"merkblaetter": true: Die Zusammenfassungen des Lernbereichs sind zuerst ein eigener Ausdruck statt im Heft (wie bei bauen.py).
"bereich_im_vorspann": true: „Für diesen Bereich“ steht in „So arbeitest du“, wenn das Heft mit diesem Bereich beginnt.
Deckblätter kommen aus deckblatt.py, in Farbe und Schwarz-Weiß. Der Browser setzt sie nach dem Umbruch vor Seite 1.
Schreibplatz bei Übungen: Die Zahl der Zeilen wird aus dem Umfang der Lösung geschätzt (platz).
"""
import json, re, subprocess, sys
from pathlib import Path

import bauen, deckblatt, einstellungen, qr, zwischen

HIER = Path(__file__).resolve().parent
ZIEL = HIER / 'ausgabe/Heft zusammenstellen BwR 9 II.html'

# Sätze zum Block, die mit „Platz zum Schreiben“ nicht mehr stimmen: [im Heft, Ersatz]
BLOCK = [[bauen.UEBUNGEN, 'Übungen'],
         ['Schreibe direkt auf diese Seiten. Nur die <b>Übungen</b> bearbeitest du auf einem Blockblatt oder in deinem eigenen Heft.', 'Schreibe direkt auf diese Seiten.']]


def lies(p):
    """Wie bauen.lies, aber {{GJ}} bleibt für den Browser stehen."""
    return bauen.fest(p.read_text(encoding='utf-8')).strip() if p.exists() else ''


def mit_jahr(text):
    return re.sub(r'\{\{GJ\s*([+-]\s*\d+)?\s*\}\}', lambda m: str(bauen.standard_gj() + int((m[1] or '0').replace(' ', ''))), text)


def node(*args, eingabe=None):
    r = subprocess.run(['node', str(HIER / 'umwandeln.js'), bauen.finde_blatt(), *args], input=eingabe, capture_output=True, text=True)
    if r.returncode:
        sys.exit('Umwandeln fehlgeschlagen: ' + r.stderr.strip())
    return json.loads(r.stdout)


def huelle():
    """Gestaltung und Umbruchfunktion, dazu die Umbruchregel und die Eingriffe von Hand (data-umbruch="aus")."""
    h = node('huelle', str(HIER / 'heft.css'))
    regel = subprocess.run(['node', '-e', "require(process.argv[1]);const t=UmbruchRegel.einsetzen(require('fs').readFileSync(0,'utf8'));"
                            "if(t===null)process.exit(1);process.stdout.write(t)", str(HIER / 'umbruch-regel.js')],
                           input=h['umbrechen'], capture_output=True, text=True)
    if regel.returncode:
        sys.exit('arbeitsblatt.js hat sich geändert, die Regel aus umbruch-regel.js lässt sich nicht einsetzen.')
    t = regel.stdout
    for alt, neu in (('if (bad && !nurKopf()) {', "if (bad && !nurKopf() && b.dataset.umbruch !== 'aus') {"),
                     ('&& v !== erst();', "&& v !== erst() && v.dataset.umbruch !== 'aus';")):
        if t.count(alt) != 1:
            sys.exit(f'arbeitsblatt.js hat sich geändert, diese Stelle fehlt: {alt}')
        t = t.replace(alt, neu)
    h['umbrechen'] = t
    return h


def platz(md):
    """Schreibzeilen (7,5 mm) für eine Übung, geschätzt aus der Lösung ohne Erklärungen zu Fehlern."""
    md = re.split(r'^\*\*(?:Typische|Warum|Auch richtig|Für Neugierige|Das muss)', md, flags=re.M)[0]
    n = 0
    for z in md.split('\n'):
        z = re.sub(r'^[>\s]+', '', z)
        if z and not re.match(r'```|\[!|\|[-|: ]+\|$|titel:|punkte', z):
            n += 1 if z.startswith('|') or ' | ' in z else -(-len(z) // 85)
    return min(14, max(2, n + 1))


def abschnitte_in(titel):
    """„2.2 … und 2.3 …“ → [2.2, 2.3], „1.1 bis 1.3“ → [1.1, 1.2, 1.3]"""
    out = re.findall(r'\b\d+\.\d+\b', titel)
    for a, b, c in re.findall(r'\b(\d+)\.(\d+) bis \1\.(\d+)\b', titel):
        out += [f'{a}.{n}' for n in range(int(b), int(c) + 1)]
    return sorted(set(out))


def main():
    teile, plaetze, lbs = {}, {}, []          # Schlüssel → {md, ordner, modus, fach}

    def teil(name, md, ordner, modus='s', fach=''):
        if md:
            teile[name] = {'md': zwischen.fuer_blatt(md), 'ordner': str(ordner), 'modus': modus, 'fach': fach}
        return bool(md)

    teil('vorspann', lies(HIER / 'vorspann.md'), HIER)
    teil('erinnert', lies(HIER / 'kurz-erinnert.md'), HIER)
    teil('hilfen', '# Hilfen', HIER, 'l', '{{FACH}}')
    teil('loesungen', '# Lösungen {neue-seite}', HIER, 'l', '{{FACH}}')
    for nr in einstellungen.AUSWAHL:
        lb = bauen.HEFTE / f'LB {nr:02d}' / 'Heft'
        if not (lb / 'bereiche.json').exists():
            sys.exit(f'{lb}/bereiche.json fehlt.')
        daten = json.loads(lies(lb / 'bereiche.json'))
        fach = f'BwR 9 II · Lernbereich {nr}'
        for b in daten['bereiche']:
            kopf = lies(lb / f"bereich-{b['name']}.md") or f"# {b['titel']} {{neue-seite}}"
            b['key'] = f"{nr}/{b['name']}"
            teil(b['key'], kopf, lb / '_', fach=fach)
            b['zf'] = teil(b['key'] + '/zf', zwischen.anwenden(lies(lb / f"zusammenfassung-{b['name']}.md"), True, True), lb / '_', fach=fach)
            for x in b['abschnitte']:
                d = lb / x['id']
                x['teile'], x['z'] = '', []
                for art, datei, lsg in (('e', 'erarbeitung', 'hilfen-loesungen'), ('u', 'uebungen', 'uebungen-hilfen-loesungen')):
                    text = re.sub(r'^(## )(\d+\.\d+) ', r'\1<span class="nr">\2</span> ', lies(d / f'{datei}.md'), flags=re.M)
                    if not teil(f"{x['id']}/{art}", qr.hilfe(zwischen.anwenden(text + '\n', True, True)).strip(), d):
                        continue
                    x['teile'] += art
                    h, _, l = lies(d / f'{lsg}.md').partition('# Lösungen')
                    h, l = h.replace('# Hilfen', '').strip(), l.strip()
                    fehler = bauen.pruefen(text, h, l)
                    x['z'] += [{**z, 'a': art} for z in zwischen.liste(text + '\n', l)]
                    if fehler:
                        print(f"  Hinweis zu {x['id']}, {datei}: {'; '.join(fehler)}")
                    h, l_roh, l = zwischen.anwenden(h + '\n', True, True).strip(), l, zwischen.anwenden(l + '\n', True, True).strip()
                    teil(f"{x['id']}/{art}h", bauen.zusammenhalten(h).strip() if h else '', d, 'l')
                    teil(f"{x['id']}/{art}l", bauen.zusammenhalten(l).strip() if l else '', d, 'l')
                    if art == 'u':
                        for m in re.finditer(rf'^### Lösung ({zwischen.NUMMER}).*\n((?:(?!^### ).*(?:\n|$))*)', l_roh, flags=re.M):
                            plaetze[zwischen.kompakt(m[1])] = platz(m[2])
            b['abschnitte'] = [x for x in b['abschnitte'] if x['teile']]
        daten['bereiche'] = [b for b in daten['bereiche'] if b['abschnitte']]
        ids = [x['id'] for b in daten['bereiche'] for x in b['abschnitte']]
        plan = daten.get('lehrplan', ids)
        if set(ids) - set(plan):
            sys.exit(f'LB {nr}: In „lehrplan“ fehlen {sorted(set(ids) - set(plan))}.')
        daten['lehrplan'] = [i for i in plan if i in ids]
        lbs.append(daten)

    namen = list(teile)
    fertig = dict(zip(namen, node(eingabe=json.dumps([teile[n] for n in namen]))))
    # Gemischte Aufgaben (reihenfolge, zuordnen) mischt arbeitsblatt.js je nach Text, also auch je nach Jahr.
    # Damit die Folge dieselbe ist wie bei bauen.py: mit dem Jahr umwandeln und {{GJ}} danach wieder einsetzen.
    gemischt = [n for n in namen if '{{GJ' in teile[n]['md'] and re.search(r'```(reihenfolge|zuordnen|sortieren)|mischen', teile[n]['md'])]
    for n, neu in zip(gemischt, node(eingabe=json.dumps([{**teile[n], 'md': mit_jahr(teile[n]['md'])} for n in gemischt])) if gemischt else []):
        zurueck = {mit_jahr(t): t for t in re.split(r'(<[^>]*>)', fertig[n]) if '{{GJ' in t}
        neu = ''.join(zurueck.get(t, t) for t in re.split(r'(<[^>]*>)', neu))
        if neu.count('{{GJ') != fertig[n].count('{{GJ'):
            sys.exit(f'{n}: Das Geschäftsjahr lässt sich in einer gemischten Aufgabe nicht eindeutig einsetzen.')
        fertig[n] = neu
    # Kennzeichnung braucht= der Merkkästen: arbeitsblatt.js überliest sie, hier kommt sie an den fertigen Kasten
    nummern = {zwischen.kompakt(x) for t in fertig.values() for x in re.findall(r'<b class="tn(?: z)?">([^<]+)</b>', t)}
    for n in namen:
        koepfe = re.findall(r'^> \[!MERKE([^\]]*)\]', teile[n]['md'], flags=re.M)
        if not any('braucht=' in k for k in koepfe):
            continue
        stuecke = re.split(r'(?=<div class="ueb[ "])', fertig[n])
        if len(koepfe) != len(stuecke) - 1:
            sys.exit(f'{n}: Die Merkkästen lassen sich der Kennzeichnung braucht= nicht zuordnen.')
        for i, k in enumerate(koepfe):
            zu = re.findall(r'Z?\d+(?:\.\d+){2,3}', zwischen.kompakt((re.search(r'braucht=([^|]*)', k) or ['', ''])[1]))
            if set(zu) - nummern:
                sys.exit(f'{n}: braucht= nennt Aufgaben, die es nicht gibt: {sorted(set(zu) - nummern)}')
            if zu:
                stuecke[i + 1] = re.sub('>', f' data-braucht="{" ".join(zu)}">', stuecke[i + 1], count=1)
        fertig[n] = ''.join(stuecke)
    # Merkkästen der Zusammenfassung: zu welchen Abschnitten gehören sie?
    for n in namen:
        if n.endswith('/zf'):
            fertig[n] = re.sub(r'<div class="ueb([^"]*)"([^>]*)>(<div class="uebt">)(.*?)</div>',
                               lambda m: f'<div class="ueb{m[1]}"{m[2]} data-zu="{" ".join(abschnitte_in(m[4]))}">{m[3]}{m[4]}</div>', fertig[n])
    for alt, _ in BLOCK:
        if not any(alt in t for t in fertig.values()):
            print(f'Hinweis: „{alt}“ kommt nirgends mehr vor, BLOCK in auswahl.py anpassen.')
    laengste = max(len(f'{einstellungen.ADRESSE}#{n}-26') for t in fertig.values() for n in re.findall(r'<b class="tn">([\d.]+)</b>', t))
    if laengste > 42:
        sys.exit(f'Adresse mit {laengste} Zeichen passt nicht in den QR-Code (höchstens 42).')

    deck = {l['lernbereich']: {art: deckblatt.fertig(l['lernbereich'], l['titel'], art) for art in ('farbe', 'sw')}
            for l in lbs if l['lernbereich'] in einstellungen.DECKBLATT}
    daten = {'deck': deck, 'deckcss': deckblatt.schrift_css() + deckblatt.CSS, 'lbs': lbs, 'teile': fertig, 'platz': plaetze, 'block': BLOCK, 'adresse': einstellungen.ADRESSE, 'fuss': bauen.FUSS, 'frei': einstellungen.FREI, **huelle()}
    vorlage = (HIER / 'auswahl.html').read_text(encoding='utf-8')
    beta = einstellungen.beta_hinweis()
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(vorlage.replace('%%BETA%%', beta).replace('%%DATEN%%', json.dumps(daten, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')), encoding='utf-8')
    print(f'{ZIEL} ({ZIEL.stat().st_size // 1024} KB)')


if __name__ == '__main__':
    main()
