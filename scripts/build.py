"""Build data/*.csv from Statistics Norway's tables 03024 and 14701 in archive/.
    python3 scripts/build.py        (standard library only)

weekly.csv   one row per ISO week: weight and price per kilo of fresh and frozen farmed salmon, and export value
yearly.csv   one row per year (all its ISO weeks): weight, average price weighted by weight, value, the lowest and
             highest weekly price, and price and value in 2025 kroner

Stops if SSB's codes, labels or units change, a week is missing, repeats or is blank, the series starts later than
2000, a price is implausible, or the price index is no longer 2025=100.
"""
import csv, datetime, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = {"01": "Fresh or chilled fish-farm bred salmon", "02": "Frozen fish-farm bred salmon"}
MEASURES = {"Vekt": "Weight (tonnes)", "Kilopris": "Price per kg (NOK)"}
FIRST, MIN_WEEKS = "2000U01", 1406


def stop(msg):
    raise SystemExit(f"build: {msg}")


def load(name, dims):
    d = json.loads((ROOT / "archive" / name).read_text(encoding="utf-8"))
    if d["id"] != dims:
        stop(f"{name}: dimensions changed: {d['id']}")
    cats = {k: d["dimension"][k]["category"] for k in dims}
    codes = [sorted(c["index"], key=c["index"].get) for c in cats.values()]
    if len(d["value"]) != d["size"][0] * d["size"][1] * d["size"][2]:
        stop(f"{name}: {len(d['value'])} values for {d['size']}")
    if d.get("status"):
        stop(f"{name}: SSB has added status flags: {d['status']}")
    v, i = {}, 0
    for a in codes[0]:
        for b in codes[1]:
            for c in codes[2]:
                v[a, b, c] = d["value"][i]
                i += 1
    return v, {k: c["label"] for k, c in cats.items()}, codes[2]


v, labels, weeks = load("salmon.json", ["VareGrupper2", "ContentsCode", "Tid"])
if labels["VareGrupper2"] != GROUPS or labels["ContentsCode"] != MEASURES:
    stop(f"codes or labels changed: {labels['VareGrupper2']} {labels['ContentsCode']}")
if weeks[0] != FIRST or len(weeks) < MIN_WEEKS:
    stop(f"series is shorter: {len(weeks)} weeks from {weeks[0]}")
rows, day = [], datetime.date.fromisocalendar(2000, 1, 1)
for w in weeks:
    y, n = int(w[:4]), int(w[5:])
    if w[4] != "U" or datetime.date.fromisocalendar(y, n, 1) != day:
        stop(f"week out of order or missing at {w}")
    ft, fp, zt, zp = (v[g, m, w] for g in GROUPS for m in MEASURES)
    if None in (ft, fp, zt, zp) or not 500 < ft < 100000 or not 10 < fp < 400 or not 0 <= zt < 20000 or not 5 < zp < 400:
        stop(f"blank or implausible figure in {w}: {ft} t at {fp}, {zt} t at {zp}")
    rows.append({"week": f"{y}-W{n:02d}", "year": y, "week_number": n, "week_start": day.isoformat(), "week_end": (day + datetime.timedelta(6)).isoformat(),
                 "fresh_tonnes": ft, "fresh_price": fp, "frozen_tonnes": zt, "frozen_price": zp, "value": (ft * fp + zt * zp) / 1000})
    day += datetime.timedelta(7)

cv, clab, cyears = load("cpi.json", ["VareTjenesteGrp", "ContentsCode", "Tid"])
if clab["ContentsCode"] != {"KpiAar": "Consumer Price Index (2025=100)"} or clab["VareTjenesteGrp"] != {"00": "Total"}:
    stop(f"price index changed: {clab['ContentsCode']} {clab['VareTjenesteGrp']}")
cpi = {int(y): cv["00", "KpiAar", y] for y in cyears}
if cpi.get(2025) != 100 or min(cpi) != 2000 or None in cpi.values():
    stop(f"price index is not 2025=100 from 2000: {cpi}")


def write(name, header, out):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(f"data/{name}: {len(out)} rows")


write("weekly.csv", ["week", "year", "week_number", "week_start", "week_end", "fresh_tonnes", "fresh_price_nok_per_kg", "frozen_tonnes", "frozen_price_nok_per_kg", "export_value_million_nok"],
      [[r["week"], r["year"], r["week_number"], r["week_start"], r["week_end"], r["fresh_tonnes"], f"{r['fresh_price']:.2f}", r["frozen_tonnes"], f"{r['frozen_price']:.2f}", f"{r['value']:.1f}"] for r in rows])

out = []
for y in sorted({r["year"] for r in rows}):
    R = [r for r in rows if r["year"] == y]
    full = len(R) == datetime.date(y, 12, 28).isocalendar()[1]
    ft, zt = sum(r["fresh_tonnes"] for r in R), sum(r["frozen_tonnes"] for r in R)
    fp, zp = sum(r["fresh_tonnes"] * r["fresh_price"] for r in R) / ft, sum(r["frozen_tonnes"] * r["frozen_price"] for r in R) / zt if zt else None
    val = sum(r["value"] for r in R)
    lo, hi = min(R, key=lambda r: r["fresh_price"]), max(R, key=lambda r: r["fresh_price"])
    real = 100 / cpi[y] if full and y in cpi else None
    if full and real is None and y < max(cpi):
        stop(f"no price index for {y}")
    out.append([y, len(R), "true" if full else "false", ft, f"{fp:.2f}", zt, f"{zp:.2f}" if zp else "", f"{val:.0f}",
                f"{lo['fresh_price']:.2f}", lo["week"], f"{hi['fresh_price']:.2f}", hi["week"], cpi.get(y, ""), f"{fp * real:.2f}" if real else "", f"{val * real:.0f}" if real else ""])
write("yearly.csv", ["year", "weeks", "full_year", "fresh_tonnes", "fresh_price_nok_per_kg", "frozen_tonnes", "frozen_price_nok_per_kg", "export_value_million_nok",
                     "fresh_price_lowest_week", "lowest_week", "fresh_price_highest_week", "highest_week", "consumer_price_index", "fresh_price_2025_nok_per_kg", "export_value_million_2025_nok"], out)
print(f"{rows[0]['week']} to {rows[-1]['week']} ({rows[-1]['week_end']}); latest fresh price {rows[-1]['fresh_price']} kroner a kilo")
