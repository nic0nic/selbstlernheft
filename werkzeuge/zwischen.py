# SPDX-License-Identifier: GPL-3.0-or-later
"""Z-Aufgaben (Zwischenaufgaben): zuwählbare Aufgaben und Teilaufgaben, die ohne Auswahl spurlos fehlen.

Schreibweise in erarbeitung.md und uebungen.md, in einem [!AUFGABEN|nr=1.5]:
  > Z1. Text …                       ganze Aufgabe Z 1.5.1, steht hinter 1.5.1 (Z0. vor der ersten)
  > <div class="bz"><b>z0)</b> …     Teilaufgabe vor a), z1) nach a), z2) nach b); auch **z0)**. Dazu gehört alles bis zur
                                     nächsten Teilaufgabe oder bis zu einer Zeile [[/z]], also auch das Schreibfeld
  **z1)** Text\\                      Punkt einer Liste A, B, C (Zeilen mit \\ am Ende), nach dem ersten normalen Punkt
  - **z1)** Text                     dasselbe als Aufzählung
  <p><b>z1)</b> …</p>                dasselbe in <div class="vorg">
  | z1) | … |                        dasselbe als Tabellenzeile, auch | **z1)** Text | … |
  [[ohne Z1.5.1: Text]]              Text, der nur dasteht, wenn diese Z-Aufgabe (oder 1.5.2z0) nicht gewählt ist
Zwei an derselben Stelle: Z1. und Z1.2., z1) und z1.2), dann .3 usw. Die erste behält so ihre Nummer.
In den Lösungsdateien: „### Hilfe Z 1.5.1 …“, „### Lösung Z 1.5.1 …“ und dieselben Zeichen z0), z1) im Text.

Kennung einer Z-Aufgabe: Z1.5.1, einer Teilaufgabe oder eines Punkts: 1.5.2z0. Gleiche Kennung = zusammen gewählt.

  anwenden(md, wahl)          nur die gewählten Z-Teile bleiben (wahl: Menge von Kennungen, True = alle, leer = keine)
  anwenden(md, True, True)    alle bleiben und sind für den Browser markiert (.zwt, .zwz, .zwo; auswahl.html nimmt sie heraus)
  fuer_blatt(md)              letzter Schritt vor blatt.js, das nur fortlaufende Nummern kennt (dazu z-nummern.js)
  liste(md, loesungen)        [{'k': Kennung, 'n': Nummer, 't': Titel}]
"""
import re

KASTEN = re.compile(r'^(> \[!AUFGABEN\|[^\]]*\])(.*)\n((?:>.*(?:\n|$))*)', re.M)
PUNKT = r'(?:Z\d+(?:\.\d+)?|\d+)'                       # „3“, „Z1“, „Z1.2“ vor dem Punkt einer Aufgabe
NUMMER = r'(?:Z[ \u00a0]?)?\d+(?:\.\d+)+'               # „1.5.3“, „Z 1.5.1“ in Überschriften und Verweisen
ZT = r'z\d+(?:\.\d+)?'
FETT = r'(?:\*\*|<b>)'
# Beginn einer Teilaufgabe oder eines Punkts, Gruppe 1 nur bei Z
BEGINN = re.compile(rf'^[>\s]*(?:<div class="bz">)?{FETT}(?:({ZT})\)|[a-y]\)|[A-Z](?=[):,*<]))')
ZEILE = re.compile(rf'^([>\s]*(?:\||-|\d+\.)\s*)(?={FETT}?({ZT})\))')
PSATZ = re.compile(rf'<p>(?=<b>({ZT})\)</b>)(.*?)</p>')
FELD = re.compile(r'^(\s*)\[\[(karo|linien)\s+(\d+(?:[.,]\d+)?)\]\]\s*$', re.I)
OHNE = re.compile(rf'( ?)\[\[ohne ({NUMMER}(?:{ZT})?): *(.*?)\]\]')
ENDE = re.compile(r'^[>\s]*\[\[/z\]\]\s*$')


def kompakt(nr):
    return re.sub(r'[ \u00a0]', '', nr)


def lang(nr):
    """Wie es gedruckt wird: Z1.5.1 → Z 1.5.1 (festes Leerzeichen)"""
    return re.sub(r'^Z', 'Z\u00a0', kompakt(nr))


def voll(prefix, punkt):
    return f'Z{prefix}.{punkt[1:]}' if punkt.startswith('Z') else f'{prefix}.{punkt}'


