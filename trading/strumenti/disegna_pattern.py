#!/usr/bin/env python3
"""Genera i disegni SVG dei pattern di candele usati nelle lezioni (trading/lezioni/img/).
Ogni disegno: 3 candele di contesto (sbiadite) che mostrano il trend precedente + il pattern evidenziato.
Uso: python3 trading/strumenti/disegna_pattern.py
"""
import os

VERDE, ROSSO, BORDO = "#16a34a", "#dc2626", "#2563eb"
OUT = os.path.join(os.path.dirname(__file__), "..", "lezioni", "img")


def mirror(cs):
    return [(100 - o, 100 - l, 100 - h, 100 - c) for o, h, l, c in cs]


P = {}
# --- rialzisti (contesto: discesa)
P["martello"] = ("down", [(50, 52.3, 40, 52)])
P["martello-invertito"] = ("down", [(42, 54, 41.7, 44)])
P["doji-libellula"] = ("down", [(50, 50.4, 40, 50)])
P["engulfing-rialzista"] = ("down", [(50, 51, 46, 47), (46, 54, 45, 53)])
P["piercing-line"] = ("down", [(56, 57, 45, 46), (44, 53, 43, 52)])
P["harami-rialzista"] = ("down", [(58, 59, 43, 44), (47, 52, 46, 51)])
P["fondo-pinzetta"] = ("down", [(52, 53, 42, 45), (45, 51, 42, 50)])
P["morning-star"] = ("down", [(60, 61, 48, 49), (46, 47.5, 44, 45.5), (48, 59, 47, 58)])
P["morning-star-doji"] = ("down", [(60, 61, 48, 49), (45.5, 47, 44, 45.6), (48, 59, 47, 58)])
P["tre-interni-rialzisti"] = ("down", [(60, 61, 44, 45), (47, 53, 46, 52), (52, 63, 51, 62)])
P["tre-esterni-rialzisti"] = ("down", [(52, 53, 47, 48), (47, 56, 46, 55), (55, 61, 54, 60)])
# --- ribassisti (contesto: salita)
P["impiccato"] = ("up", [(52, 52.3, 40, 50)])
P["stella-cadente"] = ("up", [(52, 62, 49.7, 50)])
P["doji-lapide"] = ("up", [(50, 60, 49.6, 50)])
P["engulfing-ribassista"] = ("up", mirror(P["engulfing-rialzista"][1]))
P["copertura-nuvolosa"] = ("up", [(45, 55, 44, 54), (56, 57, 47, 48)])
P["harami-ribassista"] = ("up", mirror(P["harami-rialzista"][1]))
P["massimo-pinzetta"] = ("up", [(48, 58, 47, 55), (55, 58, 49, 50)])
P["stella-della-sera"] = ("up", mirror(P["morning-star"][1]))
P["tre-corvi-neri"] = ("up", [(60, 61, 52, 53), (54, 55, 46, 47), (48, 49, 40, 41)])
P["tre-interni-ribassisti"] = ("up", mirror(P["tre-interni-rialzisti"][1]))
P["tre-esterni-ribassisti"] = ("up", mirror(P["tre-esterni-rialzisti"][1]))
P["advance-block"] = ("up", [(40, 49, 39.5, 48), (46, 53, 45.5, 52), (51, 55.5, 50.5, 54)])
P["deliberazione"] = ("up", [(40, 49, 39.7, 48.5), (47, 56, 46.7, 55.5), (55.6, 57.5, 55.2, 56.2)])
# --- continuazione rialzista (contesto: salita)
P["tre-metodi-ascendenti"] = ("up", [(40, 52, 39.5, 51.5), (51, 51.5, 46, 46.5), (47.5, 48, 43.5, 44), (45, 45.5, 41.5, 42), (42.5, 57, 42, 56)])
P["mat-hold"] = ("up", [(40, 52, 39.5, 51.5), (54, 54.5, 49.5, 50), (50.5, 51, 46.5, 47), (47.5, 48, 44.5, 45), (45.5, 58, 45, 57.5)])
P["finestra-rialzista"] = ("up", [(40, 47, 39.5, 46.5), (50, 57, 49.5, 56)])
P["gap-tasuki-rialzista"] = ("up", [(40, 47, 39.5, 46.5), (50, 57, 49.5, 56.5), (55, 55.5, 48, 48.5)])
P["marubozu-bianco"] = ("up", [(40, 56, 40, 56)])
P["tre-soldati-bianchi"] = ("up", mirror(P["tre-corvi-neri"][1]))


