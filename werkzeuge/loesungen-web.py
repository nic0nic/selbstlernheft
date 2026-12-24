#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Baut die Online-Lösungen (Hilfe und Lösung je Aufgabe) nach ausgabe/heft/bwr9/.

  python3 loesungen-web.py            danach mit nach-vibe-learning.sh übertragen

Quellen sind dieselben wie beim Heft und beim Lösungs-PDF: BWR/9II/LB 0N/Heft/<ID>/ mit erarbeitung.md, uebungen.md
und den Dateien *hilfen-loesungen.md. Online kommen nur die Abschnitte aus einstellungen.ONLINE.
Aus den Aufgabenkästen des Hefts kommen Reihenfolge und Überschriften. Die Überschriften aus den Lösungen erscheinen
erst nach dem Öffnen, weil sie etwas verraten könnten.
Ergebnis: index.html (Vorlage loesungen-web.html, dazu die Übersicht) und je Lernbereich lbN.js, das erst bei Bedarf lädt.
{{GJ}} bleibt stehen und wird im Browser eingesetzt.
"""
import glob, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

import bauen, einstellungen, qr

HIER = Path(__file__).resolve().parent
QUELLE = HIER.parent / 'BWR/9II'
ZIEL = HIER / 'ausgabe/heft/bwr9'


def finde_blatt():
    treffer = [os.environ['BLATT_JS']] if os.environ.get('BLATT_JS') else \
        glob.glob(str(Path.home() / '.claude/plugins/**/html-arbeitsblatt/scripts/blatt.js'), recursive=True)
    if not treffer or not Path(treffer[0]).exists():
        sys.exit('blatt.js nicht gefunden. Pfad in der Umgebungsvariablen BLATT_JS angeben.')
    return max(treffer, key=os.path.getmtime)


def lies(p):
    return bauen.fest(p.read_text(encoding='utf-8')) if p.exists() else ''


def klartext(s):
    return re.sub(r'[`*]', '', s).strip()


def schluessel(nr):
    return [int(x) for x in nr.split('.')]


def umwandeln(teile):
    r = subprocess.run(['node', str(HIER / 'umwandeln.js'), finde_blatt()], input=json.dumps(teile), capture_output=True, text=True)
    if r.returncode:
        sys.exit('Umwandeln fehlgeschlagen: ' + r.stderr.strip())
    return json.loads(r.stdout)


def saeubern(html, bekannt):
    html = re.sub(r' data-b="\d+"', '', html)
    html = re.sub(r'(<span class="a[^"]*") style="min-width:[^"]*"', r'\1', html)
    html = re.sub(r'<div class="allt"><span class="etk">(RECHNUNG|LÖSUNG)</span></div>', '', html)
    html = re.sub(r'(<table class="t">.*?</table>)', r'<div class="breit">\1</div>', html, flags=re.S)
    # Auf dem Handy fehlt der Platz für „€“ hinter jedem Betrag, deshalb steht es einmal beim Kontonamen
    html = re.sub(r'<table class="tk">.*?</table>', lambda m: re.sub(r'(<th colspan="2">.*?)</th>', r'\1 in €</th>', re.sub(r'[ \u00a0]€', '', m[0])), html, flags=re.S)
    html = re.sub(r'<svg\b.*?</svg>', r'<span class="breit bild" tabindex="0">\g<0></span>', html, flags=re.S)
    # „Aufgabe 1.5.2“ wird ein Link, wenn es die Aufgabe gibt
    return re.sub(r'\b((?:Aufgabe|Lösung) )(\d+\.\d+\.\d+)\b',
                  lambda m: f'<a href="#{m[2]}">{m[0]}</a>' if m[2] in bekannt else m[0], html)


def main():
    fehler, lbs, texte = [], [], {}
    for heft in sorted(QUELLE.glob('LB */Heft')):
        lb = int(re.search(r'LB (\d+)', str(heft))[1])
        abschnitte = []
        plan = {x['id']: x for b in json.loads(lies(heft / 'bereiche.json'))['bereiche'] for x in b['abschnitte']} if (heft / 'bereiche.json').exists() else {}
        for d in sorted({p.parent for t in ('erarbeitung', 'uebungen') for p in heft.glob(f'*/{t}.md')}):
            quelle = lies(d / 'erarbeitung.md') + '\n\n' + lies(d / 'uebungen.md')
            if not (d / 'erarbeitung.md').exists() and d.name in plan:      # Prüfung: Überschrift steht nur in bereiche.json
                quelle = f"## {plan[d.name]['nr']} {plan[d.name]['titel']}\n\n{quelle}"
            kap = re.search(r'^## (\d+\.\d+) (.*)', quelle, flags=re.M)
            if not kap:
                sys.exit(f'{d}: Überschrift „## 1.5 Titel“ fehlt.')
            if kap[1] not in einstellungen.ONLINE:
                continue
            bl = [{'titel': klartext(t), 'nr': n} for t, n in qr.bloecke(quelle) if n]
            abschnitte.append({'nr': kap[1], 'titel': klartext(kap[2]), 'bloecke': bl})
            for datei in ('hilfen-loesungen.md', 'uebungen-hilfen-loesungen.md'):
                for m in re.finditer(r'^### (Hilfe|Lösung) ([\d.]+) *(.*)\n((?:(?!^#{1,3} ).*(?:\n|$))*)', lies(d / datei), flags=re.M):
                    if (m[2], m[1]) in texte:
                        fehler.append(f'{m[1]} {m[2]} doppelt')
                    texte[m[2], m[1]] = {'titel': klartext(m[3]), 'md': m[4].strip(), 'ordner': str(d)}
        if abschnitte:
            lbs.append({'nr': lb, 'abschnitte': sorted(abschnitte, key=lambda a: schluessel(a['nr']))})
    alle = [n for l in lbs for a in l['abschnitte'] for b in a['bloecke'] for n in b['nr']]
    if not alle:
        sys.exit(f'Keine Aufgaben gefunden unter {QUELLE}')
    fehler += [f'Aufgabe {n} doppelt' for n in sorted(set(alle)) if alle.count(n) > 1]
    fehler += [f'Lösung {n} fehlt' for n in alle if (n, 'Lösung') not in texte]
    fehler += [f'{art} {n} ohne Aufgabe' for n, art in texte if n not in alle]
    fehler += [f'Aufgabe {n} steht im falschen Abschnitt oder Lernbereich' for l in lbs for a in l['abschnitte'] for b in a['bloecke']
               for n in b['nr'] if not n.startswith(a['nr'] + '.') or not n.startswith(f"{l['nr']}.")]
    if fehler:
        sys.exit('Nicht gebaut: ' + '; '.join(fehler))

    for t, html in zip(texte.values(), umwandeln([{'md': t['md'], 'ordner': t['ordner']} for t in texte.values()])):
        t['html'] = saeubern(html, set(alle))

    shutil.rmtree(ZIEL, ignore_errors=True)
    ZIEL.mkdir(parents=True)
    for l in lbs:
        daten = {}
        for (n, art), t in texte.items():
            if n.startswith(f"{l['nr']}."):
                daten.setdefault(n, {})['h' if art == 'Hilfe' else 'l'] = [t['titel'], t['html']]
        js = f"HEFT.laden({l['nr']},{json.dumps(daten, ensure_ascii=False, separators=(',', ':'))});\n"
        (ZIEL / f"lb{l['nr']}.js").write_text(js, encoding='utf-8')
        l['stand'] = hashlib.sha256(js.encode()).hexdigest()[:8]      # neue Fassung statt der im Browser gemerkten laden
    vorlage = (HIER / 'loesungen-web.html').read_text(encoding='utf-8')
    json_lbs = json.dumps(lbs, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    beta = '<p class="beta">Beta: Nummern und Inhalte können sich noch ändern.</p>' if einstellungen.BETA else ''
    (ZIEL / 'index.html').write_text(vorlage.replace('%%BETA%%', beta).replace('%%LBS%%', json_lbs), encoding='utf-8')
    print(f"{len(alle)} Aufgaben, {sum(a == 'Hilfe' for _, a in texte)} Hilfen → {ZIEL}")


if __name__ == '__main__':
    main()
