#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Zeichnet die Deckblätter der Selbstlernhefte als SVG, A4, in Farbe und in Schwarz-Weiß.

  python3 deckblatt.py                alle SVG nach ausgabe/deckblatt/, zum Ansehen
  fertig(lb, titel, 'farbe'|'sw')     ein freigegebenes Deckblatt für bauen.py und auswahl.py, sonst ''

Welche Deckblätter in die Hefte kommen, steht in einstellungen.py unter DECKBLATT. Klasse 7, 8 und 10
sind angelegt, die Hefte dazu gibt es noch nicht.

Alle Maße in Millimetern. Jedes Motiv ist einmal beschrieben. Jede Form bekommt zwei Füllungen: eine Farbe und
eine Schraffur. Schraffuren sind echte Linien, keine Raster, damit der Kopierer sie sauber abbildet.
"""
import base64, html, math, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
# Im Repo liegt schrift/ neben dieser Datei, im Austausch eine Ebene höher (dort kommen die SVG nach ../SVG/)
IM_REPO = (HIER / 'schrift').is_dir()
SCHRIFT = (HIER if IM_REPO else HIER.parent) / 'schrift'
UNTEN = 256                                  # Bildfeld, darunter Name, Klasse und Lizenz
OBEN = {1: 84, 2: 96, 3: 108, 4: 124}                # Das Bildfeld beginnt je nach Zahl der Titelzeilen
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

    def schrift(self, x, y, s, g, farbe, sw_farbe='#000'):
        self.t.append(f'<text x="{n(x)}" y="{n(y)}" text-anchor="middle" class="dbg" font-size="{g}" fill="{sw_farbe if self.sw else farbe}">{s}</text>')

    def ausschnitt(self, f, zeichnen):
        """Was zeichnen() malt, ist nur innerhalb der Form f zu sehen"""
        self.nr += 1
        i = f'{self.k}-{self.nr}'
        self.t.append(f'<clipPath id="{i}"><path d="{f[0]}"/></clipPath><g clip-path="url(#{i})">')
        zeichnen()
        self.t.append('</g>')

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


# Klasse 7: Dreiecke und Schrägen
def haushalt(b):
    # Ein Haus, das ein Kassenbon ist: oben im Giebel das Einkommen, darunter die Ausgaben, nach dem Strich der Sparanteil
    x0, x1, dach, unten, z = 38, 172, 151, 251, 13.4
    zacken = [(x1 - i * z / 2, unten - (0 if i % 2 else 7)) for i in range(21)]
    b.form(rechteck(140, 117, 14, 24), PFLAUME, VOLL)
    b.form(vieleck((x0, dach), (x1, dach), *zacken), '#fffafa', LEER, .8)
    b.form(vieleck((22, dach), (105, 111), (188, dach)), WEIN, linien(45, 1.9, .5), .8)
    b.form(kreis(105, 136, 9.5), '#fffafa', LEER); b.form(kreis(105, 136, 4.6), WEIN, VOLL)
    for i, (l, f, sw) in enumerate(((74, PFLAUME, VOLL), (56, BLAU, linien(90, 1.8, .5)), (42, LACHS, punkte(2.6, .55)), (24, VEILCHEN, linien(135, 2, .45)))):
        y = dach + 9 + i * 14
        b.form(rechteck(48, y, l, 8.5), f, sw); b.form(rechteck(146, y, 16, 8.5), f, sw)
    b.linie(f'M48 {dach + 67}H162', TINTE, 1.2, .9)
    b.form(rechteck(48, dach + 73, 30, 11), GRUEN, linien(0, 1.7, .5)); b.form(rechteck(138, dach + 73, 24, 11), GRUEN, linien(0, 1.7, .5))


def unternehmen(b):
    # Fabrik mit Sheddach. Vier Hallen für die Funktionsbereiche: Einkauf, Lager, Fertigung, Verkauf. Unten läuft das Band durch.
    x0, w, u = 30, 42, 232
    b.form(rechteck(14, 116, 13, u - 116), WEIN, linien(0, 2, .5))
    farben = [(PFLAUME, linien(90, 2.2, .45)), (BLAU, LEER), (LACHS, punkte(3, .45)), (GRUEN, LEER)]
    for i, (f, sw) in enumerate(farben):
        x = x0 + i * w
        b.form(vieleck((x, 134), (x + w, 168), (x + w, u), (x, u)), f, sw, .8)
        b.form(vieleck((x + 5, 148), (x + 5, 171), (x + 33.5, 171)), '#eaf5f8', LEER)
    m = lambda i: x0 + i * w + w / 2
    for k in range(3):                                            # Einkauf: Rohstoffe
        b.form(vieleck((m(0) - 15 + k * 10, u), (m(0) - 10 + k * 10, u - 11), (m(0) - 5 + k * 10, u)), LACHS, VOLL)
    for k in range(2):
        b.form(vieleck((m(0) - 10 + k * 10, u - 11), (m(0) - 5 + k * 10, u - 22), (m(0) + k * 10, u - 11)), LACHS, VOLL)
    for z in range(3):                                            # Lager: Regal
        for s in range(3):
            b.form(rechteck(m(1) - 14.5 + s * 10, u - 12 - z * 13, 9, 9), [WEISS, PFLAUME, LACHS][(z + s) % 3], [LEER, VOLL, linien(45, 1.8, .45)][(z + s) % 3])
        b.linie(f'M{m(1) - 17} {u - 2.3 - z * 13}h34', PFLAUME, 1.4, .8)
    b.form(kreis(m(2), u - 21, 15), WEIN, LEER)                    # Fertigung: Sägeblatt
    for k in range(8):
        a, c = math.radians(k * 45), math.radians(k * 45 + 45)
        b.form(vieleck((m(2), u - 21), (m(2) + 15 * math.sin(a), u - 21 - 15 * math.cos(a)), (m(2) + 9.5 * math.sin(c), u - 21 - 9.5 * math.cos(c))), PFLAUME, VOLL)
    b.form(kreis(m(2), u - 21, 3), WEISS, LEER)
    b.form(vieleck((m(3) - 14, u), (m(3) - 14, u - 36), (m(3) + 14, u - 36), (m(3) + 14, u)), WEISS, LEER)     # Verkauf: Tor, Preisschild
    b.form(vieleck((m(3) - 7, u - 5), (m(3) - 7, u - 21), (m(3), u - 29), (m(3) + 7, u - 21), (m(3) + 7, u - 5)), WEIN, linien(45, 1.7, .5))
    b.form(kreis(m(3), u - 21, 1.8), WEISS, LEER)
    b.form(rechteck(-2, u, 214, UNTEN - u + 2), '#fffafa', LEER)
    for k in range(11):
        x = 18.5 + k * 16.4
        b.form(vieleck((x, u + 6), (x + 9, u + 12), (x, u + 18)), PFLAUME, VOLL)


def waage(b):
    # Bilanzgleichung: Vermögen (Gebäude, Vorräte, Geld) und Kapital (Eigentümer, Bank) sind gleich hoch, die Waage steht still
    y, w, h, li, re = 212, 66, 96, 20, 124
    b.form(vieleck((105, y + 7), (134, UNTEN + 1), (76, UNTEN + 1)), WEIN, linien(0, 1.9, .5), .8)
    b.form(rechteck(12, y, 186, 7), PFLAUME, VOLL)
    o = y - h
    for x, posten in ((li, ((42, BLAU, linien(90, 2.4, .4)), (30, LACHS, LEER), (24, '#fffafa', LEER))),
                      (re, ((56, '#8fbfa3', punkte(3, .45)), (40, '#f0a49c', LEER)))):
        p = o
        for hoch, f, sw in posten:
            b.form(rechteck(x, p, w, hoch), f, sw, .8); p += hoch
    m = li + w / 2                                                # Gebäude
    b.form(vieleck((m - 22, o + 42), (m - 22, o + 21), (m, o + 6), (m + 22, o + 21), (m + 22, o + 42)), '#fffafa', LEER)
    b.form(vieleck((m - 26, o + 21), (m, o + 4), (m + 26, o + 21)), PFLAUME, VOLL)
    b.form(rechteck(m - 5, o + 28, 10, 14), WEIN, linien(45, 1.7, .5))
    for k in range(3):                                            # Vorräte
        b.form(rechteck(m - 24.5 + k * 17, o + 58, 15, 14), WEIN, linien(45, 1.7, .5))
        b.linie(f'M{m - 17 + k * 17} {o + 58}v5', '#fffafa', 2, 2)
    for k in range(2):
        b.form(rechteck(m - 16 + k * 17, o + 44, 15, 14), PFLAUME, VOLL)
        b.linie(f'M{m - 8.5 + k * 17} {o + 44}v5', '#fffafa', 2, 2)
    for k, st in enumerate((2, 4, 3)):                            # Geld
        for s in range(st):
            b.form(rechteck(m - 23 + k * 16, o + 91.4 - s * 4.6, 14, 4), GRUEN, linien(90, 1.5, .5))
    m = re + w / 2                                                # Eigentümer
    b.form(vieleck((m - 21, o + 56), (m - 15, o + 31), (m + 15, o + 31), (m + 21, o + 56)), PFLAUME, VOLL)
    b.form(vieleck((m - 6, o + 31), (m + 6, o + 31), (m, o + 41)), '#fffafa', LEER)
    b.form(kreis(m, o + 18, 10), '#fffafa', LEER)
    u = o + 96                                                    # Bank
    b.form(vieleck((m - 25, u - 23), (m, u - 36), (m + 25, u - 23)), WEIN, linien(45, 1.7, .5))
    for k in range(4):
        b.form(rechteck(m - 20.5 + k * 12, u - 21, 5, 15), '#fffafa', LEER)
    b.form(rechteck(m - 25, u - 6, 50, 4), PFLAUME, VOLL)


def produktion(b):
    # Aus Werkstoffen wird ein Erzeugnis: links Stoff, Leisten und Schleifen, rechts der fertige Drachen aus genau diesen Teilen
    A, B, C, D = (WEIN, linien(45, 1.8, .5)), ('#ef9a86', LEER), (BLAU, punkte(2.6, .5)), (LILA, linien(90, 1.8, .5))
    bx, o, u = 27, 35, 53                                          # halbe Breite, Höhe über und unter der Mitte
    def bahnen(x, y, l):                                           # l = Abstand der Teile
        b.form(vieleck((x - l, y - l), (x - l, y - l - o), (x - l - bx, y - l)), *A)
        b.form(vieleck((x + l, y - l), (x + l, y - l - o), (x + l + bx, y - l)), *B)
        b.form(vieleck((x - l, y + l), (x - l, y + l + u), (x - l - bx, y + l)), *D)
        b.form(vieleck((x + l, y + l), (x + l, y + l + u), (x + l + bx, y + l)), *C)
    def schleife(x, y, f, sw):
        b.form(vieleck((x - 7, y - 4), (x, y), (x - 7, y + 4)), f, sw, .5); b.form(vieleck((x + 7, y - 4), (x, y), (x + 7, y + 4)), f, sw, .5)
    x, y = 49, 166
    bahnen(x, y, 5)
    b.form(rechteck(x - 1.5, y - o - 3, 3, o + u + 6), PFLAUME, VOLL); b.form(rechteck(x - bx - 3, y - 1.5, 2 * bx + 6, 3), PFLAUME, VOLL)
    for k, t in enumerate((A, B, C)):
        schleife(x - 20 + k * 20, 241, *t)
    b.form(vieleck((95, y - 9), (109, y), (95, y + 9)), PFLAUME, VOLL)
    x, y = 154, 165
    b.linie(f'M{x} {y + u}C{x - 2} {y + u + 14} {x - 16} {y + u + 8} {x - 24} {y + u + 16}S{x - 44} {y + u + 28} {x - 56} {y + u + 20}', TINTE, 1.1, .8)
    bahnen(x, y, 0)
    b.linie(f'M{x} {y - o}V{y + u}M{x - bx} {y}H{x + bx}', PFLAUME, 2, 1.6)
    for (sx, sy), t in zip(((x - 9, y + u + 10.4), (x - 27, y + u + 18.6), (x - 47, y + u + 23)), (A, B, C)):
        schleife(sx, sy, *t)


def struktur(b):
    # Eröffnungsbilanz, vier Bestandskonten, Schlussbilanz. Aktiva links, Passiva rechts, die Hälften sind gleich breit.
    # In jedem Konto sind Soll und Haben gleich hoch. Kräftig: Anfangs- und Schlussbestand, hell: Zugänge und Abgänge.
    farben = [(PFLAUME, '#b7a6c6', linien(0, 1.5, .7)), (BLAU, '#b4cce1', linien(90, 1.8, .5)), (WEIN, '#e2a3a6', linien(45, 1.7, .5)), (GRUEN, '#b0cfbc', punkte(2.6, .55))]
    ab, sb, zu, weg = (38, 24, 34, 28), (42, 36, 48, 30), (14, 20, 20, 10), (10, 8, 6, 8)
    y0, y1, y2, y3, y4, y5 = 103, 119, 139, 207, 227, 246
    a, c, kb = 105 - 63, 105 - 79, 42
    for i, (f, hell, sw) in enumerate(farben):
        kx = 12 + i * 48
        a, c = a + (2 if i == 2 else 0), c + (2 if i == 2 else 0)
        b.form(vieleck((a, y1), (a + ab[i], y1), (kx + kb, y2), (kx, y2)), hell, LEER)
        b.form(vieleck((kx, y3), (kx + kb, y3), (c + sb[i], y4), (c, y4)), hell, LEER)
        b.form(rechteck(a, y0, ab[i], y1 - y0), f, sw, .8); b.form(rechteck(c, y4, sb[i], y5 - y4), f, sw, .8)
        b.form(rechteck(kx, y2, kb, y3 - y2), '#fffafa', LEER)
        oben, k = y2 + 9, .92
        links, rechts = ((ab[i], 1), (zu[i], 0)), ((weg[i], 0), (sb[i], 1))
        if i > 1:                                                  # Passivkonten: Anfangsbestand im Haben
            links, rechts = rechts, links
        for x, teile in ((kx + 3.5, links), (kx + kb / 2 + .5, rechts)):
            o = oben + 1.5
            for h, voll in teile:
                b.form(rechteck(x, o + .4, kb / 2 - 4, h * k - .8), f if voll else hell, sw if voll else LEER, .5); o += h * k
        b.linie(f'M{kx + 2.5} {oben}h{kb - 5}M{kx + kb / 2} {oben}V{y3 - 4}', TINTE, 1.3, 1)
        a += ab[i]; c += sb[i]


# Klasse 8: aufrechte Rauten. Eigene Farben, damit 7 und 8 nicht gleich aussehen.
MARINE, KOBALT, HIMBEER, PETROL, APRIKOSE, MINZE, LAVENDEL, PAPIER = '#16244a', '#3a55b0', '#d95f97', '#258a8a', '#f59f85', '#8fd0c4', '#b7a5e6', '#fffdfd'
S45, S135, S90, S0, PKT = linien(45, 1.8, .5), linien(135, 1.9, .45), linien(90, 1.8, .5), linien(0, 1.7, .5), punkte(2.6, .5)


def bogen(x, y, b, h):
    """Torbogen: links unten (x, y), Breite, Höhe mit Rundung"""
    r = b / 2
    return f'M{n(x)} {n(y)}v{n(r - h)}a{n(r)} {n(r)} 0 0 1 {n(b)} 0v{n(h - r)}z', (x, y - h, x + b, y)


def kappe(x, y, r, a, b):
    """Kreisabschnitt zwischen den Winkeln a und b, 0 ist oben"""
    (x0, y0), (x1, y1) = ((x + r * math.sin(math.radians(w)), y - r * math.cos(math.radians(w))) for w in (a, b))
    return f'M{n(x0)} {n(y0)}A{n(r)} {n(r)} 0 {int(b - a > 180)} 1 {n(x1)} {n(y1)}z', (x - r, y - r, x + r, y + r)


def hochraute(x, y, a, h):
    return vieleck((x, y - h), (x + a, y), (x, y + h), (x - a, y))


def klassen(b, orte, form):
    # Kontenklassen 0 bis 8: Aktiva, Passiva, Erträge, Aufwendungen, Abschluss
    gruppe = [(KOBALT, linien(90, 2.5, .45))] * 3 + [(HIMBEER, linien(45, 2.5, .45))] * 2 + [(PETROL, linien(0, 2.3, .45))] + [(APRIKOSE, punkte(3, .42))] * 2 + [(MARINE, VOLL)]
    for i, (o, (f, sw)) in enumerate(zip(orte, gruppe)):
        form(i, *o, f, sw)


HAUT = [('#f6d3bd', LEER), ('#8a5237', punkte(1.7, .3)), ('#d79a72', LEER), ('#5b3527', punkte(1.5, .32)), ('#efc3a4', LEER)]


def kopf(b, x, y, r, haut, haar, art, hsw=VOLL):
    f, sw = HAUT[haut]
    if art == 'locken': b.form(kreis(x, y - r * .25, r * 1.38), haar, hsw)
    if art == 'lang': b.form(bogen(x - r * 1.18, y + r * 1.45, r * 2.36, r * 2.7), haar, hsw)
    if art == 'dutt': b.form(kreis(x, y - r * 1.35, r * .52), haar, hsw)
    if art == 'tuch': b.form(bogen(x - r * 1.25, y + r * 1.5, r * 2.5, r * 2.8), haar, hsw)
    b.form(kreis(x, y, r if art != 'tuch' else r * .86), f, sw)
    if art in ('kurz', 'dutt', 'lang', 'bart'): b.form(kappe(x, y, r * 1.05, -72, 72), haar, hsw)
    if art == 'bart': b.form(kappe(x, y, r * 1.05, 112, 248), haar, hsw)
    if art == 'seite': b.form(kappe(x, y, r * 1.05, -100, 48), haar, hsw)


def muenze(b, x, y, r, f=APRIKOSE):
    b.form(kreis(x, y, r), f, LEER, .8); b.form(ring(x, y, r * .68, r * .5), MARINE, VOLL, .1)


# Reihe R
def kontenraute(b):
    a, h, mx, my = 30, 24, 105, 182
    orte = [(mx + (s - (len(z) - 1) / 2) * 2 * a, my + (r - 2) * h) for r, z in enumerate(((0,), (1, 2), (3, 4, 5), (6, 7), (8,))) for s in range(len(z))]
    def feld(i, x, y, f, sw):
        b.form(hochraute(x, y, a - 1.2, h - 1), f, sw, .8)
        b.form(kreis(x, y, 8.6), PAPIER, LEER, .1) if b.sw and sw != VOLL else None
        b.schrift(x, y + 6, i, 18, MARINE if i in (6, 7) else PAPIER, '#fff' if sw == VOLL else '#000')
    klassen(b, orte, feld)


def wuerfel(b, x, y, a, f, sw):
    """Kiste aus drei Rauten, (x, y) ist die Mitte des Deckels"""
    c, e = a * .55, a * 1.1
    b.form(vieleck((x, y - c), (x + a, y), (x, y + c), (x - a, y)), f[0], sw[0], .8)
    b.form(vieleck((x - a, y), (x, y + c), (x, y + c + e), (x - a, y + e)), f[1], sw[1], .8)
    b.form(vieleck((x + a, y), (x, y + c), (x, y + c + e), (x + a, y + e)), f[2], sw[2], .8)


def kistenlager(b):
    # Werkstoffe im Lager, drei Sorten. Die nächste Kiste schwebt schon über der Lücke.
    a = 22.5; zeile = a * 1.65; u = 210
    so = (((('#f9c3b2'), APRIKOSE, '#d9775c'), (LEER, S0, linien(0, 1.3, .6))), ((MINZE, '#4aa39d', PETROL), (LEER, S90, linien(90, 1.3, .6))), (('#a9bdf0', KOBALT, MARINE), (LEER, PKT, VOLL)))
    for k, s in enumerate((1, 0, 2, 1)):
        wuerfel(b, 105 + (k - 1.5) * 2 * a, u, a, *so[s])
    wuerfel(b, 105 - 2 * a, u - zeile, a, *so[2]); wuerfel(b, 105, u - zeile, a, *so[0])
    x, y = 105 + 2 * a, u - zeile - 27
    b.linie(f'M{x} 80V{y - 25}', MARINE, 2.4, 1.8)
    b.linie(f'M{x - a} {y}L{x} {y - 25}L{x + a} {y}M{x} {y - 25}V{y + a * .55}', MARINE, 1.5, 1)
    wuerfel(b, x, y, a, *so[1])
    b.linie(f'M{x - a} {y}L{x} {y - 25}L{x + a} {y}M{x} {y - 25}V{y + a * .55}', MARINE, 1.5, 1)
    b.form(kreis(x, y - 27, 4), HIMBEER, VOLL)


def mix(b):
    # Marketingmix: Produkt, Preis, Kommunikation, Vertrieb. Vier Rauten ergeben zusammen eine.
    mx, my, a, h = 105, 170, 46.5, 42
    for x, y, f, sw in ((mx, my - h, KOBALT, linien(90, 3, .4)), (mx - a, my, HIMBEER, linien(45, 3, .4)), (mx + a, my, PETROL, linien(135, 3, .4)), (mx, my + h, LAVENDEL, punkte(3.4, .4))):
        b.form(hochraute(x, y, a - 1.4, h - 1.3), f, sw, .8)
    wuerfel(b, mx, my - h - 8, 15, (PAPIER, '#f9c3b2', APRIKOSE), (LEER, S0, VOLL))
    x, y = mx - a, my                                             # Preisschild
    b.form(vieleck((x - 19, y), (x - 9, y - 11), (x + 19, y - 11), (x + 19, y + 11), (x - 9, y + 11)), PAPIER, LEER, .9)
    b.form(kreis(x - 11, y, 2.2), MARINE, VOLL); b.schrift(x + 6, y + 6.2, '€', 18, MARINE)
    x, y = mx + a, my                                             # Megafon
    b.form(rechteck(x - 11, y + 4, 6, 13), MARINE, VOLL)
    b.form(vieleck((x - 17, y - 5), (x - 5, y - 5), (x + 11, y - 15), (x + 11, y + 15), (x - 5, y + 5), (x - 17, y + 5)), PAPIER, LEER, .9)
    b.linie(f'M{x + 16} {y - 9}l6 -4M{x + 17} {y}h8M{x + 16} {y + 9}l6 4', PAPIER, 2.2, 1.6)
    x, y = mx, my + h - 1                                         # Lieferwagen
    b.form(rechteck(x - 23, y - 14, 28, 24), PAPIER, LEER, .9)
    b.form(vieleck((x + 6.5, y - 7), (x + 15, y - 7), (x + 23, y + 1), (x + 23, y + 10), (x + 6.5, y + 10)), HIMBEER, S45, .9)
    for q in (x - 13, x + 13):
        b.form(kreis(q, y + 11, 5.4), MARINE, VOLL); b.form(kreis(q, y + 11, 2), PAPIER, LEER)


def gitarre(b, m, y, a, h, g, oben, f, sw):
    """E-Gitarre mit Rautenkorpus. m, y: Mitte des Korpus, a, h: halbe Breite und Höhe, g: Maßstab für Hals und Teile, oben: Oberkante des Kopfs. Sechs Saiten, sechs Wirbel."""
    p = lambda u, v: (m + u * a, y + v * h)
    kopf_u = oben + 27 * g
    b.form(vieleck(p(0, 1), p(-1, 0), p(-.36, -.64), p(-.13, -.34), p(.13, -.34), p(.36, -.64), p(1, 0)), f, sw, .9)
    b.form(vieleck(p(0, .76), p(-.46, .1), p(0, -.5), p(.46, .1)), PAPIER, LEER, .7)
    steg = y + .5 * h
    xs = [m + (i - 2.5) * 1.55 * g for i in range(6)]
    b.linie(''.join(f'M{n(x)} {n(y - .3 * h)}V{n(steg)}' for x in xs), MARINE, .5 * g, .45 * g)
    hals = y - .2 * h
    b.form(rechteck(m - 5.6 * g, kopf_u - 1, 11.2 * g, hals - kopf_u + 1), MARINE, VOLL)
    b.linie(''.join(f'M{n(m - 5.6 * g)} {n(kopf_u + (hals - kopf_u) * q)}h{n(11.2 * g)}' for q in (.16, .31, .45, .58, .7, .81, .91)), LAVENDEL, .55 * g, .5 * g, '#fff')
    for i in range(6):                                            # Kopf mit Wirbeln
        v = -1 if i < 3 else 1
        b.form(rechteck(m + v * 12.5 * g - 3.4 * g, oben + (4 + i % 3 * 7.4) * g, 6.8 * g, 4.4 * g), PAPIER, LEER, .7)
    b.form(vieleck((m - 5.6 * g, kopf_u), (m - 10 * g, oben + 22 * g), (m - 10 * g, oben + 4 * g), (m, oben), (m + 10 * g, oben + 4 * g), (m + 10 * g, oben + 22 * g), (m + 5.6 * g, kopf_u)), f, sw if b.sw else LEER, .8)
    for i, x in enumerate(xs):                                    # die äußeren Saiten enden an den unteren Wirbeln
        r = (2, 1, 0, 0, 1, 2)[i]
        wx, wy = m + (-1 if i < 3 else 1) * (6.6 - (2 - r) * 1.1) * g, oben + (6.2 + r * 7.4) * g
        b.linie(f'M{n(x)} {n(kopf_u)}L{n(wx)} {n(wy)}', PAPIER, .5 * g, .45 * g)
        b.form(kreis(wx, wy, 1.2 * g), PAPIER, VOLL, .1)
    for q in (.02, .27):                                          # Tonabnehmer
        b.form(rechteck(m - 9 * g, y + q * h, 18 * g, 6.4 * g), HIMBEER if f != HIMBEER else KOBALT, VOLL)
        b.linie(''.join(f'M{n(x)} {n(y + q * h)}v{n(6.4 * g)}' for x in xs), PAPIER, .5 * g, .45 * g, '#fff')
    b.linie(''.join(f'M{n(x)} {n(kopf_u)}V{n(hals)}' for x in xs), PAPIER, .45 * g, .4 * g, '#fff')
    b.form(rechteck(m - 8 * g, steg - 1.5 * g, 16 * g, 5 * g), MARINE, VOLL)
    for u, v in ((.62, .1), (.47, .3)):                           # Regler
        b.form(hochraute(*p(u, v), 3.4 * g, 4.4 * g), PAPIER, LEER, .7)


def gitarrenladen(b):
    # Fertigerzeugnis von Saitgig: E-Gitarren mit Rautenkorpus hängen im Laden an der Schiene, jede mit Preisschild
    b.form(rechteck(-2, 100, 214, 4), MARINE, VOLL)
    for m, f, sw in ((42, HIMBEER, linien(45, 2.4, .45)), (105, KOBALT, linien(90, 2.4, .45)), (168, PETROL, linien(0, 2.4, .45))):
        b.linie(f'M{m - 5} 104V116M{m + 5} 104V116', MARINE, 2, 1.6)
        gitarre(b, m, 208, 28.5, 42, .92, 108, f, sw)
        x = m + 20.5
        b.linie(f'M{m + 7} 126L{x} 142', MARINE, .9, .7)
        b.form(vieleck((x, 137), (x + 8, 145), (x + 8, 166), (x - 8, 166), (x - 8, 145)), PAPIER, LEER, .8)
        b.form(kreis(x, 143.4, 1.4), MARINE, VOLL); b.schrift(x, 161, '€', 14, HIMBEER)


def bewerbung(b):
    # Bewerbungsfotos in Rauten. Eine Person ist ausgewählt und trägt den Haken.
    a, h, mx, my = 31, 42, 105, 170
    def bild(x, y, grund, gsw, kleid, ksw, haut, haar, art, hsw=VOLL, ja=False):
        r = hochraute(x, y, a - 1.2, h - 1.6)
        b.form(r, grund, gsw, .8)
        def person():
            b.form(vieleck((x - 21, y + 40), (x - 21, y + 21), (x - 13, y + 11.5), (x + 13, y + 11.5), (x + 21, y + 21), (x + 21, y + 40)), kleid, ksw, .8)
            kopf(b, x, y - 3, 11, haut, haar, art, hsw)
        b.ausschnitt(r, person)
        b.linie(r[0], MARINE if ja else grund, 2.4 if ja else .1, 2.6 if ja else .8)
        if ja:
            b.form(hochraute(x + 19, y - 19, 12, 15), MARINE, VOLL)
            b.linie(f'M{x + 14} {y - 19}l4 4.6l7.4 -9.6', PAPIER, 2.4, 2.4, '#fff')
    P = PAPIER
    bild(mx - a, my - h, MINZE, LEER, PETROL, S90, 1, '#1f1a2b', 'locken'); bild(mx + a, my - h, LAVENDEL, LEER, KOBALT, PKT, 0, '#8a4b2d', 'bart', S0)
    bild(mx - 2 * a, my, '#f9c3b2', LEER, HIMBEER, S45, 4, P, 'dutt', LEER); bild(mx + 2 * a, my, '#f9c3b2', LEER, PETROL, S0, 3, '#1f1a2b', 'seite')
    bild(mx - a, my + h, LAVENDEL, LEER, APRIKOSE, LEER, 0, MARINE, 'kurz'); bild(mx + a, my + h, MINZE, LEER, HIMBEER, S90, 2, '#1f1a2b', 'lang')
    bild(mx, my, P, LEER, KOBALT, S135, 2, HIMBEER, 'tuch', S45, True)


def rautenfahne(b):
    # Bayerische Rautenfahne steht für den Staat. Das Unternehmen links gibt einen Teil seines Geldes dorthin.
    u = 246
    oben = b.oben + 6
    tuch = (f'M98 {oben}C122 {oben - 9} 146 {oben + 11} 198 {oben - 1}V{oben + 84}C146 {oben + 96} 122 {oben + 76} 98 {oben + 85}z', (98, oben - 6, 198, oben + 92))
    b.form(tuch, PAPIER, LEER, .8)
    def rauten():
        for i in range(6):
            for k in range(-1, 9):
                x, y = 98 + k * 16 - i * 5, oben - 4 + i * 20
                b.form(vieleck((x + 2.5, y - 10), (x + 8, y), (x - 2.5, y + 10), (x - 8, y)), KOBALT, linien(0, 1.25, .65), .5)
    b.ausschnitt(tuch, rauten)
    if b.sw: b.linie(tuch[0], MARINE, 1)
    b.form(rechteck(94, oben - 6, 4, u - oben + 6), MARINE, VOLL); b.form(hochraute(96, oben - 9, 4, 6), HIMBEER, VOLL)
    b.form(rechteck(20, 148, 10, 30), PETROL, S90, .8); b.form(rechteck(16, 176, 54, u - 176), PETROL, S90, .8); b.form(rechteck(12, 172, 62, 5), MARINE, VOLL)
    for x in (27, 43, 59):
        b.form(hochraute(x, 194, 6, 10), PAPIER, LEER); b.form(hochraute(x, 194, 2.4, 4), MARINE, VOLL)
    b.form(rechteck(35, 217, 16, 29), PAPIER, LEER)
    for i, z in enumerate((3, 5, 7, 4)):                          # Geldstapel am Fuß der Fahne
        for s in range(z):
            b.form(rechteck(104 + i * 23, u - 5.6 * (s + 1), 20, 5), (APRIKOSE, HIMBEER)[s % 2], (LEER, S90)[s % 2])
    for x, y in ((60, 152), (81, 150), (112, 205)):
        muenze(b, x, y, 8)
    b.form(rechteck(-2, u, 214, 12), MARINE, LEER)


# ---------- Reihe ----------
# Kennung: Klasse, Lernbereich, Titelzeilen (Wortlaut wie im Repo), Grund, Schrift, Motiv, Entwurf
REIHE = {
    '7II-1': ('7 II', 1, ['Wirtschaftliches', 'Handeln im privaten', 'Haushalt'], '#f7c9c4', TINTE, haushalt),
    '7II-2': ('7 II', 2, ['Wirtschaftliches', 'Handeln im', 'Unternehmen'], '#bfe0e8', TINTE, unternehmen),
    '7II-3': ('7 II', 3, ['Einführung in die', 'Geschäftsbuchführung'], '#ddd4f3', TINTE, waage),
    '7II-4': ('7 II', 4, ['Buchhalterische', 'Erfassung des', 'betrieblichen', 'Produktionsprozesses'], '#cfe3c4', TINTE, produktion),
    '7II-5': ('7 II', 5, ['Strukturierung der', 'Geschäftsbuchführung'], '#fad6c5', TINTE, struktur),
    '8II-1': ('8 II', 1, ['Vertiefte', 'Strukturierung der', 'Geschäftsbuchführung'], '#c3cff7', MARINE, kontenraute),
    '8II-2': ('8 II', 2, ['Beschaffung und Einsatz', 'von Werkstoffen'], '#f3c6e0', MARINE, kistenlager),
    '8II-3': ('8 II', 3, ['Aspekte des Marketings'], '#aee3e0', MARINE, mix),
    '8II-4': ('8 II', 4, ['Verkauf von', 'Fertigerzeugnissen'], '#fbc9bb', MARINE, gitarrenladen),
    '8II-5': ('8 II', 5, ['Personalbereich'], '#d5e9bf', MARINE, bewerbung),
    '8II-6': ('8 II', 6, ['Unternehmen und Staat'], '#c5e3f7', MARINE, rautenfahne),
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
ENTWURF = {k for k in REIHE if not k.startswith('9II-')}   # Hefte, die es noch nicht gibt


def zeichen(klasse, nr, form, zahl):
    """Zeichen oben rechts: Die Zahl ist der Lernbereich. Die Form ist ein roter Faden, keine feste Regel: 7 sind Dreiecke und Schrägen,
    8 aufrechte Rauten, 9 ist rund, 10 eckig."""
    j = int(klasse.split()[0])
    x, y = 182, 31
    f = {7: vieleck((x - 18, y + 14), (x, y - 17), (x + 18, y + 14)), 8: hochraute(x, y - 2.6, 14.5, 19.5), 10: rechteck(x - 12.5, y - 12.5, 25, 25)}.get(j, kreis(x, y, 14))
    return f'<path d="{f[0]}" fill="{form}"/><text x="{x}" y="{y + (10.6 if j == 7 else 3.3 if j == 8 else 5.9)}" text-anchor="middle" class="dbg" font-size="{15 if j == 7 else 17}" fill="{zahl}">{nr}</text>'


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
    b64 = lambda d: base64.b64encode((SCHRIFT / d).read_bytes()).decode()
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
    css, ziel = schrift_css(), HIER / 'ausgabe/deckblatt' if IM_REPO else HIER.parent / 'SVG'
    ziel.mkdir(parents=True, exist_ok=True)
    for k in REIHE:
        for art in ('farbe', 'sw'):
            (ziel / (dateiname(k, art) + '.svg')).write_text(svg(k, art, css), encoding='utf-8')