def contesto(direzione, pattern):
    o, h, l, c = pattern[0]
    rng = max(x[1] for x in pattern) - min(x[2] for x in pattern)
    st = max(3.0, min(7.0, rng * 0.45))
    body, sh, gap = st * 0.8, st * 0.15, st * 0.2
    out = []
    if direzione == "down":
        base = max(o, c) + gap
        for i in (3, 2, 1):
            top = base + st * i
            out.append((top, top + sh, top - body - sh, top - body))
    else:
        base = min(o, c) - gap
        for i in (3, 2, 1):
            bot = base - st * i
            out.append((bot, bot + body + sh, bot - sh, bot + body))
    return out


def svg(nome, direzione, pattern):
    ctx = contesto(direzione, pattern)
    tutte = ctx + pattern
    lo = min(c[2] for c in tutte) - 3
    hi = max(c[1] for c in tutte) + 3
    W, H, step, bw, pad = 28 * len(tutte) + 30, 150, 28, 14, 15

    def y(v):
        return pad + (hi - v) / (hi - lo) * (H - 2 * pad)

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
             f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff" stroke="#e5e7eb"/>']
    x0 = 15 + len(ctx) * step - 6
    x1 = 15 + len(tutte) * step - 8
    parts.append(f'<rect x="{x0}" y="6" width="{x1 - x0}" height="{H - 12}" rx="6" fill="#eff6ff" stroke="{BORDO}" stroke-dasharray="4 3"/>')
    for i, (o, h, l, c) in enumerate(tutte):
        cx = 15 + i * step + step / 2 - 2
        col = VERDE if c >= o else ROSSO
        op = "0.35" if i < len(ctx) else "1"
        top, bot = y(max(o, c)), y(min(o, c))
        if bot - top < 1.5:
            bot = top + 1.5
        parts.append(f'<g opacity="{op}"><line x1="{cx}" y1="{y(h):.1f}" x2="{cx}" y2="{y(l):.1f}" stroke="{col}" stroke-width="2"/>'
                     f'<rect x="{cx - bw / 2}" y="{top:.1f}" width="{bw}" height="{bot - top:.1f}" fill="{col}"/></g>')
    parts.append("</svg>")
    with open(os.path.join(OUT, nome + ".svg"), "w") as f:
        f.write("\n".join(parts))


def anatomia():
    s = '''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="220" viewBox="0 0 420 220" font-family="sans-serif" font-size="12">
<rect width="420" height="220" rx="8" fill="#ffffff" stroke="#e5e7eb"/>
<text x="70" y="22" text-anchor="middle" font-weight="bold" fill="#16a34a">VERDE</text>
<line x1="70" y1="35" x2="70" y2="195" stroke="#16a34a" stroke-width="3"/><rect x="55" y="70" width="30" height="80" fill="#16a34a"/>
<text x="95" y="40" fill="#111">massimo</text><text x="95" y="74" fill="#111">chiusura (fine)</text>
<text x="95" y="150" fill="#111">apertura (inizio)</text><text x="95" y="196" fill="#111">minimo</text>
<text x="285" y="22" text-anchor="middle" font-weight="bold" fill="#dc2626">ROSSA</text>
<line x1="285" y1="35" x2="285" y2="195" stroke="#dc2626" stroke-width="3"/><rect x="270" y="70" width="30" height="80" fill="#dc2626"/>
<text x="310" y="40" fill="#111">massimo</text><text x="310" y="74" fill="#111">apertura (inizio)</text>
<text x="310" y="150" fill="#111">chiusura (fine)</text><text x="310" y="196" fill="#111">minimo</text>
<text x="210" y="214" text-anchor="middle" fill="#555">ombra = linea sottile · corpo = rettangolo</text>
</svg>'''
    with open(os.path.join(OUT, "anatomia.svg"), "w") as f:
        f.write(s)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for nome, (d, cs) in P.items():
        for o, h, l, c in cs:
            assert h >= max(o, c) and l <= min(o, c), nome
        svg(nome, d, cs)
    anatomia()
    print(f"{len(P) + 1} disegni in {os.path.abspath(OUT)}")


