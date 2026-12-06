#!/usr/bin/env python3
"""Check a translated string file against the source (JSON or Flutter ARB): same keys, placeholders preserved,
no empty or untranslated (identical) values beyond an allow-list, glossary terms respected.

usage: i18n_check.py <source.json|arb> <target.json|arb> [--glossary glossary.json] [--allow-same key1,key2]
Placeholders checked: {name}, {0}, %s, %d, %1$s, {{name}}, <b>..</b> tags. ARB @metadata keys are skipped.
glossary.json: {"Shot Guard": "Shot Guard"}  (term in source -> required term in target)
"""
import json
import re
import sys

PH = re.compile(r"(\{\{?\s*\w+\s*\}?\}|%\d*\$?[sd@]|</?\w+>)")


def load(p):
    d = json.load(open(p, encoding="utf-8"))
    return {k: v for k, v in d.items() if not k.startswith("@") and isinstance(v, str)}


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    src, tgt = load(a[0]), load(a[1])
    gl = json.load(open(a[a.index("--glossary") + 1], encoding="utf-8")) if "--glossary" in a else {}
    allow = set(a[a.index("--allow-same") + 1].split(",")) if "--allow-same" in a else set()
    errs = []
    for k in sorted(set(src) - set(tgt)):
        errs.append("missing key: %s" % k)
    for k in sorted(set(tgt) - set(src)):
        errs.append("extra key: %s" % k)
    for k in sorted(set(src) & set(tgt)):
        s, t = src[k], tgt[k]
        if not t.strip():
            errs.append("empty: %s" % k)
            continue
        if sorted(PH.findall(s)) != sorted(PH.findall(t)):
            errs.append("placeholders differ in %s: %s vs %s" % (k, PH.findall(s), PH.findall(t)))
        if s == t and k not in allow and len(s) > 3:
            errs.append("untranslated (same as source): %s" % k)
        for term, req in gl.items():
            if term in s and req not in t:
                errs.append("glossary: %s must contain %r" % (k, req))
    for e in errs:
        print("ERROR", e)
    print("%d keys, %d error(s)" % (len(src), len(errs)))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
