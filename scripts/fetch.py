"""Download Statistics Norway's (SSB) weekly salmon exports and yearly consumer price index into archive/.
    python3 scripts/fetch.py        (standard library only)

Writes salmon.json (table 03024, every week), cpi.json (table 14701, all goods and services, every year), both
in the JSON-stat 2 format SSB returns, and sources.json (URLs, queries, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://data.ssb.no/api/v0/en/table/"


def pick(code, *values):
    return {"code": code, "selection": {"filter": "item", "values": list(values)} if values else {"filter": "all", "values": ["*"]}}


QUERIES = {"salmon.json": ("03024", [pick("VareGrupper2"), pick("ContentsCode"), pick("Tid")]),
           "cpi.json": ("14701", [pick("VareTjenesteGrp", "00"), pick("ContentsCode", "KpiAar"), pick("Tid")])}


def post(url, query):
    req = urllib.request.Request(url, data=json.dumps(query).encode(), headers={"User-Agent": UA, "Content-Type": "application/json"})
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


ARCHIVE.mkdir(exist_ok=True)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": []}
for name, (table, q) in QUERIES.items():
    query = {"query": q, "response": {"format": "json-stat2"}}
    data = post(API + table, query)
    d = json.loads(data)
    if d.get("class") != "dataset" or not d["label"].startswith(table):
        raise SystemExit(f"fetch: {table} is not the table expected: {d.get('label')}")
    (ARCHIVE / name).write_bytes(data)
    meta["files"].append({"name": name, "url": API + table, "query": query, "table": d["label"], "updated": d["updated"],
                          "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    print(f"{name}: {len(data)} bytes, last changed by SSB {d['updated']}")
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
