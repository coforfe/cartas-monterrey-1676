"""Write the letters the table gives for every group of a cipher copy, line by line.
Usage: python3 -I analisis/descifrar.py . cifra_52.txt [tabla.tsv]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / 'analisis'))
from comun import grupos, limpio

def tabla(path):
    t = {}
    for l in Path(path).read_text(encoding='utf-8').splitlines()[1:]:
        g, v = l.split('\t')[:2]; t[g] = '' if v == '-' else v
    return t

def descifrar(gs, t):
    return [t.get(limpio(g), '[' + g + ']') for g in gs]

if __name__ == '__main__':
    raiz = Path(sys.argv[1])
    t = tabla(sys.argv[3] if len(sys.argv) > 3 else raiz / 'analisis' / 'tabla.tsv')
    cur = None; linea = []
    for lin, g in grupos(raiz / 'transcripcion' / sys.argv[2]) + [(None, None)]:
        if lin != cur and cur is not None:
            print(cur + '\t' + '·'.join(linea)); linea = []
        cur = lin
        if g: linea.append(descifrar([g], t)[0])
