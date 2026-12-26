"""Build the international students files from the UNESCO Institute for Statistics (UIS) data API.

Every run checks that the API documentation still states CC BY-SA 4.0, and stops if it does not.
UIS marks each value: "NIL" means zero, "NA" means the category does not apply there (sent as 0, left out here),
"UIS_EST" is a UIS estimate and "NAT_EST" a national estimate.
Standard library only.
  python3 scripts/build.py              fetch from the API and write data/
  python3 scripts/build.py --save       the same, and keep the raw responses in archive/
  python3 scripts/build.py --archive    rebuild data/ from archive/ without the network
"""
import csv
import gzip
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, RAW = ROOT / "data", ROOT / "archive"
API = "https://api.uis.unesco.org/api/public/"
SHARE, COUNT, ENROLLED, ABROAD = "MSEP.5T8", "26637", "25053", "OE.5T8.40510"
NAMES = {
    SHARE: "Inbound mobility rate, both sexes (UIS estimate) (%)",
    COUNT: "Total inbound internationally mobile students, both sexes (number)",
    ENROLLED: "Enrolment in tertiary education, all programmes, both sexes (number)",
    ABROAD: "Total outbound internationally mobile tertiary students studying abroad, all countries, both sexes (UIS estimate) (number)",
}
ORIGIN = re.compile(r"Inbound internationally mobile students from ([^:]+): Students from (.+), both sexes \(number\)")
ESTIMATE = {None: "", "UIS_EST": "UIS estimate", "NAT_EST": "national estimate"}
# UIS's formal names, shortened to the everyday ones
SHORT = {
    "BOL": "Bolivia", "BRN": "Brunei", "COD": "DR Congo", "COG": "Congo", "FSM": "Micronesia", "GBR": "United Kingdom",
    "HKG": "Hong Kong", "IRN": "Iran", "KOR": "South Korea", "LAO": "Laos", "MAC": "Macao", "MDA": "Moldova", "NRU": "Nauru", "NLD": "Netherlands",
    "PRK": "North Korea", "PSE": "Palestine", "RUS": "Russia", "SYR": "Syria", "TUR": "Turkey", "TZA": "Tanzania",
    "USA": "United States", "VEN": "Venezuela", "VNM": "Vietnam",
}
# origin names in the indicator list that differ from UIS's country list
ALIAS = {
    "Cape Verde": "CPV", "United States": "USA", "Plurinational State of Bolivia": "BOL", "Bolivarian Republic of Venezuela": "VEN",
    "Hong Kong, Special Administrative Region of China": "HKG", "Macao, Special Administrative Region of China": "MAC",
    "Islamic Republic of Iran": "IRN", "Turkey": "TUR", "Netherlands": "NLD", "United Kingdom": "GBR",
    "Federated States of Micronesia": "FSM", "Nauru": "NRU",
}