def punkte(kopf, inhalt):
    """Aufgaben eines Kastens: (Text davor, [(„Z1“, Kennung, Text ohne Nummer)])"""
    p = re.search(r'\bnr=([\d.]+)', kopf)
    t = re.split(rf'^> ({PUNKT})\. ', inhalt, flags=re.M)
    return t[0], [(n, voll(p[1], n) if p else n, x) for n, x in zip(t[1::2], t[2::2])]


def felder(zeilen):
    """[[karo 3]] mitten in einer Aufgabe wird ein festes Feld, blatt.js setzt sonst nur das letzte und ans Ende."""
    out, i = [], 0
    while i < len(zeilen):
        m = FELD.match(zeilen[i])
        i += 1
        if not m:
            out.append(zeilen[i - 1])
            continue
        n = float(m[3].replace(',', '.'))
        art, h = ('karo', round(n) * 5) if m[2].lower() == 'karo' else ('ab', n * 7.5)
        j = i
        while j < len(zeilen) and not zeilen[j].strip():
            j += 1
        loesung = []
        if j < len(zeilen) and re.match(r'\s*Lösung\s*:', zeilen[j]):
            loesung = [re.sub(r'Lösung\s*:\s*', '', zeilen[j], count=1)]
            i = j + 1
            while i < len(zeilen) and zeilen[i].strip():
                loesung.append(zeilen[i])
                i += 1
        auf = f'{m[1]}<div class="{art}" data-n="{n:g}" style="height:{h:g}mm;--h:{h:g}mm"><div class="at">'
        out += ['', auf, '', *loesung, '', m[1] + '</div></div>', ''] if loesung else ['', auf + '</div></div>', '']
    return out


def verbunden(zeilen, i):
    """Zeile einer Liste mit \\ am Zeilenende?"""
    return zeilen[i].rstrip().endswith('\\') or (i > 0 and zeilen[i - 1].rstrip().endswith('\\'))


def bis(zeilen, i):
    """Erste Zeile nach i, die nicht mehr zum Z-Teil in Zeile i gehört: nächste Teilaufgabe oder [[/z]]. Hat die Aufgabe
    Teilaufgaben mit Kleinbuchstaben, dürfen im Z-Teil Punkte A, B, C stehen."""
    klein = any(re.match(rf'^[>\s]*(?:<div class="bz">)?{FETT}[a-y]\)', z) for z in zeilen)
    for j in range(i + 1, len(zeilen)):
        m = BEGINN.match(zeilen[j])
        if ENDE.match(zeilen[j]) or (m and not (m[1] and verbunden(zeilen, j)) and not (klein and not m[1] and not m[0].endswith(')'))):
            return j
    return len(zeilen)


def markieren(zeilen, k):
    """Z-Teil für den Browser: Text in <div class="zwt">, Kästen bekommen die Klassen zwt und zk-<Kennung>"""
    out, lauf = [], []
    ein = re.match(r'\s*', next(z for z in zeilen if z.strip()))[0]

    def leeren():
        if any(z.strip() for z in lauf):
            out.extend(['', f'{ein}<div class="zwt" data-z="{k}">', '', *lauf, '', f'{ein}</div>', ''])
        lauf.clear()
    for z in zeilen:
        if not z.startswith('>'):
            lauf.append(z)
            continue
        leeren()
        if z.startswith('> [!'):
            z = re.sub(r'(\|klasse=[^|\]]*)', rf'\1 zwt zk-{k}', z, count=1) if '|klasse=' in z else z.replace(']', f'|klasse=zwt zk-{k}]', 1)
        out.append(z)
    leeren()
    return out


