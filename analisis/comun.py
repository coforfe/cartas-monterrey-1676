"""Shared helpers: read the copies and normalise Spanish text of the time for comparison."""
import re, unicodedata
from pathlib import Path

def grupos(path):
    """Groups of the cipher copy, in order, as (line, group) pairs. Text in clear ({...}) and comments are skipped."""
    out = []
    for l in Path(path).read_text(encoding='utf-8').splitlines():
        if not l.strip() or l.startswith('#'): continue
        lin, txt = l.split('\t', 1)
        txt = re.sub(r'\{[^}]*\}', ' ', txt)
        out += [(lin, g) for g in txt.split()]
    return out

def limpio(g):
    """A group without the doubt mark."""
    return g.rstrip('?')

def claro(path, desde=None, hasta=None):
    """Text of a clear copy (comments skipped), joined; abbreviation brackets removed; a hyphen at a line end joins."""
    ls = [l for l in Path(path).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    t = ''
    for l in ls:
        t += l[:-1] if l.endswith('-') else l + ' '
    t = t.replace('[', '').replace(']', '')
    if desde: t = t[t.index(desde):]
    if hasta: t = t[:t.index(hasta) + len(hasta)]
    return t

def norma(t):
    """Lower case, no accents; u=v, i=j=y; h dropped; ç=z; double letters single; only letters kept."""
    t = unicodedata.normalize('NFD', t.lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.replace('ç', 'z').replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('h', '')
    t = re.sub(r'[^a-zñ]', '', t)
    return re.sub(r'(.)\1', r'\1', t)

def palabras(t):
    return [w for w in (norma(x) for x in re.split(r'[\s,.;:]+', t)) if w]

def norma2(t):
    """Not in the protocol, reported apart: norma() plus b = v and ce, ci = ze, zi (spellings of the time)."""
    t = norma(t).replace('b', 'u')
    t = re.sub(r'z(?=[ei])', 'c', t)
    return re.sub(r'(.)\1', r'\1', t)
