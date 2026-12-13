"""Build the self-contained SRW tender dashboard from tenders.json.

Usage (from the Dashboard folder):
    python build.py              -> SRW_Tender_Dashboard_INTERNAL.html
    python build.py --partner    -> SRW_Tender_Dashboard_PARTNER.html (internal data removed)
    python build.py --site       -> ../index.html for the GitHub Pages site (document links relative to repo root)

To update a deadline after an addendum: edit tenders.json, then run build.py again.

Languages: tenders.json is the English master. de.json holds the German text for
every English text (ui_de.json for buttons and labels). The page opens in German
and has a DE | EN switch. The build stops if a German text is missing or if any
number differs between an English text and its German text.
Alternatively open the HTML and use "Load JSON" (works without Python; images stay embedded).
"""
import base64, copy, json, os, sys
import i18n

HERE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(HERE, "assets")


def load_images(data):
    """Embed only the images referenced by figures in tenders.json (assets/<key>.jpg or .png)."""
    keys = {f["img"] for t in data["tenders"] for f in t["scope"].get("figures", [])}
    imgs = {}
    for k in sorted(keys):
        for ext, mime in ((".jpg", "image/jpeg"), (".png", "image/png")):
            p = os.path.join(IMG_DIR, k + ext)
            if os.path.exists(p):
                with open(p, "rb") as fh:
                    imgs[k] = f"data:{mime};base64," + base64.b64encode(fh.read()).decode()
                break
        else:
            print("WARNING: image not found for", k)
    return imgs


def strip_internal(data):
    """Remove everything that must not reach partners."""
    d = copy.deepcopy(data)

    def clean(o):
        if isinstance(o, dict):
            return {k: clean(v) for k, v in o.items()}
        if isinstance(o, list):
            return [clean(x) for x in o
                    if not (isinstance(x, dict) and (x.get("internal") or x.get("type") == "assess"))]
        return o

    d = clean(d)
    for t in d["tenders"]:
        for k in ("assessment", "questions", "status", "blocker", "unverified", "priority", "priority_note", "group", "closed_note"):
            t.pop(k, None)
        t["summary"].pop("verdict", None)
        t["partners"]["intro"] = "No partner has been confirmed for any role."
        for q in t["qualification"]:
            q["status"] = "unknown"
            q["note"] = ""
            q["note_src"] = []
        # drop internal documents and all local paths
        t["docs"] = {k: v for k, v in t["docs"].items() if v.get("status") != "internal"}
        for v in t["docs"].values():
            v["path"] = None
    for v in d["meta"]["docs"].values():
        v["path"] = None
    d["meta"]["docs"] = {}
    d.pop("projects", None)
    return d


def build(partner=False, site=False):
    with open(os.path.join(HERE, "tenders.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    if partner:
        data = strip_internal(data)
    if site:
        # index.html sits at the repository root: document paths lose the leading "../"
        def fix(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k == "path" and isinstance(v, str) and v.startswith("../"):
                        o[k] = v[3:]
                    else:
                        fix(v)
            elif isinstance(o, list):
                for x in o:
                    fix(x)
        fix(data)
    de_map = i18n.load_de()
    data_de, missing = i18n.translate(data, de_map)
    problems = []
    for m in sorted(set(missing)):
        problems.append("no German text for: " + m)
    for en in i18n.strings(data):
        if en in de_map:
            a, b = i18n.check_numbers(en, de_map[en]), i18n.check_numbers(de_map[en], en)
            if a or b:
                problems.append(f"numbers differ {a} / {b}: {en}")
    if problems:
        print("\n".join(problems))
        sys.exit("German check failed: fix de.json (" + str(len(problems)) + " problems)")
    with open(os.path.join(HERE, "ui_de.json"), encoding="utf-8") as fh:
        ui_de = json.load(fh)
    with open(os.path.join(HERE, "template.html"), encoding="utf-8") as fh:
        tpl = fh.read()
    js = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    html = (tpl.replace("__DATA_DE__", js(data_de))
               .replace("__UI_DE__", js(ui_de))
               .replace("__DATA__", js(data))
               .replace("__IMAGES__", js(load_images(data)))
               .replace("__MODE__", "partner" if partner else "internal"))
    if site:
        out = os.path.join(os.path.dirname(HERE), "index.html")
    else:
        out = os.path.join(HERE, "SRW_Tender_Dashboard_PARTNER.html" if partner else "SRW_Tender_Dashboard_INTERNAL.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("written", out, f"{len(html)/1024:.0f} KB")


if __name__ == "__main__":
    build(partner="--partner" in sys.argv, site="--site" in sys.argv)