def canale():
    """Canale rialzista didattico: linee, zone economica/cara, minimi e massimi numerati."""
    import math
    W, H = 640, 300
    n = 40
    x = lambda i: 40 + i * 14
    base = lambda i: 40 + i * 0.9          # linea inferiore (in "prezzo")
    larg = 18
    lo_v, hi_v = 30, base(n) + larg + 8
    y = lambda v: 20 + (hi_v - v) / (hi_v - lo_v) * (H - 60)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff" stroke="#e5e7eb"/>']
    x0, x1 = x(0) - 10, x(n - 1) + 10
    i0, i1 = -10 / 14, (n - 1) + 10 / 14
    # zone
    p.append(f'<polygon points="{x0},{y(base(i0)):.1f} {x1},{y(base(i1)):.1f} {x1},{y(base(i1)+5):.1f} {x0},{y(base(i0)+5):.1f}" fill="#dcfce7"/>')
    p.append(f'<polygon points="{x0},{y(base(i0)+larg-5):.1f} {x1},{y(base(i1)+larg-5):.1f} {x1},{y(base(i1)+larg):.1f} {x0},{y(base(i0)+larg):.1f}" fill="#fee2e2"/>')
    # candele: onda dentro il canale
    prev = base(0) + 3
    minimi, massimi = [], []
    for i in range(n):
        f = (math.sin(i / 40 * 2 * math.pi * 3 - math.pi / 2) + 1) / 2   # 0..1, 3 onde
        c = base(i) + 2 + f * (larg - 4)
        o = prev
        h, l = max(o, c) + 0.8, min(o, c) - 0.8
        col = "#16a34a" if c >= o else "#dc2626"
        top, bot = y(max(o, c)), y(min(o, c))
        p.append(f'<line x1="{x(i)}" y1="{y(h):.1f}" x2="{x(i)}" y2="{y(l):.1f}" stroke="{col}" stroke-width="1.5"/>'
                 f'<rect x="{x(i)-4}" y="{top:.1f}" width="8" height="{max(bot-top,1.2):.1f}" fill="{col}"/>')
        if f < 0.02 and i > 0: minimi.append((i, l))
        if f > 0.98: massimi.append((i, h))
        prev = c
    # linee del canale
    p.append(f'<line x1="{x0}" y1="{y(base(i0)):.1f}" x2="{x1}" y2="{y(base(i1)):.1f}" stroke="#15803d" stroke-width="2.5"/>')
    p.append(f'<line x1="{x0}" y1="{y(base(i0)+larg):.1f}" x2="{x1}" y2="{y(base(i1)+larg):.1f}" stroke="#b91c1c" stroke-width="2.5" stroke-dasharray="6 4"/>')
    for k, (i, v) in enumerate(minimi[:2], 1):
        p.append(f'<circle cx="{x(i)}" cy="{y(v)+10:.1f}" r="9" fill="#15803d"/><text x="{x(i)}" y="{y(v)+14:.1f}" text-anchor="middle" fill="#fff" font-weight="bold">{k}</text>')
    p.append(f'<text x="{x0+4}" y="50" fill="#b91c1c" font-weight="bold">ZONA CARA (banda rossa) → vendo, obiettivo ↘</text>')
    p.append(f'<text x="{x1-4}" y="{H-45}" text-anchor="end" fill="#15803d" font-weight="bold">↖ ZONA ECONOMICA (banda verde) → cerco l\'acquisto</text>')
    p.append(f'<text x="{x0+4}" y="{H-12}" fill="#555">① ② = due minimi crescenti → linea inferiore · linea superiore = parallela sui massimi</text>')
    p.append('</svg>')
    with open(os.path.join(OUT, "canale.svg"), "w") as fh:
        fh.write("\n".join(p))


