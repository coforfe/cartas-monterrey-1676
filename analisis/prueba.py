"""Held-out test of resultados/protocolo.md: Cyphersolver's key v6 (monterrey1675), unchanged, on the cipher of one letter
against the cipher part of its translation of the time.
Usage: python3 -I analisis/prueba.py . 1118 "le repito" "obligacion"   (writes resultados/prueba_1118.md and the decodes)"""
import sys, random, difflib, re
from pathlib import Path
raiz = Path(sys.argv[1]); carta, desde, hasta = sys.argv[2], sys.argv[3], sys.argv[4]
sys.path.insert(0, str(raiz / 'analisis'))
from comun import grupos, claro, norma

def clave(path):
    k = {}
    for l in Path(path).read_text(encoding='utf-8').splitlines():
        if l.strip() and not l.startswith('#'):
            c, v = (l.split('\t') + [''])[:2]; k[c] = v
    return k

KEY = clave(raiz / 'datos' / 'ajenos' / 'monterrey1675' / 'key_v6.tsv')
VOCAL = {'+', 'sg_dcross', 'sg_wave', 'T'}

def preparar(gs, nombres):
    """The rules of monterrey1675 scripts/prepare_keyv6.py and judge.prep: names, ? dropped, N = group before, stem before a vowel sign."""
    t = []
    for g in gs:
        g = nombres.get(g, g).replace('?', '')
        g = g.replace('#', 'sg_')
        if g: t.append(g)
    for i, x in enumerate(t):
        if x == 'N' and i and not t[i - 1].startswith('sg_'): t[i] = t[i - 1]
    for i in range(len(t) - 1):
        if t[i] + "'" in KEY and t[i + 1] in VOCAL: t[i] += "'"
    return t

def aplicar(t, k):
    return ''.join(k.get(x, '') for x in t)

def medida(salida, texto):
    a, b = norma(salida), norma(texto)
    m = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return sum(x.size for x in m.get_matching_blocks()) / len(b)

texto = claro(raiz / 'transcripcion' / f'traduccion_{carta}.txt', desde=desde, hasta=hasta)
copias = ((f'copy as committed before the translation was read (cifra_{carta}_antes.txt)', f'cifra_{carta}_antes.txt', {'f-': '#fbar', 'λ': '#lambda'}),
          (f'corrected copy (cifra_{carta}.txt, see correcciones.md)' if (raiz / 'transcripcion' / f'cifra_{carta}_antes.txt').exists() else f'copy as committed before the translation was read (cifra_{carta}.txt)', f'cifra_{carta}.txt', {}))
copias = tuple(c for c in copias if (raiz / 'transcripcion' / c[1]).exists())
res = {}
for nombre, fich, nombres in copias:
    gl = grupos(raiz / 'transcripcion' / fich)
    t = preparar([g for _, g in gl], nombres)
    real = medida(aplicar(t, KEY), texto)
    rnd = random.Random(1676); cs = list(KEY); vs = [KEY[c] for c in cs]; baraj = []
    for _ in range(200):
        rnd.shuffle(vs); baraj.append(medida(aplicar(t, dict(zip(cs, vs))), texto))
    sin = sorted({x for x in t if x not in KEY})
    res[nombre] = (real, max(baraj), sum(baraj) / len(baraj), len(t), sum(x in KEY for x in t), sin)
    # decode line by line: value, _ for a sign with no letters, [code] for a group the key lacks
    por = {}
    for lin, g in gl:
        x = preparar([g], nombres)
        por.setdefault(lin, []).append(g)
    L = []
    for lin, gs in por.items():
        tt = preparar(gs, nombres)
        L.append(lin + '\t' + ' '.join((KEY[x] or '_') if x in KEY else f'[{x}]' for x in tt))
    (raiz / 'resultados' / f'descifrado_{carta}_keyv6_{fich[:-4]}.txt').write_text('\n'.join(L) + '\n', encoding='utf-8')

def juicio(r, b): return 'pass' if r >= 0.80 and r > b else ('refuted' if r < 0.60 or r <= b else 'weak')
O = [f'# Held-out test: key v6 of Cyphersolver monterrey1675 on the letter of {carta[2:]}/{carta[:2]}', '',
     f'Letters of the cipher part of the translation («{desde}» … «{hasta}»), normalised: {len(norma(texto))}.', '',
     '| Copy | Groups after the key\'s rules | With a value in key v6 | Measure | Best of 200 shuffled keys | Mean of shuffled keys | Result |',
     '|:-|:-:|:-:|:-:|:-:|:-:|:-:|']
for k, (r, b, m, n, c, sin) in res.items():
    O.append(f'| {k} | {n} | {c} | {r:.3f} | {b:.3f} | {m:.3f} | **{juicio(r, b)}** |')
O += ['', 'Groups with no value in key v6: ' + '; '.join(f'{k.split(" (")[0]}: ' + (', '.join(s) or 'none') for k, (*_, s) in res.items()) + '.',
      '', 'Rule written before the test (resultados/protocolo.md): pass at 0.80 or more and above every shuffled key; refuted under 0.60 or not above the best shuffled key; weak in between. Control: the values of key v6 shuffled among its signs, 200 times, seed 1676.']
(raiz / 'resultados' / f'prueba_{carta}.md').write_text('\n'.join(O) + '\n', encoding='utf-8')
print('\n'.join(O))
