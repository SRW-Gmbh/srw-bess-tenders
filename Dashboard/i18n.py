"""German translation of tenders.json.

tenders.json stays the English master. de.json maps each English text to its
German text. build.py uses translate() to make the German data; any English
text without a German entry stays English and is reported by the build.
check_numbers() makes sure every number in the English text also appears in
the German text, so a translation can never change a figure.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DE_FILE = os.path.join(HERE, "de.json")

SKIP_KEYS = {"src", "path", "type", "img", "group", "deadline", "last_checked", "id",
             "kind", "data_version", "deadline_src",
             "note_src", "clar_src", "next_src", "options_src"}
ENUMS = {"current", "internal", "missing", "superseded", "minor", "open",
         "resolved", "met", "partner", "unknown", "notmet"}
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}")


def _translatable(key, value, parents):
    if not isinstance(value, str) or not value.strip():
        return False
    if key in SKIP_KEYS or (key and key.endswith("_src")):
        return False
    if key == "status" and value in ENUMS:
        return False
    if key in ("name", "label") and "docs" in parents:
        return False  # file names and source-reference labels stay as they are
    if ISO.match(value):
        return False
    return True


def walk(obj, fn, key=None, parents=()):
    """Return a copy of obj with fn(text) applied to every translatable string."""
    if isinstance(obj, dict):
        return {k: walk(v, fn, k, parents + (k,)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [walk(v, fn, key, parents) for v in obj]
    if _translatable(key, obj, parents):
        return fn(obj)
    return obj


def strings(data):
    out = []
    walk(data, lambda s: out.append(s) or s)
    seen, uniq = set(), []
    for s in out:
        if s not in seen:
            seen.add(s); uniq.append(s)
    return uniq


def load_de():
    if not os.path.exists(DE_FILE):
        return {}
    with open(DE_FILE, encoding="utf-8") as f:
        return json.load(f)


NUM = re.compile(r"\d+(?:[.,]\d+)*")


def _norm_nums(text):
    # 1,250 / 1.250 / 1 250 and 0.5 / 0,5 all reduce to their digits
    return sorted(re.sub(r"[.,]", "", n) for n in NUM.findall(text.replace(" ", "").replace(" ", "")))


def check_numbers(en, de):
    """Numbers in the English text that are missing from the German text."""
    de_n = _norm_nums(de)
    missing = []
    for n in _norm_nums(en):
        if n in de_n:
            de_n.remove(n)
        else:
            missing.append(n)
    return missing


def translate(data, de=None):
    de = load_de() if de is None else de
    missing = []
    def fn(s):
        if s in de and de[s]:
            return de[s]
        missing.append(s)
        return s
    return walk(data, fn), missing
