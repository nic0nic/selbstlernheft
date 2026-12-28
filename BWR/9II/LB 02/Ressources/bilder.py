#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Erzeugt Grafiken für „Vor dem Kauf“ (fünf SVG) und „Kauf und Jahresende“ (monate-september.svg). Aufruf ohne Optionen."""
from pathlib import Path
Z=Path(__file__).resolve().parent
F='font-family="Arial,Helvetica,sans-serif"'
def de(n): return f'{n:,.0f}'.replace(',','.')
def T(x,y,s,g=13,a='middle',b=False,extra=''): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{g}"{" font-weight=%sbold%s"%(chr(34),chr(34)) if b else ""} {extra}>{s}</text>'
def L(x1,y1,x2,y2,w=1.0,c='#000',d='',extra=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray=%s{d}%s"%(chr(34),chr(34)) if d else ""} {extra}/>'
def svg(n,w,h,s): (Z/n).write_text(f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" {F}><defs><marker id="p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker><pattern id="s" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#fff"/><line x1="0" y1="0" x2="0" y2="8" stroke="#777" stroke-width="3"/></pattern></defs>{s}</svg>\n',encoding='utf-8')
BLAU='#1565c0'
def achsen(x0,y0,pw,ph,fein=None,xt='Jahre',yt='Restbuchwert in €',g=12):
    X=lambda j:x0+pw*j/5; Y=lambda v:y0-ph*v/80000
    s=''
    if fein:
        for k in range(0,80001,fein): s+=L(x0,Y(k),X(5),Y(k),.5,'#bbb')
    for v in range(0,80001,20000):
        s+=L(x0,Y(v),X(5),Y(v),.9,'#777')+T(x0-9,Y(v)+4,de(v),g,'end')
    for j in range(6): s+=L(X(j),y0,X(j),Y(80000),.6,'#999')+T(X(j),y0+4+g,j,g)
    s+=L(x0,y0,X(5)+14,y0,1.6,extra='marker-end="url(#p)"')+L(x0,y0,x0,Y(80000)-14,1.6,extra='marker-end="url(#p)"')
    s+=T(x0-g*4.4,Y(80000)-(30 if g>15 else 20),yt,g+.5,'start',True)+T(X(5)+14,y0+8+2*g,xt,g+.5,'end',True)
    return s,X,Y
def pkt(x,y,c='#000',extra=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{c}" {extra}/>'
# 1 Achsenkreuz zum Zeichnen
s,X,Y=achsen(62,262,290,222,4000,'Ende des Jahres')
s+=pkt(X(0),Y(80000))
s+=f'<g class="nur-lsg"><polyline points="{" ".join(f"{X(j):.1f},{Y(80000-16000*j):.1f}" for j in range(6))}" fill="none" stroke="{BLAU}" stroke-width="2.2"/>'+''.join(pkt(X(j),Y(80000-16000*j),BLAU) for j in range(1,6))+'</g>'
svg('restbuchwert-zeichnen.svg',376,298,s)
# 2 linear und degressiv
s,X,Y=achsen(64,250,434,210,None,'Ende des Jahres',g=14)
lin=[80000-16000*j for j in range(6)]; deg=[80000*.7**j for j in range(6)]
s+=f'<polyline points="{" ".join(f"{X(j):.1f},{Y(v):.1f}" for j,v in enumerate(lin))}" fill="none" stroke="#000" stroke-width="2.4"/>'+''.join(pkt(X(j),Y(v)) for j,v in enumerate(lin))
s+=f'<polyline points="{" ".join(f"{X(j):.1f},{Y(v):.1f}" for j,v in enumerate(deg))}" fill="none" stroke="#000" stroke-width="2.4" stroke-dasharray="8 5"/>'+''.join(f'<rect x="{X(j)-4.5:.1f}" y="{Y(v)-4.5:.1f}" width="9" height="9" fill="#fff" stroke="#000" stroke-width="1.8"/>' for j,v in enumerate(deg) if j)
def tag(x,y,t): return f'<rect x="{x-31:.1f}" y="{y-11:.1f}" width="62" height="17" fill="#fff"/>'+T(x,y+3,t,14)
# Abschreibungsbeträge der ersten drei Jahre
for j,(dx,dy) in enumerate([(-8,38),(-6,34),(-8,29)]):
    s+=tag((X(j)+X(j+1))/2+dx-4,Y((deg[j]+deg[j+1])/2)+dy,'– '+de(deg[j]-deg[j+1]))
s+=tag(X(.5)+42,Y(72000)-8,'– 16.000')+tag(X(1.5)+42,Y(56000)-8,'– 16.000')+tag(X(2.5)+42,Y(40000)-8,'– 16.000')
s+=L(515,96,551,96,2.4)+pkt(533,96)+T(557,100,'linear',14.5,'start',True)
s+=L(515,122,551,122,2.4,d='8 5')+f'<rect x="528.5" y="117.5" width="9" height="9" fill="#fff" stroke="#000" stroke-width="1.8"/>'+T(557,126,'degressiv',14.5,'start',True)+T(557,142,'ohne Wechsel',12.5,'start')
svg('linear-degressiv.svg',640,290,s)
# 3 Geld, das in der Fräse steckt
s,X,Y=achsen(76,206,276,152,None,'Jahre','Geld in der Fräse in €',g=16)
s+=L(X(0),Y(80000),X(5),Y(0),2.6)+pkt(X(0),Y(80000))+pkt(X(5),Y(0))
s+=L(X(2.5),Y(80000),X(2.5),Y(0),1.6,d='6 4')+T(X(2.5),Y(80000)-7,'halbe Zeit',16,'middle',True)
s+=f'<g class="nur-lsg">{L(X(0),Y(40000),X(2.5),Y(40000),2.4,BLAU,"6 4")}{pkt(X(2.5),Y(40000),BLAU)}</g>'
svg('gebundenes-geld.svg',376,250,s)
# 4 Balken: Anteil am Verkaufserlös
teile=[('Strom, Werkzeug,','Handarbeit',28800,''),('Abschreibung','',16000,'①'),('Wartung,','Versicherung',2400,''),('kalkulatorische','Zinsen',1600,'②'),('zusätzlicher','Gewinn',14400,'③')]
assert sum(t[2] for t in teile)==63200
W=600; x=10; s=L(10,30,10,22,1.4)+L(610,30,610,22,1.4)+L(10,22,610,22,1.4)+'<rect x="95" y="10" width="430" height="22" fill="#fff"/>'+T(310,27,'So viel zahlen die Kunden im Jahr für das Fräsen: 63.200,00 €',13,'middle',True)
ziel={2:372,3:482}
# Die beiden schmalen Teile sind zum Ausmalen breiter gezeichnet, als es ihrem Betrag entspricht
SCHMAL=36; rest=sum(t[2] for i,t in enumerate(teile) if i not in ziel)
for i,(a,b,v,k) in enumerate(teile):
    w=SCHMAL if i in ziel else (W-2*SCHMAL)*v/rest; m=x+w/2
    s+=f'<rect x="{x:.1f}" y="36" width="{w:.1f}" height="42" fill="#fff" stroke="#000" stroke-width="1.6"/>'
    if k: s+=f'<rect class="nur-lsg" x="{x:.1f}" y="36" width="{w:.1f}" height="42" fill="{BLAU}" fill-opacity=".3" stroke="#000" stroke-width="1.6"/>'
    betr=''  # Beträge berechnen die Schüler in 2.4.3 und 2.4.6
    if w>60:
        s+=T(m,54 if b else 62,a+('' if b else ''),12.5,'middle',True)+(T(m,70,b,12.5,'middle',True) if b else '')
        s+=T(m,95,betr,12.5) if betr else ''
    else:
        z=ziel[i]; s+=f'<path d="M{m:.1f},78 V88 L{z},98" fill="none" stroke="#000"/>'
        s+=T(z,111,a,12,'middle',True)+T(z,125,b,12,'middle',True)+T(z,139,betr,12)
    x+=w
s+=T(610,139,'Breiten nicht maßstäblich',10,'end')
svg('erloes-balken.svg',620,146,s)
# 5 Monatsfelder zum Ausmalen, Lösung ab September
s=''
for i,m in enumerate(['Jan','Feb','März','Apr','Mai','Juni','Juli','Aug','Sept','Okt','Nov','Dez']):
    x=4+52*i
    s+=f'<rect x="{x}" y="4" width="52" height="30" fill="#fff" stroke="#000" stroke-width="1.4"/>'
    if i>=8: s+=f'<rect class="nur-lsg" x="{x}" y="4" width="52" height="30" fill="{BLAU}" fill-opacity=".3" stroke="#000" stroke-width="1.4"/>'
    s+=T(x+26,24,m,13)
svg('monate-september.svg',632,38,s)
# Lackierkabine: Diagramm zum Ablesen, schmal neben den Fragen
x0,y0,dx,dy=58,158,24,14
X=lambda j:x0+dx*j; Y=lambda v:y0-dy*v/5000
s=''.join(L(x0,Y(v),X(9),Y(v),.6,'#bbb')+T(x0-7,Y(v)+4,de(v),11,'end') for v in range(0,45001,5000))
s+=''.join(L(X(j),y0,X(j),Y(45000),.6,'#bbb')+T(X(j),y0+14,j,11) for j in range(10))
s+=L(x0,y0,X(9)+9,y0,1.4)+L(x0,y0,x0,Y(45000)-9,1.4)+L(x0,Y(45000),X(9),y0,2)
s+=''.join(f'<circle cx="{X(j):.1f}" cy="{Y(45000-5000*j):.1f}" r="3.2" fill="#000"/>' for j in range(10))
s+=T(4,14,'Restbuchwert in €',12,'start',True)+T(X(9)+9,y0+30,'Ende des Jahres',12,'end',True)
svg('restbuchwert-lackierkabine.svg',290,192,s)
