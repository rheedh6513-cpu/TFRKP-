# Paradox script parser: file -> list of Node(key, op, val, line); val is str or list[Node]. Bare values in a block have key None.
import re, os

class Node:
    __slots__ = ('key', 'op', 'val', 'line')
    def __init__(s, key, op, val, line): s.key, s.op, s.val, s.line = key, op, val, line
    def is_block(s): return isinstance(s.val, list)
    def get(s, k):
        if not s.is_block(): return None
        for c in s.val:
            if c.key == k: return c
        return None
    def all(s, k):
        return [c for c in s.val if c.key == k] if s.is_block() else []
    def walk(s):
        yield s
        if s.is_block():
            for c in s.val:
                yield from c.walk()

TOK = re.compile(r'\s+|#[^\n]*|"(?:[^"\\]|\\.)*"|[{}]|[<>]=?|!=|=|[^\s{}=<>#"]+')

def tokenize(text):
    out = []; line = 1; pos = 0; n = len(text)
    while pos < n:
        m = TOK.match(text, pos)
        if not m:
            out.append(('ERR', text[pos], line)); pos += 1; continue
        t = m.group(0)
        if not (t[0].isspace() or t[0] == '#'):
            out.append((t, None, line))
        line += t.count('\n'); pos = m.end()
    return out

class ParseError(Exception): pass

def parse(text, fname='?'):
    toks = tokenize(text); i = 0; errs = []
    def block(depth):
        nonlocal i
        items = []
        while i < len(toks):
            t, _, ln = toks[i]
            if t == '}':
                if depth == 0:
                    errs.append((ln, 'extra }')); i += 1; continue
                i += 1; return items
            if t == '{':
                i += 1; items.append(Node(None, None, block(depth + 1), ln)); continue
            if t in ('=', '<', '>', '<=', '>=', '!='):
                errs.append((ln, 'stray ' + t)); i += 1; continue
            # key or bare value
            if i + 1 < len(toks) and toks[i + 1][0] in ('=', '<', '>', '<=', '>=', '!='):
                op = toks[i + 1][0]; i += 2
                if i >= len(toks):
                    errs.append((ln, 'eof after ' + t)); break
                v, _, vl = toks[i]
                if v == '{':
                    i += 1; items.append(Node(t, op, block(depth + 1), ln))
                elif v == '}':
                    errs.append((ln, 'missing value for ' + t)); items.append(Node(t, op, '', ln))
                else:
                    # hsv { } / rgb { } style
                    if i + 1 < len(toks) and toks[i + 1][0] == '{' and v in ('rgb', 'hsv', 'RGB', 'HSV'):
                        i += 2; items.append(Node(t, op, block(depth + 1), ln))
                    else:
                        i += 1; items.append(Node(t, op, v, ln))
            else:
                i += 1; items.append(Node(None, None, t, ln))
        if depth > 0:
            errs.append((toks[-1][2] if toks else 0, 'unclosed {'))
        return items
    root = Node('<root>', None, block(0), 0)
    return root, errs

def load(path):
    b = open(path, 'rb').read()
    bom = b.startswith(b'\xef\xbb\xbf')
    try: t = b.decode('utf-8-sig')
    except UnicodeDecodeError: t = b.decode('cp1252', 'replace')
    return t, bom

def unq(s):
    return s[1:-1] if isinstance(s, str) and len(s) >= 2 and s[0] == '"' and s[-1] == '"' else s
