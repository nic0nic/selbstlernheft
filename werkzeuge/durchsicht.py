#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Baut die Seite zum Durchsehen und Kommentieren: Konzepte 10 II, gebaute Hefte 9 II, dazu die dokumentierte Kritik.
Aufruf: python3 werkzeuge/durchsicht.py [Ziel.html]   (vorher die Hefte mit bauen.py bauen, Lernbereiche mit Z-Aufgaben
zusätzlich mit --z: Sie erscheinen hier mit allen Z-Aufgaben, gekennzeichnet)"""
import collections, datetime, html, json, re, subprocess, sys
from pathlib import Path

import zwischen

HIER = Path(__file__).resolve().parent
BWR = HIER.parent / 'BWR'
K10, K9 = BWR / '10II', BWR / '9II'
LB10 = {1: 'Periodenrichtige Erfolgsermittlung', 2: 'Abschluss und Auswertung', 3: 'Vollkostenrechnung', 4: 'Teilkostenrechnung'}
LB9 = {1: 'Unternehmensführung', 2: 'Anlagenbereich', 3: 'Finanzierung', 4: 'Kapitalanlage', 5: 'Forderungen'}
notizen = []


def md(t):
    # Nummerierte Punkte ab 2 direkt unter einem Absatz erkennt CommonMark sonst nicht als Liste
    t = re.sub(r'(?m)^(?! *(?:- |\d+\. |\|))( *\S.*)\n(?= *\d+\. )', r'\1\n\n', t)
    h = subprocess.run(['cmark-gfm', '-e', 'table', '-e', 'strikethrough', '--unsafe'], input=t, capture_output=True, text=True, check=True).stdout
    return re.sub(r'\[\[(.*?)\]\]', r'\1', h)


# LB 01, Abschnitt 1.5 am 25.12.2026 neu nummeriert: Kritik von vorher steht an der neuen Aufgabe
NEU_15 = {'1.5.2': 'Z 1.5.1', '1.5.11': '1.5', **{f'1.5.{n}': f'1.5.{n - 1}' for n in range(3, 11)}}


def notiz(dok, anker, quelle, status, titel, text, antwort='', suche='', art='kritik'):
    anker = NEU_15.get(anker, anker)
    notizen.append(dict(id=f'n{len(notizen)}', dok=dok, anker=anker, quelle=quelle, status=status, titel=titel,
                        html=md(text) if text else '', antwort=md(antwort) if antwort else '', suche=suche, art=art))


def lies(p):
    return p.read_text(encoding='utf-8')


def punkte(text, muster):
    """Zerlegt eine Kritik in Punkte. Gibt (Kennung, Überschrift der Gruppe, Text) zurück."""
    aus, gruppe, akt = [], '', None
    for z in text.split('\n'):
        if z.startswith('#') or z.strip() == '---':
            gruppe, akt = (z.lstrip('# ').strip() or gruppe), None
            continue
        m = re.match(muster, z)
        if m:
            akt = [m.group(1), gruppe, [z]]
            aus.append(akt)
        elif akt:
            akt[2].append(z)
    return [(a, g, '\n'.join(t).strip()) for a, g, t in aus]


def kopf(text):
    """Trennt den fetten Anfang als Titel ab."""
    m = re.match(r'(?:- )?\*\*(.+?)\*\*[ :]*(.*)', text, re.S)
    if not m:
        return '', text
    return m.group(1).strip().rstrip(':'), re.sub(r'(?m)^  (?=\S)', '', m.group(2)).strip()


# ---------- Klasse 10: Konzepte ----------
A = 'Auf einen Blick'
ZIEL10 = {
    1: ['10.1-brutto', '10.1-aufloesung', A, '10.1-rueckstellung', '10.1-brutto', '10.1-ara', '10.1-kompass', '10.1-kompass',
        '10.1-rueckstellung', 'Bauplan', A, '10.1-rueckstellung', '10.1-aufloesung', '10.1-ara', 'Voraussetzungen', 'Bauplan'],
    2: ['10.2-geschaeftsgang', '10.2-vergleichen', '10.2-geschaeftsgang', '10.2-geschaeftsgang', '10.2-abschluss', '10.2-aufbereiten',
        '10.2-kreditgespraech', '10.2-kreditgespraech', '10.2-vergleichen', '5.2 Saitgig', '10.2-anlagendeckung', '10.2-liquiditaet', 'Prüfung'],
    3: ['10.3-einzelkosten', '10.3-ergebnisse', '10.3-einzelkosten', '10.3-einzelkosten', 'Der Betriebsabrechnungsbogen',
        '10.3-bestandsveraenderung', '10.3-kosten-aufwand', '10.3-kosten-aufwand', '10.3-training', '10.3-kostenstellen', '10.3-bab',
        '10.3-bab', A, '10.3-bab', '10.3-selbstkosten-stueck', 'Der Betriebsabrechnungsbogen'],
    4: ['Zahlen, Schema', '10.4-programm', '10.4-betriebsergebnis', A, '10.4-zusatzauftrag', '10.4-kosten', '10.4-gewinnschwelle',
        '10.4-preisuntergrenze', '10.4-kosten', '10.4-zusatzauftrag', '10.4-kompass', '10.4-kosten', '10.4-zusatzauftrag',
        '10.4-eigenfertigung', '10.4-preisuntergrenze']}
WER10 = {1: ('Edda', 'Luisa'), 2: ('Bruno', 'Moritz'), 3: ('Marlene', 'Hanna'), 4: ('Till', 'Karl')}
# Sammelzeilen der Antworten („10, 11, 12“, „11 bis 15“): je Punkt nur der eigene Teil
TEIL10 = {
    (3, 10): 'Satz zum Unternehmerlohn in 6.2.', (3, 11): 'Eindeutige Frage in 6.3.', (3, 12): 'Namen der vier Summen beim Addieren.',
    (3, 14): 'Satz zur gleichen Stückzahl.', (3, 15): 'Nur 57,50 € je Stück im Heft.', (3, 16): 'Zeile „Werbung, Versand (Fracht, Karton)“.',
    (4, 11): 'Kompass und Zusammenfassung: „bei glattem Ergebnis eins mehr“.', (4, 12): 'Notenpulte statt Gitarrenständer.',
    (4, 13): 'Buchungssatz gestrichen.', (4, 14): '„Nach Abzug des Rabatts“.', (4, 15): 'Doppelte AP-Verweise gestrichen.'}
# Genaue Stelle im Abschnitt: Wörter, die nur an der Zielstelle stehen (Schlüssel: Punkt der Kritik, ('f', Frage) oder Titel des Hinweises)
SUCHE10 = {
    (1, 4): 'entstanden abweichen ankreuzen', (1, 5): 'feuerversicherung stellplatzmiete entscheiden', (1, 6): 'umsatzsteuer dreizeiler gebucht',
    (1, 7): 'rückstellung angenommen kolbinger', (1, 8): '1.100,00 kaputt monate', (1, 11): 'zusammenfassung obergrenze gedruckt',
    (1, 12): '10.02.2027 ausrichten kolbinger', (1, 13): 'gerichtskosten rechtsstreit umsatzsteuer verzichtet', (1, 14): 'vorher beide höher',
    (1, 15): 'aufloesung rueckstellung brutto', (1, 16): 'abschnittsanfang',
    (2, 1): 'abschnittsanfang', (2, 2): 'einzelunternehmen veröffentlichen beispielsätzen', (2, 4): 'ausgangsrechnung buchungssatz kontoauszug',
    (2, 6): 'kontenklassen langfristig abschnitt', (2, 8): 'langfristiges fremdkapital 120.000', (2, 9): 'trainingsziel durchschnitt erschließen',
    (2, 13): '18 25 33',
    (3, 1): '1.300.000,00 instrumente 1.300.000', (3, 4): 'unterscheiden berichtigen ankreuzen', (3, 8): 'abschnittsanfang',
    (3, 10): 'wortspeicher hilfsstoffe verteilung', (3, 14): 'wirtschaftlichkeitskontrolle auffälligste instrumente', (3, 15): 'normalen gewinn 22,50',
    (4, 6): 'maschinenstrom erklärsatz einzelne', (4, 7): 'gesamtkosten beschriften vergleichen', (4, 8): 'unternehmen fixkosten verteilen',
    (4, 9): 'ausgelastet unterschied preisliste', (4, 12): 'notenpulte fixkosten 2.700,00',
    ('f', 4): 'bestandsveränderung 1.234.300,00 1.300.000,00', ('f', 5): 'betriebsräume stellplatz reparatur',
    ('f', 6): 'verbindlichkeiten unbezahlte sicherer', ('f', 8): 'versicherungen prozentsätze anlagenwert',
    ('f', 9): 'fertigungsmaterial zusammenfassung fremdbauteile', ('f', 10): 'produktdatenblatt materialkosten reisegitarre überflüssige',
    ('f', 11): 'formelkasten 2.800,00 rechnung',
    'Grundlage der Verwaltungs- und Vertriebsgemeinkosten': 'bekommen bekannt 215,00', 'Übergang von LB 02 ist der schwächste': 'anbieten händler theresa',
    '100 % ausrechnen: einen Weg zuerst zeigen': 'zielverkaufspreis barverkaufspreis selbstkosten',
    'Variable Gemeinkosten nur bei der „Riff One“ aufschlüsseln': 'maschinen fracht karton', 'Gewinn aus LB 01 als Kontrolle nutzen': '100.000,00 ergänzen beträge',
    '„Gesamtkosten“ heißt in LB 03 und LB 04 nicht dasselbe': 'gesamtkosten beschriften vergleichen',
    'Kasten „Nur 34.000 €?“ in LB 03 und LB 04 gleich setzen': 'betriebsergebnis umsatzsteuer wortgleich'}


def antworten10(lb):
    t = lies(K10 / f'LB 0{lb}/Notes/Antwort auf Kritik.md')
    aus = collections.defaultdict(lambda: ['umgesetzt', []])
    gruppe = ''
    for z in t.split('\n'):
        if z.startswith('#') or re.match(r'\*\*Abweichend', z):
            gruppe = z
        if z.startswith('|'):
            f = [x.strip() for x in z.strip('|').split('|')]
            if not re.match(r'\d', f[0]):
                continue
            m = re.match(r'(\d+(?: bis \d+)?(?:, \d+)*)', f[0])
            nrn = [int(x) for x in re.findall(r'\d+', m.group(1))]
            if 'bis' in m.group(1):
                nrn = list(range(nrn[0], nrn[1] + 1))
            for n in nrn:
                if 'Teilweise' in gruppe or (len(f) > 2 and 'weitgehend' in f[1]):
                    aus[n][0] = 'teilweise'
                aus[n][1].append(f[-1] if len(f) < 3 or f[1] == 'übernommen' else f'{f[1]}: {f[2]}')
        m = re.match(r'- \*\*(?:Zu |Punkt )(\d+)', z)
        if m:
            aus[int(m.group(1))][0] = 'teilweise'
            aus[int(m.group(1))][1].append(z[2:])
    for (b, n), teil in TEIL10.items():
        if b == lb:
            aus[n][1][0] = teil
    return aus


for lb in LB10:
    krit, autor = WER10[lb]
    ant = antworten10(lb)
    teile = punkte(lies(K10 / f'LB 0{lb}/Notes/Kritik Konzept.md').split('**Nicht geprüft')[0], r'\*\*(\d+)\. ')
    assert len(teile) == len(ZIEL10[lb]), (lb, len(teile))
    for (nr, gruppe, text), ziel in zip(teile, ZIEL10[lb]):
        titel, rest = kopf(text)
        st, a = ant[int(nr)]
        assert a, (lb, nr)
        notiz(f'k10-{lb}', ziel, f'Kritik von {krit} · {gruppe}', st, re.sub(r'^\d+\. ', '', titel), rest,
              f'**Antwort ({autor}):** ' + '\n\n'.join(a), suche=SUCHE10.get((lb, int(nr)), titel + ' ' + ' '.join(a)))

ue = lies(K10 / 'Überblick.md')
fragen = {int(m[1]): (m[3].strip(), m[4].strip()) for m in re.finditer(r'(?m)^\| (\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$', ue.split('## Zur Freigabe')[1].split('## Umfang')[0])}
ORT = {1: (4, '10.4-programm'), 2: (2, '5.4 Bilanz'), 3: (2, '10.2-geschaeftsgang'), 4: (3, 'Gliederungen im Vergleich'), 5: (1, '10.1-brutto'),
       6: (1, '10.1-kompass'), 7: (2, '10.2-vergleichen'), 8: (3, '10.3-bab'), 9: (3, 'Weitere Regeln'), 10: (3, '10.3-selbstkosten-stueck'),
       11: (4, '10.4-eigenfertigung'), 12: (0, 'Zur Freigabe'), 13: (0, 'Zur Freigabe')}
assert sorted(fragen) == sorted(ORT), sorted(fragen)
for nr, (frage, vorschlag) in fragen.items():
    lb, ziel = ORT[nr]
    notiz(f'k10-{lb}' if lb else 'k10-ue', ziel, f'Frage {nr} an dich' + (' · wichtig vor dem Bau' if nr < 5 else ''), 'offen', frage, '',
          f'**Vorschlag:** {vorschlag}', suche=SUCHE10.get(('f', nr), frage), art='frage')
for lb, ziel, titel, text in [
    (3, '10.3-selbstkosten-stueck', 'Grundlage der Verwaltungs- und Vertriebsgemeinkosten', 'Der Abschnitt setzt nur die Zuschlagssätze voraus. Vor die Rechnung gehört ein Satz mit der Grundlage.'),
    (3, '10.3-einzelkosten', 'Übergang von LB 02 ist der schwächste', 'Vorschlag für den Einstieg: „Der Kredit ist zugesagt. Jetzt muss jede Gitarre genug einbringen.“'),
    (3, '10.3-angebotspreis', '100 % ausrechnen: einen Weg zuerst zeigen', 'LB 03 teilt einmal durch 1,10 und rechnet einmal „: 80 · 100“.'),
    (4, '10.4-kosten', 'Variable Gemeinkosten nur bei der „Riff One“ aufschlüsseln', 'Je Stück sind es 35, 35 und 20 €. Sonst fragt jemand nach den 20 € beim „Tiefgang“.'),
    (2, '10.2-abschluss', 'Gewinn aus LB 01 als Kontrolle nutzen', '„Kennst du die Zahl aus LB 01?“'),
    (4, '10.4-gewinnschwelle', '„Gesamtkosten“ heißt in LB 03 und LB 04 nicht dasselbe', 'In LB 03 sind es die Selbstkosten des Umsatzes, in LB 04 fixe und variable Kosten zusammen. Beim Bau mit einem Satz erklären.'),
    (4, '10.4-zusatzauftrag', 'Kasten „Nur 34.000 €?“ in LB 03 und LB 04 gleich setzen', 'Er steht in beiden Konzepten mit gleichem Inhalt. Beim Bau denselben Text verwenden.')]:
    notiz(f'k10-{lb}', ziel, 'Abgleich von Johanna · beim Bau beachten', 'offen', titel, text, suche=SUCHE10[titel], art='kritik')

# ---------- Klasse 9: Hefte ----------
AP = re.compile(r'(?:AP )?20\d\d (?:HT|NT)(?: \d+(?:\.\d+)*(?: [A-Z]\b)?(?:,? (?:und |bis )?(?=\d+\.\d))?)*')
NR = re.compile(r'(?<![\d.,–])([1-5])\.([1-9]\d?)(?:\.([1-9]\d?))?(?!\d|,\d|\.\d)')


def stellen(text, lb=None):
    t = re.sub(r'§ ?\d[^ ]*|\{\{.*?\}\}|\d\d\.\d\d\.', ' ', AP.sub(' ', text))
    return ['.'.join(x for x in m.groups() if x) for m in NR.finditer(t) if lb is None or m[1] == str(lb)]


def dok9(nr):
    lb, ab = nr.split('.')[:2]
    return f'h9-{lb}-p' if nr.startswith(PRUEF[lb] + '.') or f'{lb}.{ab}' == PRUEF[lb] else f'h9-{lb}'


PRUEF = {'1': '1.8', '2': '2.13', '3': '3.12', '4': '4.8', '5': '5.7'}
GUT = re.compile(r'^(Muss|Sollte|Kann|Fehler|Klein|Blockiert|Stört|Hier |Das hat|Merkkästen, die|Antwort steht|Die Antwort|Warum, und|Verstehe|Punkte|LB 0\d)')
AB, OFF, TEIL = 'abgelehnt', 'offen', 'teilweise'
# Abweichungen von „umgesetzt“, aus den Antworten und Umsetzungsberichten übertragen
ANDERS = {
    'Abgleich der fertigen Hefte': {'K3': (TEIL, 'Im Merkkasten 5.2 steht der Bruch, in der Zusammenfassung von LB 05 noch die alte Schreibweise in einer Zeile.')},
    'Lernsicht LB 01 und 02': {'2-8': (AB, '① wird in 2.5.4 noch gebraucht. b) ließe sich auf Wunsch ohne Folgen streichen.')},
    'Lernsicht LB 03 bis 05': {'C5': (AB, 'Unverändert, weil die AP genau diese Falle stellt. Lösung 5.4.10 erklärt den Fehler bereits.'),
        'A8': ('umgesetzt', 'Als Sachsatz formuliert, Hilfe b) angepasst.'), 'A10': ('umgesetzt', 'Ohne Betrag, er wäre die Lösung von 3.8.1. Verweis auf die eigene Tabelle.'),
        'A11': ('umgesetzt', 'Ohne „Oben steht immer Z · 100 · 360“, das wäre die halbe Lösung.'), 'B3': ('umgesetzt', 'Steht in Hilfe 4.5.4 und im Merkkasten nach 4.5.9.')},
    'Kritik Prüfungen LB 01 und 02': {'S5': (TEIL, 'Die Zeit bleibt bei 60 Minuten. Der Satz zu fehlenden Ergebnissen steht in beiden Kopfkästen.')},
    'Kritik Prüfungen LB 03 bis 05': {'K7': (AB, 'Entfällt, weil 4.8.21 ersetzt ist.'), 
        'K1': ('umgesetzt', '3.12.14 zeigt jetzt `2800 BK`, 4.8.21 ist eine Rechnung zum Goldpreis.')},
    'LB 01 Kritik Heft fachlich': {'K4': (AB, 'Zweites Wort für dieselbe Zeile, wird sonst nirgends gebraucht.'), 'K5': (AB, 'Entfällt: Die Buchungssätze stehen nicht mehr im Merkkasten, in der Zusammenfassung ist das Konto dabei.')},
    'LB 01 Kritik Heft Führung Schülersicht': {'So arbeitest du, QR-Code': (OFF, 'Gilt für alle Bereiche (vorspann.md). Dort steht weiter „neben der Aufgabe“.'), '1.2.2 und 1.2.3': (TEIL, 'Eine Doppelseite passt nicht ohne Leerraum. Beide Aufträge verweisen jetzt auf das Organigramm in 1.2.1.'),
        '1.4.2': (AB, 'Die Aufgabe führt auf die drei Begriffe hin, dafür genügt das.'), 'Organigramm 1.2.3': (AB, 'Nur ein optischer Eindruck, fachlich eindeutig.')},
    'LB 02 Kritik Heft 2.5 bis 2.12 Schülersicht': {'Halb leere Seiten': (AB, 'Bleibt. In der HTML-Auswahl lassen sich Umbrüche ändern.'), 'Sehr voll': (AB, 'Bleibt. In der HTML-Auswahl lassen sich Umbrüche ändern.')},
    'LB 02 Kritik Heft Vor dem Kauf Schülersicht': {'2.1.5': (AB, 'Die Zuordnung ist trotzdem sinnvoll, ein vierter Zettel kostet Platz.'), 'S. 7, 8, 10': (OFF, 'Die nächsten Aufgaben sind zu hoch für den freien Platz.'),
        '2.3.4 (S. 8) und 2.3.5 (S. 9)': (TEIL, 'Der Merkkasten bleibt. 2.3.4 b) fragt jetzt, warum der Satz sinkt.'),
        '2.4.7 b, 2.4.8 (S. 13)': (TEIL, 'Der Merkkasten bleibt auf der Seite, nennt aber die drei Teile des Rückflusses und die weiteren Gründe nicht mehr.')},
    'LB 03 Kritik Heft 3.1 bis 3.7 fachlich': {'S4': ('umgesetzt', 'Ging an die Werkzeuge. Im aktuellen Lösungs-PDF stehen Überschrift und Tabelle zusammen.'), 'K3': (AB, 'So im Konzept festgelegt, verschiedene Angebote.'), 'K4': (AB, 'Abschnitte sind einzeln wählbar.')},
    'LB 03 Kritik Heft 3.8 bis 3.11 fachlich': {'K2': ('umgesetzt', 'bauen.py setzt inzwischen ein festes Leerzeichen vor „%“.')},
    'LB 03 Kritik Heft Schülersicht': {'3.4.2 b (S. 10)': (TEIL, 'Nur bei 3.6 gelöst (neue Seite). Sonst bräuchte es eine Seite mehr.'), '3.1.4 (S. 2)': (AB, 'Ginge nur mit einer zusätzlichen Seite, dafür gibt es die Option zum Verschieben.'),
        '3.4.5 (S. 11)': (AB, 'Ginge nur mit einer zusätzlichen Seite.'), '3.7.3 bis 3.7.5 (S. 20)': (AB, 'Ginge nur mit einer zusätzlichen Seite.'), '3.8.3 (S. 24)': (AB, 'Ginge nur mit einer zusätzlichen Seite.'),
        '3.5': (AB, '3.5.3 bleibt, so geplant.'), 'Halb leere Seiten': (AB, 'Durch den Umbruch bedingt.'), 'Wiederholung': (AB, 'So geplant.')},
    'LB 04 Kritik Heft Schülersicht': {'9': (AB, 'Nur ein Satz, stört die Rechnung nicht.'), '10': (AB, 'Der Kasten sichert das Ergebnis.')},
    'LB 05 Kritik Heft Schülersicht': {'1': (TEIL, 'Die Aufgabe bleibt mit Nummer, ist aber als Zusatz gekennzeichnet.'), '4': (TEIL, 'Verzugsbeginn, Bundesanzeiger und später die Insolvenzfolgen ergänzt. Die Zinsformel passt nicht mehr auf die Seite.'),
        '6': (AB, 'Im Konzept so festgelegt und in Schema und Buchungssatz einheitlich.')}}
NEU_NR = {'1.6.6': '1.6.7', '1.6.7': '1.6.6', '1.7.13': '1.7.12', '1.7.16': '1.7.13', '1.7.17': '1.7.14', '1.7.12': '1.7', '1.7.14': '1.7', '1.7.15': '1.7', '1.6.8': '1.6.8'}
# Kein Kritikpunkt (Lob, Ergebnis, Hinweis nur zum Konzept)
WEG9 = {('LB 01 Kritik Heft Führung fachlich', 'Ergebnis'), ('LB 05 Kritik Heft fachlich', 'Hinweis ohne Änderung am Heft')} | {
    ('LB 02 Kritik Heft 2.5 bis 2.12 Schülersicht', s) for s in ('2.7', '2.9', '2.10', '2.12')} | {
    ('LB 03 Kritik Heft Schülersicht', s) for s in ('3.6', '3.9', 'Empfehlung am Ende (3.11)', 'Rolle')}
# Stelle von Hand, wo die erste Nummer im Text nicht die richtige ist
ORT9 = {(name, s): nr for name, d in {
    'Abgleich der fertigen Hefte': {'F3': '3.7', 'S1': '3.1', 'S3': '4.1.3', 'S4': '4.1', 'S5': '4.2', 'S8': '4.1', 'K1': '4.2.7', 'K2': '4.4', 'K4': '5.2', 'K5': '5.2'},
    'Gegenlesen der Korrekturen': {'K1': '5.1'},
    'Lernsicht LB 01 und 02': {'1-10': '1.4', '1-11': '1.1', '1-15': '1.2', '1-16': '1.7', '2-9': '2.1', '2-10': '2.2', '2-11': '2.4', '2-12': '2.12', '2-13': '2.2'},
    'Lernsicht LB 03 bis 05': {'A6': '3.2', 'B5': '4.2', 'C8': '5.3'},
    'Kritik Prüfungen LB 01 und 02': {'S5': '1.8'},
    'Kritik Prüfungen LB 03 bis 05': {'S8': '3.12', 'K8': '3.12', 'N1': '3.12.14', 'N2': '3.12'},
    'LB 01 Kritik Heft Führung Schülersicht': {'So arbeitest du, QR-Code': '1.1'},
    'LB 01 Kritik Heft Schülersicht': {'„Heft“': '1.5'},
    'LB 02 Kritik Heft 2.5 bis 2.12 Schülersicht': {'Halb leere Seiten': '2.8', 'Sehr voll': '2.11'},
    'LB 02 Kritik Heft 2.5 bis 2.12 fachlich': {'S3': '2.10'},
    'LB 02 Kritik Heft Vor dem Kauf Schülersicht': {'S. 7, 8, 10': '2.3'},
    'LB 03 Kritik Heft 3.1 bis 3.7 fachlich': {'K3': '3.7', 'K5': '3.6.11'},
    'LB 03 Kritik Heft Schülersicht': {'3.5': '3.5.3', 'Halb leere Seiten': '3.6'},
    'LB 04 Kritik Heft fachlich': {'S2': '4.4', 'K1': '4.4'},
    'LB 04 Kritik Heft Schülersicht': {'11': '4.5'},
    'LB 05 Kritik Heft fachlich': {'K1': '5.2', 'K3': '5.5'},
    'LB 05 Kritik Heft Schülersicht': {'5': '5.4'}}.items() for s, nr in d.items()}
benutzt = set()
ohne = []


def kritik9(p, name, lb=None, feste=None):
    t = lies(p)
    if 'Kritik' not in name:
        t = t.split('\n## Umgesetzt')[0]
    t = re.sub(r'\n## Umgesetzt.*?(?=\n## Nachprüfung|\Z)', '\n', t, flags=re.S)
    t = re.sub(r'(?m)^### (\d+\. .+)$', r'**\1**', t)
    wer = re.search(r'\b(Viktor|Emma|Noah|Ines|Helene)\b', t)
    wer = wer[1] if wer else 'Gegenlesen'
    lbn, muster = lb, r'(?:- |\d+\. )?\*\*(.+?)\*\*'
    for kenn, gruppe, text in punkte(t, muster):
        if 'Lernsicht LB 01' in name:   # Gruppe LB 01 / LB 02 aus der Lage im Text
            lbn = 1 if t.index(text[:60]) < t.index('\n## LB 02') else 2
        roh = re.sub(r'^\d+\. ', '', text)
        text = text if not re.match(r'\d+\. \*\*', text) else roh
        m = re.match(r'([FSKMNABC]?\d+)(?: ·|\.(?!\d)| \(klein\))', kenn)
        vorn = re.match(r'(\d+)\. \*\*', text)
        kurz = m[1] if m else re.match(r'(\d+)\. ', text)[1] if re.match(r'\d+\. ', text) else kenn.strip().rstrip(':.')
        if kurz == kenn.strip().rstrip(':.') and (len(kenn) > 90 or not GUT.match(gruppe)):
            continue
        if not GUT.match(gruppe) and not re.match(r'[FSKMNABC]\d', kurz):
            continue
        if re.match(r'(Alt|Neu|Rechnungen|Andere Antworten|Urteil)', kurz) or re.match(r'\*\*(Alt|Neu)', text):
            continue
        nrn = stellen(text.split('\n')[0], lbn) or stellen(text, lbn) or ([f'{m2[1]}.{int(m2[2])}'] if (m2 := re.search(r'9\.([1-5])\.(\d+)-', text)) else [])
        if 'LB 01 Kritik Heft ' in name and 'Führung' not in name:
            nrn = [NEU_NR.get(n, n) for n in nrn]
        schl = f'{lbn}-{kurz}' if 'Lernsicht LB 01' in name else kurz
        if (name, schl) in WEG9:
            benutzt.add((name, schl))
            continue
        if (name, schl) in ORT9:
            nrn = [ORT9[name, schl]]
            benutzt.add((name, schl))
        st, warum = ANDERS.get(name, {}).get(schl, ('umgesetzt', ''))
        if schl in ANDERS.get(name, {}):
            benutzt.add((name, schl))
        titel, rest = kopf(text)
        titel = re.sub(r'^(?:[FSKMNABC]?\d+)(?: · |\. )', '', titel).strip().rstrip('.')
        if not nrn:
            ohne.append((name, kurz))
            nrn = [f'{lbn}.0'] if lbn else ['1.0']
        rest = rest if rest else ''
        notiz(dok9(nrn[0]), nrn[0], f'{wer} · {name.replace("LB 0", "LB ")}', st, titel.replace('**', '').replace('`', ''), rest, warum, art='kritik')


G = K9 / 'Notes Gesamt'
for n in ['Abgleich der fertigen Hefte', 'Gegenlesen der Korrekturen', 'Schlussprüfung LB 01 und 02', 'Schlussprüfung LB 03 bis 05', 'Lernsicht LB 01 und 02',
          'Lernsicht LB 03 bis 05', 'Kritik Prüfungen LB 01 und 02', 'Kritik Prüfungen LB 03 bis 05']:
    kritik9(G / f'{n}.md', n)
for lb in LB9:
    for p in sorted((K9 / f'LB 0{lb}/Notes').glob('Kritik Heft*.md')):
        kritik9(p, f'LB 0{lb} {p.stem}', lb)
for name, d in ANDERS.items():
    for s in d:
        if (name, s) not in benutzt:
            print('! Abweichung ohne Punkt:', name, s)
for k in sorted((set(ORT9) | WEG9) - benutzt):
    print('! Ort/Auslassung ohne Punkt:', *k)

# Punkte, die das Zerlegen nicht erkennt (Nachprüfungen und Sätze ohne fetten Anfang)
for nr, quelle, status, titel, text, warum in [
    ('1.7.2', 'Viktor · LB 1 Kritik Heft fachlich, Nachprüfung', 'umgesetzt', 'Lösung 1.7.2 verrät 1.7.3 bis 1.7.5',
     'Sie zeigte das fertig abgeschlossene Konto mit Saldo, Gegenkonto und Summen.', 'Das fertige Konto steht jetzt in Lösung 1.7.5.'),
    ('1.7.5', 'Viktor · LB 1 Kritik Heft fachlich, Nachprüfung', 'umgesetzt', 'Welche Summen gehören unter das Konto?',
     'Klarer: „Zähle dann jede Seite zusammen. Beide Summen müssen gleich sein.“', ''),
    ('1.7.6', 'Viktor · LB 1 Kritik Heft fachlich, Nachprüfung', 'umgesetzt', 'Der Auftrag nennt die Summenfelder nicht',
     'Ergänzen: „Schreibe unter beide Seiten die Summe.“', ''),
    ('1.5.7', 'Viktor · LB 1 Kritik Heft fachlich', 'umgesetzt', 'Zu viele fremde Betriebe',
     'Vorgegeben ist „immer Saitgig“, mehrere Aufgaben nutzten andere Betriebe ohne Begründung im Konzept.', 'Nur Musikladen, Tonstudio und der Laden von Emils Schwester bleiben.'),
    ('1.4.1', 'Viktor · LB 1 Kritik Heft Führung fachlich, Nachprüfung 2', 'offen', 'Abmachungen und Aufgabe 1.4.1 stehen auf verschiedenen Seiten',
     'Man muss blättern. Vorschlag: 1.4 auf einer neuen Seite beginnen.', 'Im PDF vom 25.12. stehen die Abmachungen noch auf S. 11, die Aufgabe auf S. 12.'),
    ('3.3.1', 'Emma · LB 3 Kritik Heft Schülersicht', 'abgelehnt', 'Der Kasten unter 3.3.1 erklärt Einlage und Beteiligung',
     'Die Antwort ist sichtbar, während man überlegt.', 'Der Satz wird an der Stelle gebraucht.'),
    ('3.10.3', 'Emma · LB 3 Kritik Heft Schülersicht', 'abgelehnt', 'Der Satz über 3.10.3 b) ist schon die Antwort', '', 'Der Satz wird an der Stelle gebraucht.')]:
    notiz(dok9(nr), nr, quelle, status, titel, text, warum)

for nr, titel, text in [
    ('4.5', 'Ist das Kursdiagramm in AP 2024 NT 2.3 abgedruckt?', 'Kann man dort den Kurs 8,00 € am 16. Februar ablesen? Wenn nicht, entfallen die Verweise auf 2.4 (bei 4.5) und 2.5 (bei 4.6).'),
    ('1.8', 'Reicht die Zeit für die Prüfungen?', '60 bis 65 Minuten sind geschätzt, nicht mit Schülern erprobt. Das gilt für alle fünf Prüfungen.'),
    ('1.8', 'Prüfung als echter Leistungsnachweis?', 'Die Lösungen sind online vorbereitet. Wer eine Prüfung wirklich schreiben will, muss ihre Nummer vorher herausnehmen lassen.'),
    ('5.5', 'Factoring-Gebühr zweimal berechnen (3.10.5 und 5.5.1)?', '**Umgesetzt ist der Vorschlag:** so lassen, weil LB 05 auch ohne LB 03 geht. Bei Bedarf widersprechen.'),
    ('3.11', 'AP 2023 NT 3.2.5 steht in keinem Heft', 'Der Lösungsvorschlag schreibt vom Auszahlungsbetrag des Darlehens ab. **Umgesetzt ist der Vorschlag:** weglassen. Bei Bedarf widersprechen.')]:
    notiz(dok9(nr), nr, 'Frage an dich', 'offen', titel, text, art='frage')

# ---------- Dokumente ----------
jahr = datetime.date.today().year


def jahre(h):
    return re.sub(r'\{\{GJ([+-]\d+)?\}\}', lambda m: str(jahr + int(m[1] or 0)), h)


def kapitel_md(p, dok):
    """Markdown -> HTML mit Ankern an den Überschriften."""
    h = md(jahre(lies(p)))
    nav = []

    def f(m):
        i = f'{dok}-u{len(nav)}'
        nav.append(dict(id=i, ebene=int(m[1]), text=html.unescape(re.sub('<.*?>', '', m[2]))))
        return f'<h{m[1]} id="{i}">{m[2]}</h{m[1]}>'
    return re.sub(r'<h([1-3])>(.*?)</h\1>', f, h, flags=re.S), nav


def ohne_deckblatt(h):
    """Das Deckblatt gehört nicht zum Durchsehen (Schrift und Bild machen die Seite nur groß)."""
    return re.sub(r'<div class="deckblatt">.*?</svg></div>', '', h, flags=re.S)


def heft(p, dok, loesung=False, merkblatt=False):
    h = kennzeichnen(lies(p))
    k = h[re.search(r'<body[^>]*>', h).end():h.index('</body>')]
    k = ohne_deckblatt(k)
    k = re.sub(r'<svg([^>]*crispEdges[^>]*)>.*?</svg>', r'<svg\1><rect width="29" height="29" fill="#ddd"/></svg>', k, flags=re.S)
    nav = []

    def f(m):
        i = f'{dok}-u{len(nav)}'
        nav.append(dict(id=i, ebene=2, text=html.unescape(re.sub('<.*?>', '', re.sub(r'<span class="kn".*?</span>', '', m[2]))).strip()))
        return f'<{m[1]} id="{i}">{m[2]}</{m[1].split()[0]}>'
    k = re.sub(r'<(h2 class="kap")>(.*?)</h2>' if not (loesung or merkblatt) else r'<(h1)>(.*?)</h1>', f, k, flags=re.S)
    if len(nav) < 2:
        nav = []
    # Eigene Hülle: Regeln wie „.s .a“ (Lücken unsichtbar) greifen nur unterhalb von .heft
    return f'<div class="{"l" if loesung else "s"}">{k}</div>', nav


def kennzeichnen(h):
    """Klasse zmark an Z-Aufgaben und Z-Teilen, das Aussehen steht in durchsicht.html. Der Text bleibt gleich, daran hängen die Kommentare."""
    h = re.sub(r'<div class="(task[^"]*)"([^>]*)>(?=<b class="tn z">)', r'<div class="\1 zmark"\2>', h)
    h = re.sub(r'<h3 class="h3([^"]*)"([^>]*)>(?=(?:Hilfe|Lösung) Z[ \u00a0])', r'<h3 class="h3\1 zmark"\2>', h)
    h = re.sub(rf'<b>(?={zwischen.ZT}\)</b>)', '<b class="zmark">', h)
    return re.sub(rf'<td>(?={zwischen.ZT}\))', '<td class="zmark">', h)


def ausgabe(lb):
    """Mit Z-Aufgaben gebaute Fassung, wenn der Lernbereich welche hat und sie aktuell ist"""
    a, quellen = K9 / f'LB 0{lb}/Heft/Ausgabe', list((K9 / f'LB 0{lb}/Heft').glob('*/*.md'))
    if not any(zwischen.liste(lies(p), '') for p in quellen):
        return a
    z = a / f'Z/html/LB 0{lb} Heft.html'
    if not z.exists() or z.stat().st_mtime < max(p.stat().st_mtime for p in quellen):
        sys.exit(f'LB {lb} hat Z-Aufgaben: zuerst bauen.py --lb {lb} --z laufen lassen.')
    return a / 'Z'


doks, inhalt = [], {}


def dazu(i, klasse, lb, titel, art, paar):
    inhalt[i] = paar[0]
    doks.append(dict(id=i, klasse=klasse, lb=lb, titel=titel, art=art, nav=paar[1]))


dazu('k10-ue', '10 II', 'Überblick', 'Überblick und Entscheidungen', 'md', kapitel_md(K10 / 'Überblick.md', 'k10-ue'))
for lb, t in LB10.items():
    dazu(f'k10-{lb}', '10 II', f'LB {lb} {t}', 'Konzept', 'md', kapitel_md(K10 / f'LB 0{lb}/Konzept.md', f'k10-{lb}'))
for lb, t in LB9.items():
    a, n, az = K9 / f'LB 0{lb}/Heft/Ausgabe', f'LB 0{lb}', ausgabe(lb)
    dazu(f'h9-{lb}', '9 II', f'LB {lb} {t}', 'Heft', 's', heft(az / f'html/{n} Heft.html', f'h9-{lb}'))
    if json.loads(lies(K9 / f'LB 0{lb}/Heft/bereiche.json')).get('merkblaetter'):
        dazu(f'h9-{lb}-m', '9 II', f'LB {lb} {t}', 'Merkblätter', 's', heft(az / f'html/{n} Merkblätter.html', f'h9-{lb}-m', merkblatt=True))
    dazu(f'h9-{lb}-l', '9 II', f'LB {lb} {t}', 'Hilfen und Lösungen', 'l', heft(az / f'html/{n} Hilfen und Lösungen.html', f'h9-{lb}-l', True))
    dazu(f'h9-{lb}-p', '9 II', f'LB {lb} {t}', 'Prüfung', 's', heft(a / f'Prüfung/html/{n} Heft.html', f'h9-{lb}-p'))
    dazu(f'h9-{lb}-pl', '9 II', f'LB {lb} {t}', 'Prüfung: Lösungen', 'l', heft(a / f'Prüfung/html/{n} Hilfen und Lösungen.html', f'h9-{lb}-pl', True))

roh = re.sub(r'@font-face\{[^}]*\}', '', ohne_deckblatt(lies(K9 / 'LB 03/Heft/Ausgabe/html/LB 03 Heft.html')))
css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', roh, re.S))
css = re.sub(r'@page\s*\{[^}]*\}', '', css)
css = re.sub(r'@media print\s*\{(?:[^{}]*\{[^}]*\})*[^{}]*\}', '', css)
css = re.sub(r'(?m)(^|[},])\s*(?:html|body)(?=[{.\s])', r'\1&', css)
for n in notizen:
    n['html'], n['antwort'], n['titel'] = jahre(n['html']), jahre(n['antwort']), jahre(n['titel'])

# Antworten auf Kommentare der Lehrkraft: {Kommentar-ID: [Status, Text, Zeit]}, liegt nicht im Repo
antw = HIER / 'ausgabe/antworten.json'
antworten = json.loads(lies(antw)) if antw.exists() else {}
daten = json.dumps(dict(antworten=antworten, stand=datetime.date.today().strftime('%d.%m.%Y'), doks=doks, notizen=notizen), ensure_ascii=False).replace('</', '<\\/')
vorlagen = '\n'.join(f'<template id="t-{i}">{h}</template>' for i, h in inhalt.items())
seite = lies(HIER / 'durchsicht.html').replace('/*HEFTCSS*/', css).replace('/*DATEN*/', daten).replace('<!--VORLAGEN-->', vorlagen)
ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else HIER / 'ausgabe/Durchsicht.html'
ziel.write_text(seite, encoding='utf-8')
print(ziel, len(seite) // 1024, 'KB', len(notizen), 'Notizen', collections.Counter((n['dok'][:3], n['status']) for n in notizen))
print('ohne Nummer:', ohne)