def teile(zeilen, nr, wahl, marken):
    """Z-Teilaufgaben und Z-Punkte einer Aufgabe, Hilfe oder Lösung"""
    gewaehlt = lambda t: wahl is True or f'{nr}{t}' in (wahl or ())
    out, fest, i = [], 0, 0
    while i < len(zeilen):
        z = zeilen[i]
        i += 1
        if ENDE.match(z):
            continue
        z = PSATZ.sub(lambda m: '' if not gewaehlt(m[1]) else f'<p><i class="zwz" data-z="{nr}{m[1]}"></i>{m[2]}</p>' if marken else m[0], z)
        m = ZEILE.match(z)
        if m:                                               # Tabellenzeile oder Aufzählungspunkt
            if gewaehlt(m[2]):
                out.append(m[1] + (f'<i class="zwz" data-z="{nr}{m[2]}"></i>' if marken else '') + z[m.end():])
            continue
        m = BEGINN.match(z)
        if not m or not m[1]:
            out.append(z)
            continue
        weiter = z.rstrip().endswith('\\')
        if verbunden(zeilen, i - 1):                        # Punkt einer Liste mit \ am Zeilenende
            if not gewaehlt(m[1]):
                if not weiter and out:
                    out[-1] = re.sub(r'\\\s*$', '', out[-1])
            elif marken:
                v = re.match(r'[>\s]*', z)[0]
                out.append(f'{v}<span class="zwt" data-z="{nr}{m[1]}">{z[len(v):].rstrip().rstrip(chr(92))}</span>' + ('\\' if weiter else ''))
            else:
                out.append(z)
            continue
        ende = bis(zeilen, i - 1)
        teil, i = [z, *zeilen[i:ende]], ende
        if gewaehlt(m[1]):
            out += markieren(teil, nr + m[1]) if marken else teil
            fest = len(out)
        elif ende == len(zeilen):                           # Leerzeilen am Ende der Aufgabe behalten
            out += [''] * (len(teil) - len('\n'.join(teil).rstrip().split('\n')))
    return felder(out[:fest]) + out[fest:]


def anwenden(md, wahl, marken=False):
    def kasten(m):
        davor, alle = punkte(m[1], m[3])
        out = [davor]
        for n, k, t in alle:
            if n.startswith('Z') and wahl is not True and k not in (wahl or ()):
                continue
            if not re.search(ZT + r'\)|\[\[/z\]\]', t):
                out.append(f'> {n}. {t}')
                continue
            erste, *rest = t.split('\n')
            rest = [re.sub(r'^> ?', '', z) for z in rest]
            schluss = len(rest) and rest[-1] == ''          # Zeilenende des Kastens
            rest = teile(rest[:-1] if schluss else rest, k, wahl, marken)
            out.append('\n'.join([f'> {n}. {erste}', *(('> ' + z).rstrip() for z in rest)]) + ('\n' if schluss else ''))
        return f'{m[1]}{m[2]}\n{"".join(out)}' if len(out) > 1 or not alle else ''

    def abschnitt(m):
        art, nr, titel, text = m.groups()
        k = kompakt(nr)
        if k.startswith('Z') and wahl is not True and k not in (wahl or ()):
            return ''
        if not re.search(ZT + r'\)', text):
            return m[0]
        neu = '\n'.join(teile(text.split('\n'), k, wahl, marken))
        return f'### {art} {nr}{titel}\n{neu}' if neu.strip() else ''

    md = KASTEN.sub(kasten, md)
    md = re.sub(rf'^### (Hilfe|Lösung) ({NUMMER})(.*)\n((?:(?!^#{{1,3}} ).*(?:\n|$))*?)(?=^#{{1,3}} |\Z)', abschnitt, md, flags=re.M)
    if marken:
        return OHNE.sub(lambda m: f'<span class="zwo" data-z="{kompakt(m[2])}">{m[1]}{m[3]}</span>', md)
    return OHNE.sub(lambda m: '' if wahl is True or kompakt(m[2]) in (wahl or ()) else m[1] + m[3], md)


def fuer_blatt(md):
    """Kästen mit Z-Aufgaben: fortlaufende Ziffern, die richtige Nummer als Marke dahinter (z-nummern.js setzt sie ein)"""
    def kasten(m):
        davor, alle = punkte(m[1], m[3])
        if not any(n.startswith('Z') for n, _, _ in alle):
            return m[0]
        return f'{m[1]}{m[2]}\n{davor}' + ''.join(f'> {i}. <i class="znr">{lang(k)}</i> {t}' for i, (_, k, t) in enumerate(alle, 1))
    return KASTEN.sub(kasten, md)


def klar(s):
    s = re.sub(r'\*\*\(Hilfe\)\*\*|\[\[ohne.*?\]\]|<[^>]*>|[*`\\]|\[\[|\]\]', ' ', re.sub(r'\|[\d.]+mm(!important)?\]\]', ']]', s))
    return re.sub(r'\s+', ' ', s.replace('|', ' ')).strip()


