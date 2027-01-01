"""Align the cipher groups of a copy with the clear text of the same letter (hard EM / Viterbi training).

Each group covers 0 or more letters of the normalised clear text. A group's chunk is scored by how often the same
group covered the same chunk elsewhere in the alignment, smoothed by a prior on length. The anchors given on the
command line start the counts. The result lists, for every group, the chunk it covers.
Usage: python3 -I analisis/alinear.py . cifra_52.txt claro_51.txt venido "con esta." [anchors.tsv]
"""
import sys, math, collections
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / 'analisis'))
from comun import grupos, claro, norma, limpio

raiz = Path(sys.argv[1])
G = [limpio(g) for _, g in grupos(raiz / 'transcripcion' / sys.argv[2])]
lin = [l for l, _ in grupos(raiz / 'transcripcion' / sys.argv[2])]
T = norma(claro(raiz / 'transcripcion' / sys.argv[3], desde=sys.argv[4], hasta=sys.argv[5]))
anclas = {}
if len(sys.argv) > 6:
    for l in Path(sys.argv[6]).read_text(encoding='utf-8').splitlines():
        if l.strip() and not l.startswith('#'):
            a, b = l.split('\t')[:2]; anclas[a] = norma(b) if b != '-' else ''

def lmax(g):
    """Longest chunk a group may cover. Laura 1650: also three-letter groups (run, hec, gon…) and marked signs (x-, da=, mil÷)
    may be words of the nomenclator, as in the table B of Cárdenas 1650 (gaz = genova, 37- = hacer, til= = trata)."""
    if g.endswith('_') or (g.rstrip('r').isdigit() and int(g.rstrip('r')) >= 100) or g[0].isupper(): return 14
    if not g.isdigit() and (len(g) >= 3 or not g.isalnum()): return 14
    return 4

def prior(L):
    return [0.02, 0.35, 0.4, 0.17, 0.05][L] if L <= 4 else 0.01
cuenta = collections.defaultdict(collections.Counter)
for a, b in anclas.items(): cuenta[a][b] += 20

def score(g, c):
    ct = cuenta[g]; n = sum(ct.values()); L = len(c)
    base = prior(L) * (1 / 24) ** L
    return math.log((ct[c] + 0.5 * base) / (n + 0.5))

def viterbi():
    n, m = len(G), len(T)
    NEG = -1e18
    best = [[NEG] * (m + 1) for _ in range(n + 1)]; back = [[0] * (m + 1) for _ in range(n + 1)]
    best[0][0] = 0.0
    for i in range(1, n + 1):
        g = G[i - 1]; Lm = lmax(g); bi = best[i]; bp = best[i - 1]; bk = back[i]
        for j in range(m + 1):
            v = NEG; arg = 0
            for L in range(0, min(Lm, j) + 1):
                if bp[j - L] <= NEG / 2: continue
                s = bp[j - L] + score(g, T[j - L:j])
                if s > v: v, arg = s, L
            bi[j] = v; bk[j] = arg
    # end: all groups used, all letters covered
    out = []; j = m
    for i in range(n, 0, -1):
        L = back[i][j]; out.append(T[j - L:j]); j -= L
    return out[::-1], best[n][m]

for it in range(12):
    al, s = viterbi()
    cuenta = collections.defaultdict(collections.Counter)
    for a, b in anclas.items(): cuenta[a][b] += 20
    for g, c in zip(G, al): cuenta[g][c] += 1
    print(f'iteration {it}: score {s:.1f}', file=sys.stderr)

for l, g, c in zip(lin, G, al): print(f'{l}\t{g}\t{c}')
