#!/usr/bin/env python3
"""Parser combinators — composable parsing from primitives."""
import sys, re
class Result:
    def __init__(self, value, rest, ok=True): self.value=value; self.rest=rest; self.ok=ok
def fail(rest): return Result(None, rest, False)
def char(c):
    def p(s): return Result(c, s[1:]) if s and s[0]==c else fail(s)
    return p
def string(target):
    def p(s): return Result(target, s[len(target):]) if s.startswith(target) else fail(s)
    return p
def regex(pattern):
    def p(s):
        m=re.match(pattern, s)
        return Result(m.group(), s[m.end():]) if m else fail(s)
    return p
def seq(*parsers):
    def p(s):
        results=[]; rest=s
        for parser in parsers:
            r=parser(rest)
            if not r.ok: return fail(s)
            results.append(r.value); rest=r.rest
        return Result(results, rest)
    return p
def alt(*parsers):
    def p(s):
        for parser in parsers:
            r=parser(s)
            if r.ok: return r
        return fail(s)
    return p
def many(parser):
    def p(s):
        results=[]
        while True:
            r=parser(s)
            if not r.ok: break
            results.append(r.value); s=r.rest
        return Result(results, s)
    return p
def cli():
    number=regex(r"\d+")
    word=regex(r"[a-zA-Z]+")
    ws=regex(r"\s*")
    tests=[("123","number",number),("hello","word",word),("hello world","words",many(seq(word,ws)))]
    for text, name, parser in tests:
        r=parser(text)
        print(f"  {name}('{text}'): {'OK' if r.ok else 'FAIL'} value={r.value} rest='{r.rest}'")
if __name__=="__main__": cli()