def liste(md, loesungen):
    """Alle Z-Aufgaben und Z-Teile einer Quelle für die HTML-Auswahl"""
    titel = {kompakt(n): klar(t) for n, t in re.findall(rf'^### Lösung ({NUMMER}) *(.*)', loesungen, flags=re.M)}
    out = {}
    for m in KASTEN.finditer(md):
        for n, k, t in punkte(m[1], m[3])[1]:
            if n.startswith('Z'):
                out[k] = {'k': k, 'n': lang(k), 't': titel.get(k) or klar(t)[:70]}
            for x in re.finditer(rf'(?:{FETT}|\|\s*)({ZT})\)(.*?)(?=</p>|$)', t, flags=re.M):
                s = klar(x[2])
                out.setdefault(k + x[1], {'k': k + x[1], 'n': f'{lang(k)} {x[1]})', 't': s if len(s) <= 70 else s[:70].rsplit(' ', 1)[0] + ' …'})
    return list(out.values())


def fehler(md, loesungen=''):
    """Schreibfehler und falsche Stellen"""
    out, davor = [], {}
    for m in KASTEN.finditer(md):
        prefix, alle = re.search(r'\bnr=([\d.]+)', m[1]), punkte(m[1], m[3])[1]
        if not prefix:
            continue
        for i, (n, k, t) in enumerate(alle):
            if n.startswith('Z'):
                soll, vor = int(re.match(r'Z(\d+)', n)[1]), davor.get(prefix[1])
                nach = next((int(x) for x, _, _ in alle[i + 1:] if not x.startswith('Z')), None)
                if (vor is not None and vor != soll) or (nach is not None and nach != soll + 1):
                    out.append(f'{lang(k)} steht nicht hinter Aufgabe {prefix[1]}.{soll}')
            else:
                davor[prefix[1]] = int(n)
            out += stellen(t.split('\n'), k)
            if re.search(ZT + r'\)', t) and t.count('(Hilfe)') > 1:
                out.append(f'{lang(k)}: „(Hilfe)“ nur einmal je Aufgabe')
    for a in re.split(r'^(?=### )', loesungen, flags=re.M):
        m = re.match(rf'### (?:Hilfe|Lösung) ({NUMMER})', a)
        if m:
            out += stellen(a.split('\n'), kompakt(m[1]), False)
    gibt = {x['k'] for x in liste(md, '')}
    nummern = {k for m in KASTEN.finditer(md) for _, k, _ in punkte(m[1], m[3])[1]}
    for a in re.split(r'^(?=### )', loesungen, flags=re.M):   # Z-Teile der Lösungen müssen in der Aufgabe stehen
        m = re.match(rf'### (?:Hilfe|Lösung) ({NUMMER})', a)
        if m and kompakt(m[1]) in nummern:
            out += [f'{m[0][4:]}: {t}) gibt es in der Aufgabe nicht' for t in sorted(set(re.findall(rf'(?:{FETT}|\|\s*)({ZT})\)', a))) if kompakt(m[1]) + t not in gibt]
    out += [f'[[ohne {k}: …]] nennt eine Z-Aufgabe, die es nicht gibt' for k in sorted({kompakt(m[2]) for m in OHNE.finditer(md + loesungen)}) if k not in gibt]
    return out


def stellen(zeilen, k, reihenfolge=True):
    # reihenfolge: nur in Aufgaben prüfbar, in Lösungen fehlt der Buchstabe manchmal (Tabelle „a) …“)
    out, klein, gross, punkt = [], None, 0, 0               # letzter normaler Buchstabe als Zahl
    zeilen = [re.sub(r'^> ?', '', z) for z in zeilen]
    if re.search(rf'{FETT}{ZT}\)', zeilen[0]):
        out.append(f'{lang(k)}: Die Z-Teilaufgabe braucht eine eigene Zeile')
    for i, z in enumerate(zeilen):
        m = BEGINN.match(z)
        if not (i and zeilen[i - 1].rstrip().endswith('\\')):
            punkt = 0                                       # neue Liste
        if not m:
            continue
        if not m[1]:
            b = re.search(r'(?:\*\*|<b>)(.)', z)[1]
            punkt = ord(b.lower()) - 96
            klein, gross = (punkt, gross) if b.islower() else (klein, punkt)
            continue
        soll, liste_ = int(re.match(r'z(\d+)', m[1])[1]), verbunden(zeilen, i)
        ist = punkt if liste_ else gross if klein is None else klein
        if reihenfolge and soll != ist:
            out.append(f'{lang(k)}: {m[1]}) steht nach {ist} normalen Teilaufgaben oder Punkten')
        elif not liste_ and any(re.search(r'(?:\*\*|<b>|\|\s*)[a-y]\) ', y) for y in zeilen[i + 1:bis(zeilen, i)]):
            out.append(f'{lang(k)}: {m[1]}) reicht bis in eine andere Teilaufgabe, Zeile [[/z]] davor setzen')
    return out