def get(name, path):
    """Return the JSON for an API path, or for its copy in archive/."""
    file = RAW / f"{name}.json.gz"
    if "--archive" in sys.argv:
        return json.loads(gzip.decompress(file.read_bytes()))
    req = urllib.request.Request(API + path, headers={"User-Agent": "DataHub (+https://datahub.io)", "Accept-Encoding": "gzip"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                body = r.read()
            body = gzip.decompress(body) if body[:2] == b"\x1f\x8b" else body
            out = json.loads(body)
            break
        except urllib.error.HTTPError as e:
            if e.code < 500:
                raise  # a refusal, not a dropped connection
            err = e
        except (OSError, ValueError) as e:
            err = e
        time.sleep(5 * (attempt + 1))
    else:
        raise err
    if "--save" in sys.argv:
        file.write_bytes(gzip.compress(body, 9, mtime=0))
    return out


def records(name, codes, extra=""):
    d = get(name, "data/indicators?" + "&".join(f"indicator={c}" for c in codes) + extra)
    assert not d["hints"], d["hints"]
    for r in d["records"]:
        assert r["magnitude"] in (None, "NIL", "NA") and r["qualifier"] in ESTIMATE, r
        assert r["value"] is None or r["value"] >= 0, r
        assert r["magnitude"] is None or r["value"] == 0, r
        if r["value"] is not None and r["magnitude"] != "NA":
            yield r


def whole(v):
    return int(v + 0.5)


def pct(v):
    assert 0 <= v <= 100, v
    return round(v, 2)


def write(name, header, rows):
    rows = sorted(rows, key=lambda r: [str(x) for x in r[:5]])
    assert rows
    with open(DATA / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


def main():
    schema = json.dumps(get("api-documentation", "openapi/schema.json")["info"])
    assert "The data is licensed under the [Creative Commons Attribution-ShareAlike 4.0 International]" in schema, "licence wording has changed"
    indicators = {i["indicatorCode"]: i["name"] for i in get("indicators", "definitions/indicators")}
    for code, name in NAMES.items():
        assert indicators.get(code) == name, (code, indicators.get(code))
    geo = get("geounits", "definitions/geounits")
    country = {g["id"]: SHORT.get(g["id"], g["name"].strip()) for g in geo if g["type"] == "NATIONAL"}
    region = {g["id"]: g["name"].strip() for g in geo if g["type"] == "REGIONAL" and g["regionGroup"] == "SDG"}
    assert len(country) > 200 and "SDG: World" in region and set(SHORT) <= set(country)
    by_name = {g["name"].strip().lower(): g["id"] for g in geo if g["type"] == "NATIONAL"}

    table = {}
    for name, code in (("inbound-share", SHARE), ("inbound-students", COUNT), ("tertiary-enrolment", ENROLLED), ("outbound-students", ABROAD)):
        for r in records(name, [code], "&start=1998"):
            key = (r["geoUnit"], r["year"])
            assert code not in table.setdefault(key, {}), key
            table[key][code] = (r["value"], ESTIMATE[r["qualifier"]])

    def cell(key, code, f):
        return f(table[key][code][0]) if code in table[key] else ""

    origins = {}
    for code, name in indicators.items():
        m = ORIGIN.fullmatch(name)
        if m:
            continent, place = m[1], re.sub("^the ", "", m[2])
            iso = "" if place == "unknown countries" else ALIAS.get(place) or by_name.get(place.lower()) or by_name[m[2].lower()]
            origins[code] = (f"Unknown, {continent}" if not iso else country[iso], iso)
    assert len(origins) > 205 and len(set(origins.values())) == len(origins), len(origins)
    codes, pairs = sorted(origins), []
    for i in range(0, len(codes), 25):  # the API returns at most 100,000 records a call
        for r in records(f"students-by-origin-{i // 25 + 1}", codes[i:i + 25], "&geoUnitType=NATIONAL&start=1998"):
            n = whole(r["value"])
            if n:
                name, iso = origins[r["indicatorId"]]
                pairs.append([country[r["geoUnit"]], r["geoUnit"], r["year"], name, iso, n, ESTIMATE[r["qualifier"]]])
        if "--archive" not in sys.argv:
            time.sleep(1)
    assert len(pairs) > 180000, len(pairs)

    # Some hosts report their own country's people, or every student, as international. In the Maldives 19,825 of the
    # 19,910 "international" students of 2025 come from the Maldives, and the share for 2019 is 148%. Those counts and
    # shares are left out of the country file and listed, as UIS published them, in left-out.csv.
    total, own, left_out = {}, {}, []
    for p in pairs:
        k = (p[1], p[2])
        total[k] = total.get(k, 0) + p[5]
        if p[1] == p[4]:
            own[k] = p[5]
    for k, t in table.items():
        if k[0] in country and (SHARE in t or COUNT in t):
            mine = own.get(k, 0)
            if mine >= 0.25 * total.get(k, 1e12):
                why = "Its own country's people are a quarter or more of its international students by origin"
            elif cell(k, SHARE, float) != "" and cell(k, SHARE, float) >= 100:
                why = "The share is 100% or more"
            else:
                continue
            left_out.append([country[k[0]], *k, cell(k, COUNT, whole), cell(k, SHARE, lambda v: round(v, 2)), mine or "", why])
            t.pop(COUNT, None), t.pop(SHARE, None)
    assert 5 < len(left_out) < 40 and ("MDV", 2025) in {(r[1], r[2]) for r in left_out}, left_out

    hosts, senders, regions = [], [], []
    for key, t in table.items():
        place, year = key
        if place in country:
            if SHARE in t or COUNT in t:
                est = {t[c][1] for c in (SHARE, COUNT) if c in t} - {""}
                assert len(est) <= 1, (key, est)
                hosts.append([country[place], place, year, cell(key, COUNT, whole), cell(key, ENROLLED, whole), cell(key, SHARE, pct), "".join(est)])
            if ABROAD in t:
                senders.append([country[place], place, year, cell(key, ABROAD, whole), t[ABROAD][1]])
        elif place in region and (COUNT in t or SHARE in t or ABROAD in t):
            regions.append([region[place], year, cell(key, COUNT, whole), cell(key, SHARE, pct), cell(key, ABROAD, whole)])
    assert len(hosts) > 2300 and len({h[1] for h in hosts}) > 150 and max(h[2] for h in hosts) >= 2025, len(hosts)
    assert len(senders) > 5400 and len({s[1] for s in senders}) > 200, len(senders)

    write("students-by-host-country", ["country", "country_code", "year", "international_students", "all_students", "international_share", "estimate"], hosts)
    write("students-abroad-by-country", ["country", "country_code", "year", "students_abroad", "estimate"], senders)
    write("world-and-regions", ["region", "year", "international_students", "international_share", "students_abroad"], regions)
    write("left-out", ["country", "country_code", "year", "international_students", "international_share", "from_own_country", "reason"], left_out)
    write("students-by-host-and-origin", ["host", "host_code", "year", "origin", "origin_code", "students", "estimate"], pairs)


if __name__ == "__main__":
    main()