def medie():
    """Prezzo che rimbalza sulla media mobile (supporto) in un trend rialzista."""
    import math
    W, H = 640, 260
    n = 44
    x = lambda i: 30 + i * 13.5
    ma = lambda i: 40 + i * 0.8
    lo_v, hi_v = 35, ma(n) + 16
    y = lambda v: 15 + (hi_v - v) / (hi_v - lo_v) * (H - 45)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff" stroke="#e5e7eb"/>']
    prev = ma(0) + 12.6
    tocchi = []
    for i in range(n):
        f = (math.cos(i / n * 2 * math.pi * 3) + 1) / 2
        c = ma(i) + 0.6 + f * 12
        o = prev
        h, l = max(o, c) + 0.9, min(o, c) - 0.9
        if f < 0.03:
            l = ma(i) - 0.3
            if not tocchi or i - tocchi[-1] > 2:
                tocchi.append(i)
        col = "#16a34a" if c >= o else "#dc2626"
        top, bot = y(max(o, c)), y(min(o, c))
        p.append(f'<line x1="{x(i)}" y1="{y(h):.1f}" x2="{x(i)}" y2="{y(l):.1f}" stroke="{col}" stroke-width="1.5"/>'
                 f'<rect x="{x(i)-4}" y="{top:.1f}" width="8" height="{max(bot-top,1.2):.1f}" fill="{col}"/>')
        prev = c
    pts = " ".join(f"{x(i)},{y(ma(i)):.1f}" for i in range(n))
    p.append(f'<polyline points="{pts}" fill="none" stroke="#16a34a" stroke-width="3" opacity="0.6"/>')
    for i in tocchi:
        p.append(f'<text x="{x(i)}" y="{y(ma(i))+22:.1f}" text-anchor="middle" fill="#15803d" font-weight="bold">↑ rimbalzo</text>')
    p.append(f'<text x="{x(n-1)}" y="{H-12}" text-anchor="end" fill="#15803d" font-weight="bold">linea verde = PM 100, il "pavimento"</text>')
    p.append('</svg>')
    with open(os.path.join(OUT, "medie-supporto.svg"), "w") as fh:
        fh.write("\n".join(p))


canale()
medie()


