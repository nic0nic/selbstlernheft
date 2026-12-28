#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Zeichnet die Deckblätter der Selbstlernhefte als SVG, A4, in Farbe und in Schwarz-Weiß.

  python3 deckblatt.py                alle SVG nach ausgabe/deckblatt/, zum Ansehen
  fertig(lb, titel, 'farbe'|'sw')     ein freigegebenes Deckblatt für bauen.py und auswahl.py, sonst ''

Welche Deckblätter in die Hefte kommen, steht in einstellungen.py unter DECKBLATT. Klasse 10 ist angelegt, aber noch
nicht freigegeben.

Alle Maße in Millimetern. Jedes Motiv ist einmal beschrieben. Jede Form bekommt zwei Füllungen: eine Farbe und
eine Schraffur. Schraffuren sind echte Linien, keine Raster, damit der Kopierer sie sauber abbildet.
"""
import base64, html, math, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
UNTEN = 256                                  # Bildfeld, darunter Name, Klasse und Lizenz
OBEN = {1: 84, 2: 96, 3: 108}                # Das Bildfeld beginnt je nach Zahl der Titelzeilen
RAND = 12                                    # Schwarz-Weiß: Rand, den jeder Drucker schafft

# Farben der Reihe
PFLAUME, TINTE, HELL, WEISS = '#35204a', '#2b1833', '#f8eff4', '#f7e6e8'
NACHT, ROSE, LACHS, SALBEI, WEIN = '#1f3d66', '#ebb4bb', '#f1ab90', '#b3cfb8', '#a63a4c'
TANNE, GRUEN, FLIEDER, VEILCHEN, LILA = '#1d4a45', '#5f957f', '#c9b9ea', '#9a86cf', '#6d4f9f'
EIS, HIMMEL, BLAU, STAHL = '#c9dcec', '#a3c3df', '#5d86b3', '#3b699b'


def n(x):
    return f'{x:.2f}'.rstrip('0').rstrip('.')


# ---------- Formen: (Pfad, Begrenzung x0 y0 x1 y1) ----------
def rechteck(x, y, b, h):
    return f'M{n(x)} {n(y)}h{n(b)}v{n(h)}h{n(-b)}z', (x, y, x + b, y + h)


def vieleck(*p):
    return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in p) + 'z', (min(x for x, _ in p), min(y for _, y in p), max(x for x, _ in p), max(y for _, y in p))


def raute(x, y, r):
    return vieleck((x, y - r), (x + r, y), (x, y + r), (x - r, y))


def kreis(x, y, r):
    return f'M{n(x - r)} {n(y)}a{n(r)} {n(r)} 0 1 1 {n(2 * r)} 0a{n(r)} {n(r)} 0 1 1 {n(-2 * r)} 0z', (x - r, y - r, x + r, y + r)


def stueck(x, y, r, a, b):
    """Kreisausschnitt von a bis b Grad, im Uhrzeigersinn, 0 ist oben"""
    p = lambda w: (x + r * math.sin(math.radians(w)), y - r * math.cos(math.radians(w)))
    (x0, y0), (x1, y1) = p(a), p(b)
    mitte = '' if (b - a) % 360 == 180 else f'M{n(x)} {n(y)}L'
    return f'{mitte or "M"}{n(x0)} {n(y0)}A{n(r)} {n(r)} 0 {int((b - a) % 360 > 180)} 1 {n(x1)} {n(y1)}z', (x - r, y - r, x + r, y + r)


def ring(x, y, r, i):
    return kreis(x, y, r)[0] + kreis(x, y, i)[0], (x - r, y - r, x + r, y + r)


# ---------- Schraffuren ----------
def linien(winkel=45, abstand=2, dicke=.35):
    return 'linien', winkel, abstand, dicke


def punkte(abstand=3, r=.45):
    return 'punkte', abstand, r


def ringe(x, y, abstand=2, dicke=.35):
    return 'ringe', x, y, abstand, dicke


LEER, VOLL = [], ['voll']


class Blatt:
    def __init__(self, art, kennung, oben):
        self.sw, self.k, self.oben, self.nr, self.t = art == 'sw', kennung, oben, 0, []

    def form(self, f, farbe, sw=LEER, rand=.6, strich=''):
        """strich: gestrichelter Umriss, z. B. für etwas, das nicht mehr da ist (nur Schwarz-Weiß)"""
        d, box = f
        if not self.sw:
            if farbe:
                self.t.append(f'<path d="{d}" fill="{farbe}" fill-rule="evenodd"/>')
            return
        sw = sw if isinstance(sw, list) else [sw]
        self.t.append(f'<path d="{d}" fill="{"#000" if sw == VOLL else "#fff"}" fill-rule="evenodd"/>')
        if sw and sw != VOLL:
            self.nr += 1
            i = f'{self.k}-{self.nr}'
            self.t.append(f'<clipPath id="{i}"><path d="{d}" clip-rule="evenodd"/></clipPath><g clip-path="url(#{i})">' + ''.join(schraffur(s, box) for s in sw) + '</g>')
        if rand:
            self.t.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{rand}" stroke-linejoin="round"{f" stroke-dasharray=\"{strich}\"" if strich else ""}/>')

    def linie(self, d, farbe, breite, sw_breite=None, sw_farbe='#000', ende='butt'):
        self.t.append(f'<path d="{d}" fill="none" stroke="{sw_farbe if self.sw else farbe}" stroke-width="{n(sw_breite if self.sw and sw_breite else breite)}" stroke-linecap="{ende}"/>')

    def band(self, weg, breite, farbe, teile, dicke=.4):
        """weg(v) ist der Pfad, v mm nach außen versetzt. Schwarz-Weiß: Ränder und dazwischen gleichlaufende Linien."""
        if not self.sw:
            return self.linie(weg(0), farbe, breite)
        self.linie(weg(0), farbe, breite, sw_farbe='#fff')
        if teile == 'voll':
            return self.linie(weg(0), farbe, breite)
        for i in range(teile + 1):
            self.linie(weg(-breite / 2 + breite * i / teile), farbe, .6 if i in (0, teile) else dicke)


def schraffur(s, box):
    x0, y0, x1, y1 = box
    if s[0] == 'linien':
        _, w, ab, dicke = s
        c, si = math.cos(math.radians(w)), -math.sin(math.radians(w))      # Richtung, 45 steigt nach rechts
        ecken = [(x, y) for x in (x0, x1) for y in (y0, y1)]
        q = [-si * x + c * y for x, y in ecken]
        l = [c * x + si * y for x, y in ecken]
        d, i = '', math.ceil(min(q) / ab)
        while i * ab <= max(q):
            v = i * ab
            d += f'M{n(c * min(l) - si * v)} {n(si * min(l) + c * v)}L{n(c * max(l) - si * v)} {n(si * max(l) + c * v)}'
            i += 1
        return f'<path d="{d}" fill="none" stroke="#000" stroke-width="{dicke}"/>'
    if s[0] == 'punkte':
        _, ab, r = s
        d, zeile = '', math.ceil(y0 / (ab * .866))
        while zeile * ab * .866 <= y1 + r:
            y = zeile * ab * .866
            i = math.floor(x0 / ab) - 1
            while i * ab <= x1 + ab:
                d += f'M{n(i * ab + zeile % 2 * ab / 2)} {n(y)}h0'
                i += 1
            zeile += 1
        return f'<path d="{d}" fill="none" stroke="#000" stroke-width="{2 * r}" stroke-linecap="round"/>'
    _, x, y, ab, dicke = s
    d, r = '', ab
    weit = max(math.hypot(a - x, b - y) for a in (x0, x1) for b in (y0, y1))
    while r < weit:
        d += kreis(x, y, r)[0]
        r += ab
    return f'<path d="{d}" fill="none" stroke="#000" stroke-width="{dicke}"/>'


# ---------- Motive ----------
def fuehrung(b):
    x, y, r = 81, 141, 27
    b.linie(f'M{x} {y}V206M21 212V197.5H240M141 197.5V212M201 197.5V212M{x} 182H37', PFLAUME, 4.4, 1.6)
    # Unternehmer: links der Betrieb, rechts das eigene Geld
    b.form(stueck(x, y, r, 180, 360), WEIN, linien(0, 1.9, .5))
    b.form(stueck(x, y, r, 0, 180), PFLAUME, VOLL)
    for i, (mx, mr) in enumerate(((126, 10), (152, 10), (178, 10))):
        f = [WEISS, WEIN, LACHS, BLAU][i]
        b.form(kreis(mx, y, mr), f, [LEER, ringe(mx, y, 1.8), LEER, ringe(mx, y, 1.8)][i])
        b.form(kreis(mx, y, 3.8), [WEIN, WEISS, PFLAUME, WEISS][i], VOLL if i % 2 == 0 else LEER)
    b.form(kreis(30, 182, 11), LACHS, punkte(2.6, .5))
    # Abteilungen
    k = 50
    b.form(rechteck(-5, 206, k + 2, k), PFLAUME, linien(90, 2.2, .4)); b.form(stueck(21, 256, 23, 270, 450), LACHS, LEER)
    b.form(rechteck(55, 206, k + 2, k), WEISS); b.form(kreis(81, 231, 16), WEIN, linien(45, 1.7, .5)); b.form(stueck(81, 231, 16, 90, 270), PFLAUME, VOLL)
    b.form(rechteck(115, 206, k + 2, k), BLAU, linien(0, 2.2, .4)); b.form(stueck(115, 256, 40, 0, 90), EIS, LEER); b.form(stueck(115, 256, 20, 0, 90), PFLAUME, linien(135, 1.6, .5))
    b.form(rechteck(175, 206, k + 2, k), WEIN, punkte(2.8, .5)); b.form(stueck(201, 206, 23, 90, 270), WEISS, LEER)


def anlagen(b):
    # 80.000 Euro, fünf Jahre, jedes Jahr 16.000 Euro weniger. Je Kästchen ein Jahresbetrag.
    s, h = 35, (UNTEN - b.oben - 8) / 5
    f = ['#f3b7a2', EIS, HIMMEL, '#7ba5cc', '#5484b4']
    w = [LEER, *(linien(0, h / i, .3 + i / 100) for i in (7, 11, 17, 23))]
    if b.sw:
        for j in range(1, 6):                                     # verbrauchter Wert: nur gestrichelt
            for z in range(5 - j, 5):
                b.t.append(f'<path d="M{s * j} {n(UNTEN - (z + 1) * h)}h{s}v{n(h)}" fill="none" stroke="#000" stroke-width=".35" stroke-dasharray=".1 1.7" stroke-linecap="round"/>')
    else:
        for j in range(1, 6):
            for z in range(5 - j, 5):
                b.form(rechteck(s * j + .5, UNTEN - (z + 1) * h + .5, s - 1, h - 1), ['#28497a', '#2b4d7c', '#264671', '#2a4a76', '#254470'][(j + z) % 5])
    for j in range(5):
        b.form(rechteck(s * j, UNTEN - (5 - j) * h, s + (0 if b.sw else .3), (5 - j) * h), f[j], w[j])
    x, y, r = 157.5, UNTEN - h - 17.5, 17.5                       # die Maschine rollt die Treppe hinunter
    b.form(kreis(x, y, r), ROSE, LEER)
    b.form(stueck(x, y, r, 90, 270), WEIN, VOLL)
    b.form(stueck(x, y, r / 2.4, 270, 450), WEIN, VOLL, 0)
    b.form(stueck(x, y, r / 2.4, 90, 270), ROSE, LEER, 0)


def finanzierung(b):
    w = 15
    # Eigenkapital kommt und bleibt
    def links(r):
        return lambda v: f'M-5 {n(179 - r - v)}H26A{n(r + v)} {n(r + v)} 0 0 1 {n(26 + r + v)} 179V262'
    for r, f, t in ((63, TANNE, 'voll'), (48, GRUEN, 5), (33, WEISS, 1)):
        b.band(links(r), w, f, t)
    # Fremdkapital kommt und fließt wieder zurück
    x, y = 164, 190
    def rechts(r):
        return lambda v: f'M215 {n(y - r - v)}H{x}A{n(r + v)} {n(r + v)} 0 0 0 {x} {n(y + r + v)}H215'
    for r, f, t in ((52, '#ef9f86', 2), (37, BLAU, 7), (22, ROSE, 1)):
        b.band(rechts(r), w, f, t)
    b.form(kreis(x, y, 10.5), WEIN, VOLL)
    b.form(kreis(26, 179, 18), LACHS, linien(45, 1.9, .5)); b.form(stueck(26, 179, 18, 90, 270), WEIN, LEER)


def anlage(b):
    r = (UNTEN - b.oben - (14 if b.sw else 6)) / 8.93
    dx, dy = 2 * r, 2 * r * .866
    x0, y0 = 105, UNTEN - r - 4 * dy - (7 if b.sw else 3)
    P = lambda z, i: (x0 + (i - z / 2) * dx, y0 + z * dy)
    def voll(p, f, s): b.form(kreis(*p, r), f, s)
    def halb(p, f, s, g, t, w=90): b.form(stueck(*p, r, w + 180, w + 360), f, s); b.form(stueck(*p, r, w, w + 180), g, t)
    def ziel(p, f, s, g, t, i=.5): voll(p, f, s); b.form(kreis(*p, r * i), g, t)
    halb(P(0, 0), ROSE, LEER, WEIN, linien(0, 1.7, .5))
    voll(P(1, 0), LACHS, linien(45, 2.2)); halb(P(1, 1), HIMMEL, LEER, STAHL, linien(90, 1.6, .45))
    halb(P(2, 0), FLIEDER, LEER, LILA, VOLL, 180); ziel(P(2, 1), WEIN, linien(135, 1.8, .45), WEISS, LEER); halb(P(2, 2), SALBEI, punkte(2.8, .45), GRUEN, LEER)
    p = P(3, 0); [b.form(stueck(*p, r, w, w + 90), HIMMEL, LEER) for w in (90, 270)]; b.form(stueck(*p, r, 0, 90), WEISS, linien(45, 1.6, .45)); b.form(stueck(*p, r, 180, 270), STAHL, VOLL)
    halb(P(3, 1), WEISS, LEER, ROSE, linien(0, 2.4), 270)
    voll(P(3, 2), VEILCHEN, linien(90, 2.2)); halb(P(3, 3), LACHS, LEER, WEIN, linien(135, 1.6, .45), 0)
    voll(P(4, 0), SALBEI, ringe(*P(4, 0), 2.4)); halb(P(4, 1), LACHS, punkte(2.6, .5), ROSE, LEER, 90)
    p = P(4, 2)                                                  # eine Anlage bringt nichts, die übrigen tragen das Bild
    b.t.append(f'<path d="{kreis(*p, r - .6)[0]}" fill="none" stroke="{"#000" if b.sw else FLIEDER}" stroke-width="{.6 if b.sw else 1}" stroke-dasharray="2.6 2.4"/>')
    ziel(P(4, 3), BLAU, linien(0, 1.8, .4), EIS, LEER, .42); p = P(4, 4); halb(p, WEISS, LEER, LILA, linien(45, 1.8, .5), 180)


def forderungen(b):
    x, y, r = 86, 183, 66
    b.form(stueck(x, y, r, 270, 360), WEIN, linien(45, 1.7, .5))
    b.form(stueck(x, y, r, 180, 270), PFLAUME, linien(135, 2.6, .4))
    # zweifelhaft: hell der volle Betrag, darin der kleinere Wert, mit dem man noch rechnet
    b.form(stueck(x, y, r, 90, 180), '#f9d3c3', punkte(3.4, .4))
    b.form(stueck(x, y, r * .62, 90, 180), '#5f3a63', linien(0, 1.7, .5))
    # ausgefallen: das Stück ist weg
    b.form(stueck(x + 26, y - 12, r, 0, 90), BLAU, LEER, .9)


def jahre(b):
    # Dazwischen der Jahreswechsel. Jeder Balken: Teil im alten und Teil im neuen Jahr, je Kästchenbreite ein Monat.
    m, h, grenze = 15.5, 16, 12 + 5 * 15.5
    if not b.sw:
        b.form(rechteck(grenze, 0, 200, 300), '#94b9d8')
    y = 114
    #  Beginn, Ende (Monate vom Jahreswechsel), Farben alt und neu
    for von, bis, alt, neu, sa, sn in (
            (-2, 10, WEIN, ROSE, linien(45, 1.6, .5), LEER),               # Versicherung vom 1. November bis 31. Oktober
            (-4, 1, PFLAUME, FLIEDER, VOLL, linien(0, 2.2)),
            (-1, 5, LACHS, WEISS, punkte(2.6, .5), LEER),
            (-3, 3, STAHL, EIS, linien(90, 1.9, .5), linien(90, 3.875, .3)),
            (-5, 0, WEISS, '', punkte(4, .45), LEER),                               # Rückstellung: gehört ganz ins alte Jahr
            (-2, 4, ROSE, WEIN, VOLL, linien(135, 2.2))):
        a, e = grenze + von * m, grenze + bis * m
        if bis == 0 and not b.sw:
            a -= 12
        b.form(rechteck(a, y, grenze - a, h), alt, sa)
        if e > grenze:
            b.form(rechteck(grenze, y, e - grenze, h), neu, sn)
        y += h + 7.4
    b.linie(f'M{grenze} {b.oben if b.sw else 107}V{UNTEN}', TINTE, 1.8, 1.8)


def abschluss(b):
    # Aufbereitete Bilanz aus dem Konzept: Anlagevermögen, Vorräte, Forderungen, flüssige Mittel | EK, langfristig, kurzfristig
    H = UNTEN - b.oben
    s = H / 1029.6
    lx, rx, br = 0, 128, 82
    akt = [(770, '#e6f4ee', LEER), (98.5, LACHS, linien(45, 1.8, .45)), (120.1, ROSE, linien(0, 2.2, .4)), (41, PFLAUME, VOLL)]
    pas = [(377, ROSE, linien(135, 2, .45)), (460, BLAU, linien(0, 4.4, .35)), (192.6, WEIN, linien(90, 1.6, .5))]
    y = b.oben
    for w, f, sw in akt:
        b.form(rechteck(lx, y, br, w * s), f, sw); y += w * s
    y = b.oben
    for w, f, sw in pas:
        b.form(rechteck(rx, y, br, w * s), f, sw); y += w * s
    a, p1, p2 = b.oben + 770 * s, b.oben + 377 * s, b.oben + 837 * s
    # Auswertung: Womit ist das Anlagevermögen bezahlt?
    b.form(vieleck((br, b.oben), (rx, b.oben), (rx, p1), (br, a)), GRUEN, linien(90, 2.2, .45))
    b.form(vieleck((br, a), (rx, p1), (rx, p2)), HELL, LEER)
    b.form(vieleck((br, a), (rx, p2), (rx, UNTEN), (br, UNTEN)), '', punkte(2.6, .55))
    # Zerlegung des Anlagevermögens
    b.form(vieleck((lx, b.oben), (br, a), (lx, a)), TANNE, punkte(3.4, .5))


def vollkosten(b):
    # Abstrahierter Betriebsabrechnungsbogen. Oben je Farbe eine Kostenart mit neun Kästchen, unten die Kostenstellen
    # Material, Fertigung, Verwaltung, Vertrieb. Jede Farbe kommt unten mit genau neun Kästchen wieder an, die Anteile
    # sind grob nach den Schlüsseln im Konzept gerundet (jede Kostenstelle bekommt mindestens ein Kästchen).
    arten = [((1, 4, 3, 1), PFLAUME, linien(90, 1.9, .5)),        # Gehälter, Hilfslöhne
             ((1, 6, 1, 1), BLAU, LEER),                         # Heizung
             ((1, 6, 1, 1), WEIN, VOLL),                          # Abschreibung
             ((1, 3, 4, 1), HELL, punkte(2.6, .55))]              # Unternehmerlohn
    k, x0, unten = (13.4, 17, UNTEN - 5) if b.sw else (14.2, 12, UNTEN)
    schritt = (210 - 2 * x0 - 3 * k) / 3
    def kaestchen(stelle, spalte, y, art):
        b.form(rechteck(x0 + stelle * schritt + spalte * k + .5, y + .5, k - 1, k - 1), arten[art][1], arten[art][2], .5)
    for i in range(4):
        for z in range(9):
            kaestchen(i, z % 3, b.oben + (5 if b.sw else 6) + z // 3 * k, i)
        folge = [a for a in range(4) for _ in range(arten[a][0][i])]
        for z, a in enumerate(folge):
            kaestchen(i, z % 3, unten - (z // 3 + 1) * k, a)


def teilkosten(b):
    # Werkstatt aus dem Konzept: 10.500 Euro fix, 340 Euro variabel, 640 Euro Preis, Gewinnschwelle bei 35 Stück
    k = (UNTEN - 90) / 38400
    X = lambda st: 12 + st * 3.1 if b.sw else st * 3.5
    Y = lambda e: UNTEN - e * k
    F, m = 10500, 35
    K, E = (lambda st: F + 340 * st), (lambda st: 640 * st)
    b.form(vieleck((X(0), Y(0)), (X(70), Y(0)), (X(70), Y(F)), (X(0), Y(F))), PFLAUME, linien(90, 2.4, .4))
    b.form(vieleck((X(0), Y(F)), (X(70), Y(F)), (X(70), Y(K(70)))), ROSE, linien(0, 3, .35))
    b.form(vieleck((X(0), Y(0)), (X(m), Y(E(m))), (X(0), Y(F))), WEIN, punkte(2.8, .5))
    b.form(vieleck((X(m), Y(E(m))), (X(70), Y(E(70))), (X(70), Y(K(70)))), EIS, LEER)
    b.linie(f'M{n(X(0))} {n(Y(0))}L{n(X(70))} {n(Y(E(70)))}', HELL, 2.2, 1.6)
    b.form(raute(X(m), Y(E(m)), 9), HELL, LEER, 1)
    b.form(raute(X(m), Y(E(m)), 4), WEIN, VOLL)


# ---------- Reihe ----------
# Kennung: Klasse, Lernbereich, Titelzeilen (Wortlaut wie im Repo), Grund, Schrift, Motiv, Entwurf
REIHE = {
    '9II-1': ('9 II', 1, ['Unternehmensführung', 'und Einkommen', 'des Unternehmers'], ROSE, TINTE, fuehrung),
    '9II-2': ('9 II', 2, ['Anlagenbereich'], NACHT, HELL, anlagen),
    '9II-3': ('9 II', 3, ['Möglichkeiten', 'der Finanzierung'], SALBEI, TINTE, finanzierung),
    '9II-4': ('9 II', 4, ['Kapitalanlage'], PFLAUME, HELL, anlage),
    '9II-5': ('9 II', 5, ['Ausfall und Bewertung', 'von Forderungen'], LACHS, TINTE, forderungen),
    '10II-1': ('10 II', 1, ['Periodenrichtige', 'Erfolgsermittlung', 'und Rückstellungen'], '#cfe0ec', TINTE, jahre),
    '10II-2': ('10 II', 2, ['Unternehmensabschluss', 'und Auswertung'], '#a9dcca', TINTE, abschluss),
    '10II-3': ('10 II', 3, ['Vollkostenrechnung'], FLIEDER, TINTE, vollkosten),
    '10II-4': ('10 II', 4, ['Teilkostenrechnung'], '#ea8580', TINTE, teilkosten),
}
ENTWURF = {'10II-1', '10II-2', '10II-3', '10II-4'}


def zeichen(klasse, nr, form, zahl):
    """Zeichen oben rechts: Die Zahl ist der Lernbereich. Die Form ist ein roter Faden, keine feste Regel: 9 ist rund, 10 eckig."""
    j = int(klasse.split()[0])
    x, y = 182, 31
    f = rechteck(x - 12.5, y - 12.5, 25, 25) if j == 10 else kreis(x, y, 14)
    return f'<path d="{f[0]}" fill="{form}"/><text x="{x}" y="{y + 5.9}" text-anchor="middle" class="dbg" font-size="17" fill="{zahl}">{nr}</text>'


def svg(k, art, schrift='', fach='BwR'):
    klasse, nr, titel, grund, farbe, motiv = REIHE[k]
    sw = art == 'sw'
    b = Blatt(art, f'{k}-{art}', OBEN[len(titel)])
    motiv(b)
    x, y, w, h = (RAND, b.oben, 210 - 2 * RAND, UNTEN - b.oben) if sw else (0, 0, 210, UNTEN)
    tinte = '#000' if sw else farbe
    fuss = '#000' if sw else TINTE
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 297" width="210mm" height="297mm" role="img" aria-label="Deckblatt {fach} {klasse}, Lernbereich {nr}: {html.escape(" ".join(titel))}">',
         f'<style>{schrift}.dbg{{font-family:Gloock,Georgia,serif}}.dbi{{font-family:"Instrument Sans",Arial,sans-serif}}</style>',
         '<path d="M0 0h210v297H0z" fill="#fff"/>']
    if not sw:
        o.append(f'<path d="M0 0h210v{UNTEN}H0z" fill="{grund}"/>')
    o.append(f'<clipPath id="{k}-{art}-feld"><path d="{rechteck(x, y, w, h)[0]}"/></clipPath><g clip-path="url(#{k}-{art}-feld)">{"".join(b.t)}</g>')
    if sw:
        o.append(f'<path d="{rechteck(x, y, w, h)[0]}" fill="none" stroke="#000" stroke-width=".9"/>')
    o.append(f'<text x="18" y="25.5" class="dbi" font-size="9" font-weight="600" fill="{tinte}">{fach} {klasse}</text>')
    o.append(f'<text x="18" y="33.5" class="dbi" font-size="4.9" font-weight="500" fill="{tinte}">Selbstlernheft zu Lernbereich {nr}</text>')
    if k in ENTWURF:
        o.append(f'<text x="18" y="40.3" class="dbi" font-size="4.9" font-weight="500" fill="{tinte}">Entwurf</text>')
    o.append(zeichen(klasse, nr, tinte, '#fff' if sw else grund))
    for i, z in enumerate(titel):
        o.append(f'<text x="17" y="{n(65 + i * 16.8)}" class="dbg" font-size="16" letter-spacing="-.16" fill="{tinte}">{html.escape(z)}</text>')
    o.append(f'<g class="dbi" fill="{fuss}"><g font-size="4.4" font-weight="500"><text x="18" y="273.5">Name</text><text x="142" y="273.5">Klasse</text></g>'
             f'<path d="M32 274.3H136M158 274.3H196" stroke="{fuss}" stroke-width=".3"/>'
             '<g font-size="3.2"><text x="18" y="283">Freies Unterrichtsmaterial von nic0nic, Lizenz CC BY-SA 4.0</text>'
             '<text x="18" y="287.4">https://github.com/nic0nic/selbstlernheft</text></g></g></svg>')
    return ''.join(o)


def schrift_css():
    b64 = lambda d: base64.b64encode((HIER / 'schrift' / d).read_bytes()).decode()
    return (f'@font-face{{font-family:Gloock;src:url(data:font/woff2;base64,{b64("gloock.woff2")}) format("woff2")}}'
            f'@font-face{{font-family:"Instrument Sans";font-weight:400 700;src:url(data:font/woff2;base64,{b64("instrument-sans.woff2")}) format("woff2")}}')


def fertig(lb, titel, art, klasse='9II'):
    """SVG des Deckblatts. Leer, wenn es noch nicht freigegeben ist. Der Titel muss zu bereiche.json passen."""
    from einstellungen import DECKBLATT
    if lb not in DECKBLATT:
        return ''
    k = f'{klasse}-{lb}'
    if ' '.join(REIHE[k][2]) != titel:
        sys.exit(f'Titel verschieden:\n  bereiche.json  {titel}\n  deckblatt.py   {" ".join(REIHE[k][2])}')
    return svg(k, art)


# Nicht class="page": So übergehen Umbruch und Seitenzählung das Deckblatt.
CSS = ('.deckblatt{width:210mm;height:297mm;overflow:hidden;background:#fff;break-after:page;print-color-adjust:exact;-webkit-print-color-adjust:exact}'
       '.deckblatt svg{display:block;width:210mm;height:297mm}@media screen{.deckblatt{margin:8mm auto;box-shadow:0 1px 6px #0006}}')


def dateiname(k, art):
    klasse, nr = REIHE[k][:2]
    return f'BwR {klasse} LB {nr:02d} {"Farbe" if art == "farbe" else "Schwarz-Weiß"}'


if __name__ == '__main__':
    css, ziel = schrift_css(), HIER / 'ausgabe/deckblatt'
    ziel.mkdir(parents=True, exist_ok=True)
    for k in REIHE:
        for art in ('farbe', 'sw'):
            (ziel / (dateiname(k, art) + '.svg')).write_text(svg(k, art, css), encoding='utf-8')
