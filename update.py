"""Refresh the dataset from plugingauge.com: CSV, JSON and the table in README.md."""
import csv
import io
import json
import re
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

URL = "https://plugingauge.com/data/woocommerce-plugin-compatibility.csv"
req = urllib.request.Request(URL, headers={"User-Agent": "PluginGauge-dataset-refresh/1.0"})
raw = urllib.request.urlopen(req, timeout=60).read()
rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
if len(rows) < 1000 or not {"slug", "hpos", "checkout_blocks", "checked_at"} <= rows[0].keys():
    raise SystemExit(f"unexpected data ({len(rows)} rows), nothing written")

Path("woocommerce-plugin-compatibility.csv").write_bytes(raw)
Path("woocommerce-plugin-compatibility.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

h, b = (Counter(r[k] for r in rows) for k in ("hpos", "checkout_blocks"))
d = date.fromisoformat(max(r["checked_at"] for r in rows)[:10])
table = f"""| Snapshot of {d.day} {d:%B %Y} | HPOS | Checkout Blocks |
|---|---|---|
| Declares support | {h['pass']} | {b['pass']} |
| Declares itself incompatible | {h['fail']} | {b['fail']} |
| Declares nothing | {h['unknown']} | {b['unknown']} |
"""
p = Path("README.md")
s = p.read_text(encoding="utf-8")
s = re.sub(r"\| Snapshot of .*?(?=\n\n)", table.rstrip(), s, count=1, flags=re.S)
s = re.sub(r"covers [\d,]+ of the", f"covers {len(rows):,} of the", s, count=1)
p.write_text(s, encoding="utf-8")
print(len(rows), d)