def canale_rotto():
    """Confronto: falsa rottura (solo ombra sotto) vs rottura vera (chiusura sotto linea e PM100)."""
    W, H = 640, 270
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff" stroke="#e5e7eb"/>']
    def pannello(ox, titolo, col_t, candele, nota):
        # linea inferiore del canale (verde scuro) e PM100 (verde chiaro) quasi coincidenti
        lin = lambda x: 170 - (x - ox) * 0.12
        p.append(f'<text x="{ox+150}" y="28" text-anchor="middle" fill="{col_t}" font-weight="bold" font-size="14">{titolo}</text>')
        p.append(f'<line x1="{ox+10}" y1="{lin(ox+10):.1f}" x2="{ox+290}" y2="{lin(ox+290):.1f}" stroke="#15803d" stroke-width="2.5"/>')
        p.append(f'<line x1="{ox+10}" y1="{lin(ox+10)+6:.1f}" x2="{ox+290}" y2="{lin(ox+290)+6:.1f}" stroke="#16a34a" stroke-width="3" opacity="0.5"/>')
        for k, (o, c, h, l) in enumerate(candele):
            cx = ox + 30 + k * 24
            b = lin(cx)
            col = "#16a34a" if c < o else "#dc2626"   # y cresce verso il basso
            top, bot = min(o, c), max(o, c)
            p.append(f'<line x1="{cx}" y1="{b+h:.1f}" x2="{cx}" y2="{b+l:.1f}" stroke="{col}" stroke-width="1.5"/>'
                     f'<rect x="{cx-5}" y="{b+top:.1f}" width="10" height="{max(bot-top,1.5):.1f}" fill="{col}"/>')
        for i, riga in enumerate(nota):
            p.append(f'<text x="{ox+150}" y="{220+i*16}" text-anchor="middle" fill="#333">{riga}</text>')
    # offset verticali rispetto alla linea: negativo = sopra
    falsa = [(-60,-45,-65,-40),(-45,-30,-50,-25),(-30,-15,-35,-10),(-15,-5,-20,22),(-5,-25,-8,-30+0),(-25,-40,-20,-45),(-40,-55,-35,-60),(-55,-70,-50,-75),(-70,-80,-65,-85),(-80,-95,-75,-100),(-95,-105,-90,-110)]
    falsa = [(o,c,max(o,c)+3 if k!=3 else 22,min(o,c)-3) for k,(o,c,h,l) in enumerate(falsa)]
    vera = [(-60,-45),(-45,-30),(-30,-15),(-15,-3),(-3,20),(20,32),(32,25),(25,40),(40,50),(50,46),(46,58)]
    vera = [(o,c,max(o,c)+3,min(o,c)-3) for o,c in vera]
    pannello(10, "Falsa rottura: NON è rotto", "#15803d", falsa,
             ["L'ombra scende sotto, ma la candela", "CHIUDE sopra la linea → il canale tiene"])
    pannello(330, "Rottura vera: canale ROTTO → esco", "#b91c1c", vera,
             ["Più candele CHIUDONO nettamente sotto", "la linea E sotto la PM 100 → si esce"])
    p.append(f'<line x1="320" y1="40" x2="320" y2="250" stroke="#e5e7eb"/>')
    p.append('</svg>')
    with open(os.path.join(OUT, "canale-rotto.svg"), "w") as fh:
        fh.write("\n".join(p))


canale_rotto()


def medie_ordine():
    """Medie in ordine (rialzo) vs medie rovesciate (ribasso), colori uCharts dell'utente."""
    import math
    W, H = 640, 300
    COL = {20: "#eab308", 40: "#dc2626", 100: "#16a34a", 200: "#9333ea"}
    PER = {20: 4, 40: 8, 100: 20, 200: 40}   # periodi ridotti: il disegno è didattico
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff" stroke="#e5e7eb"/>']

    def pannello(ox, segno, titolo, col_t, righe):
        N, vis = 110, 60
        serie = [100 + segno * 0.9 * i + 3 * math.sin(i / 3) for i in range(N)]
        sma = {k: [sum(serie[i - n + 1:i + 1]) / n if i >= n - 1 else None for i in range(N)] for k, n in PER.items()}
        tutti = serie[-vis:] + [v for k in sma for v in sma[k][-vis:]]
        lo, hi = min(tutti) - 2, max(tutti) + 2
        x = lambda i: ox + 15 + i * 3.9
        y = lambda v: 45 + (hi - v) / (hi - lo) * 175
        p.append(f'<text x="{ox+150}" y="26" text-anchor="middle" fill="{col_t}" font-weight="bold" font-size="14">{titolo}</text>')
        pts = " ".join(f"{x(i):.1f},{y(serie[N-vis+i]):.1f}" for i in range(vis))
        p.append(f'<polyline points="{pts}" fill="none" stroke="#111" stroke-width="1.4"/>')
        for k in (200, 100, 40, 20):
            pts = " ".join(f"{x(i):.1f},{y(sma[k][N-vis+i]):.1f}" for i in range(vis))
            p.append(f'<polyline points="{pts}" fill="none" stroke="{COL[k]}" stroke-width="2.5"/>')
        # etichette a destra, ordinate come le linee
        ult = sorted(((sma[k][-1], k) for k in COL), reverse=True)
        prev_y = -99
        for v, k in ult:
            ty = max(y(v) + 4, prev_y + 15)
            prev_y = ty
            p.append(f'<text x="{x(vis-1)+6:.1f}" y="{ty:.1f}" fill="{COL[k]}" font-weight="bold">PM {k}</text>')
        for i, r in enumerate(righe):
            p.append(f'<text x="{ox+150}" y="{248+i*16}" text-anchor="middle" fill="#333">{r}</text>')

    pannello(5, +1, "IN ORDINE → tendenza RIALZISTA", "#15803d",
             ["Dall'alto: 20 › 40 › 100 › 200, tutte in salita", "= forza → cerco acquisti sui ritorni"])
    pannello(325, -1, "ROVESCIATE → tendenza RIBASSISTA", "#b91c1c",
             ["Dall'alto: 200 › 100 › 40 › 20, tutte in discesa", "= debolezza → niente acquisti"])
    p.append('<line x1="320" y1="40" x2="320" y2="280" stroke="#e5e7eb"/>')
    p.append(f'<text x="{W-8}" y="{H-6}" text-anchor="end" fill="#999" font-size="10">linea nera = prezzo</text>')
    p.append('</svg>')
    with open(os.path.join(OUT, "medie-ordine.svg"), "w") as fh:
        fh.write("\n".join(p))


