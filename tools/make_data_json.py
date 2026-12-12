"""Build site/data.json (used by the new index.html) from the generated
site/assets/data/manifest.js and site/assets/data/resources.js.

Run after tools/build_content.py:
    python tools/make_data_json.py
"""
import json
import re
import sys
from pathlib import Path

SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("site")
DATA = SITE / "assets" / "data"


def load(path):
    text = path.read_text(encoding="utf-8")
    body = text[text.index("=") + 1:].strip().rstrip(";")
    return json.loads(body)


manifest = load(DATA / "manifest.js")
resources = load(DATA / "resources.js")

subjects = []
for s in manifest:
    chapters = [
        [c["title"], [[t["id"], t["title"], t.get("hours", 1.0)] for t in c["topics"]]]
        for c in s["chapters"]
    ]
    credits = [
        x.strip() for x in (s.get("credits") or [])
        if not re.match(r"(?i)(team:|coverage period)", x.strip())
    ]
    subjects.append(dict(
        id=s["id"], name=s["name"], short=s["short"], glyph=s["glyph"],
        stream=s["stream"], marks=s["marks"], hours=s["hours"],
        credits=credits, ch=chapters,
    ))

res = [
    [r["s"], r["t"], r["k"], r["n"], r.get("d", ""), r["u"]]
    for r in resources if re.match(r"https?://", r.get("u", ""))
]

out = json.dumps({"subjects": subjects, "res": res}, ensure_ascii=False, separators=(",", ":"))
(SITE / "data.json").write_text(out.replace("</", "<\\/"), encoding="utf-8")
print(f"data.json: {len(subjects)} subjects, {sum(len(t) for s in subjects for _, t in s['ch'])} topics, {len(res)} resources")