medie_ordine()


def macd_disegno():
    """Prezzo sopra, MACD sotto: linea MACD, linea di segnale, istogramma, incroci segnati."""
    import math
    W, H = 640, 420
    N = 160
    serie = [100 + 0.12 * i + 6 * math.sin(i / 9) + 2 * math.sin(i / 3.3) for i in range(N)]
    def ema(v, n):
        k, out = 2 / (n + 1), [v[0]]
        for a in v[1:]:
            out.append(a * k + out[-1] * (1 - k))
        return out
    m = [a - b for a, b in zip(ema(serie, 12), ema(serie, 26))]
    sig = ema(m, 9)
    s0 = 40   # salto l'avvio
    vis = range(s0, N)
    x = lambda i: 20 + (i - s0) * (560 / (N - s0))
    plo, phi = min(serie[s0:]) - 1, max(serie[s0:]) + 1
    yp = lambda v: 40 + (phi - v) / (phi - plo) * 150
    mm = max(abs(v) for v in m[s0:] + sig[s0:]) * 1.1
    ym = lambda v: 290 - v / mm * 60
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff" stroke="#e5e7eb"/>',
         '<text x="20" y="26" font-weight="bold" font-size="14" fill="#111">PREZZO</text>',
         '<text x="20" y="222" font-weight="bold" font-size="14" fill="#111">MACD (12, 26, 9) – riquadro sotto il grafico</text>',
         f'<line x1="20" y1="{ym(0)}" x2="580" y2="{ym(0)}" stroke="#9ca3af" stroke-dasharray="4 3"/>',
         f'<text x="584" y="{ym(0)+4}" fill="#6b7280" font-size="11">zero</text>']
    p.append('<polyline points="' + " ".join(f"{x(i):.1f},{yp(serie[i]):.1f}" for i in vis) + '" fill="none" stroke="#111" stroke-width="1.8"/>')
    for i in vis:   # istogramma
        h = m[i] - sig[i]
        col = "#86efac" if h >= 0 else "#fca5a5"
        p.append(f'<rect x="{x(i)-1.5:.1f}" y="{min(ym(h), ym(0)):.1f}" width="3" height="{abs(ym(h)-ym(0)):.1f}" fill="{col}"/>')
    p.append('<polyline points="' + " ".join(f"{x(i):.1f},{ym(m[i]):.1f}" for i in vis) + '" fill="none" stroke="#2563eb" stroke-width="2.2"/>')
    p.append('<polyline points="' + " ".join(f"{x(i):.1f},{ym(sig[i]):.1f}" for i in vis) + '" fill="none" stroke="#f97316" stroke-width="2.2"/>')
    for i in range(s0 + 1, N):
        su = m[i - 1] < sig[i - 1] and m[i] >= sig[i]
        giu = m[i - 1] > sig[i - 1] and m[i] <= sig[i]
        if su or giu:
            col = "#16a34a" if su else "#dc2626"
            p.append(f'<line x1="{x(i):.1f}" y1="40" x2="{x(i):.1f}" y2="{ym(0)+62}" stroke="{col}" stroke-dasharray="3 3" opacity="0.6"/>')
            p.append(f'<circle cx="{x(i):.1f}" cy="{ym(m[i]):.1f}" r="6" fill="none" stroke="{col}" stroke-width="2.5"/>')
            p.append(f'<text x="{x(i):.1f}" y="{ym(0)+76 if su else 202}" text-anchor="middle" fill="{col}" font-weight="bold" font-size="16">{"▲" if su else "▼"}</text>')
    p.append('<text x="20" y="396" fill="#2563eb" font-weight="bold">━ linea MACD (veloce)</text>'
             '<text x="175" y="396" fill="#f97316" font-weight="bold">━ linea di segnale (lenta)</text>'
             '<text x="20" y="413" fill="#16a34a" font-weight="bold">▲ incrocio su = spinta in su</text>'
             '<text x="345" y="396" fill="#dc2626" font-weight="bold">▼ incrocio giù = spinta in giù</text>')
    p.append('</svg>')
    with open(os.path.join(OUT, "macd.svg"), "w") as fh:
        fh.write("\n".join(p))


macd_disegno()


def payoff_opzioni():
    """Guadagno/perdita a scadenza: comprare una CALL e comprare una PUT (esempio didattico)."""
    W, H = 640, 300
    K, prem = 100, 5
    lo, hi = 70, 130
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff" stroke="#e5e7eb"/>']

    def pannello(ox, titolo, f, col, note):
        x = lambda s: ox + 25 + (s - lo) / (hi - lo) * 260
        y = lambda v: 150 - v * 3.2
        p.append(f'<text x="{ox+155}" y="24" text-anchor="middle" font-weight="bold" font-size="12.5" fill="{col}">{titolo}</text>')
        p.append(f'<rect x="{ox+25}" y="{y(0)}" width="260" height="{y(-20)-y(0)}" fill="#fee2e2"/>')
        p.append(f'<rect x="{ox+25}" y="{y(30)}" width="260" height="{y(0)-y(30)}" fill="#dcfce7"/>')
        p.append(f'<line x1="{ox+25}" y1="{y(0)}" x2="{ox+285}" y2="{y(0)}" stroke="#6b7280"/>')
        p.append(f'<line x1="{x(K)}" y1="{y(30)}" x2="{x(K)}" y2="{y(-20)+4}" stroke="#9ca3af" stroke-dasharray="4 3"/>')
        p.append(f'<text x="{x(K)}" y="{y(-20)+18}" text-anchor="middle" fill="#374151">strike 100 $</text>')
        pts = " ".join(f"{x(s):.1f},{y(f(s)):.1f}" for s in range(lo, hi + 1))
        p.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.5"/>')
        p.append(f'<text x="{ox+30}" y="{y(28)}" fill="#15803d" font-size="11">guadagno</text>')
        p.append(f'<text x="{ox+30}" y="{y(-17)}" fill="#b91c1c" font-size="11">perdita</text>')
        p.append(f'<text x="{ox+155}" y="{y(-5)+14}" text-anchor="middle" fill="#b91c1c" font-weight="bold" font-size="11">perdita massima = premio (5 $)</text>' if False else '')
        for i, r in enumerate(note):
            p.append(f'<text x="{ox+155}" y="{250+i*16}" text-anchor="middle" fill="#333">{r}</text>')
        p.append(f'<text x="{ox+285}" y="{y(0)-5}" text-anchor="end" fill="#6b7280" font-size="10">prezzo azione a scadenza →</text>')

    pannello(5, "COMPRO una CALL (scommetto che SALE)", lambda s: max(s - K, 0) - prem, "#16a34a",
             ["Sotto 100 $: perdo solo il premio (5 $)", "Sopra 105 $: guadagno, senza limite"])
    pannello(325, "COMPRO una PUT (scommetto che SCENDE)", lambda s: max(K - s, 0) - prem, "#dc2626",
             ["Sopra 100 $: perdo solo il premio (5 $)", "Sotto 95 $: guadagno"])
    p.append('<line x1="320" y1="35" x2="320" y2="285" stroke="#e5e7eb"/>')
    p.append('</svg>')
    with open(os.path.join(OUT, "opzioni-payoff.svg"), "w") as fh:
        fh.write("\n".join(p))


payoff_opzioni()


def payoff_spread():
    """Confronto a scadenza: call semplice vs spread rialzista (bull call spread)."""
    W, H = 640, 300
    lo, hi = 85, 125
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" rx="8" fill="#ffffff" stroke="#e5e7eb"/>']

    def pannello(ox, titolo, f, col, strikes, note):
        x = lambda s: ox + 25 + (s - lo) / (hi - lo) * 260
        y = lambda v: 140 - v * 4.2
        p.append(f'<text x="{ox+155}" y="24" text-anchor="middle" font-weight="bold" font-size="12.5" fill="{col}">{titolo}</text>')
        p.append(f'<rect x="{ox+25}" y="{y(0)}" width="260" height="{y(-12)-y(0)}" fill="#fee2e2"/>')
        p.append(f'<rect x="{ox+25}" y="{y(22)}" width="260" height="{y(0)-y(22)}" fill="#dcfce7"/>')
        p.append(f'<line x1="{ox+25}" y1="{y(0)}" x2="{ox+285}" y2="{y(0)}" stroke="#6b7280"/>')
        for k, lab in strikes:
            p.append(f'<line x1="{x(k)}" y1="{y(22)}" x2="{x(k)}" y2="{y(-12)+4}" stroke="#9ca3af" stroke-dasharray="4 3"/>')
            p.append(f'<text x="{x(k)}" y="{y(-12)+18}" text-anchor="middle" fill="#374151" font-size="11">{lab}</text>')
        pts = " ".join(f"{x(s):.1f},{y(f(s)):.1f}" for s in range(lo, hi + 1))
        p.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.5"/>')
        p.append(f'<text x="{ox+30}" y="{y(19)}" fill="#15803d" font-size="11">guadagno</text>')
        p.append(f'<text x="{ox+30}" y="{y(-9)}" fill="#b91c1c" font-size="11">perdita</text>')
        for i, r in enumerate(note):
            p.append(f'<text x="{ox+155}" y="{250+i*16}" text-anchor="middle" fill="#333">{r}</text>')

    pannello(5, "CALL semplice (strike 100, costa 5 $)", lambda s: max(s - 100, 0) - 5, "#16a34a",
             [(100, "100 $")],
             ["Perdita massima: 5 $", "Guadagno: senza limite (sopra 105 $)"])
    pannello(325, "SPREAD rialzista (100/110, costa 3 $)", lambda s: max(s - 100, 0) - max(s - 110, 0) - 3, "#2563eb",
             [(100, "compro 100"), (110, "vendo 110")],
             ["Perdita massima: 3 $ (meno della call)", "Guadagno massimo: 7 $ (da 110 $ in su)"])
    p.append('<line x1="320" y1="35" x2="320" y2="285" stroke="#e5e7eb"/>')
    p.append('</svg>')
    with open(os.path.join(OUT, "opzioni-spread.svg"), "w") as fh:
        fh.write("\n".join(p))


payoff_spread()
