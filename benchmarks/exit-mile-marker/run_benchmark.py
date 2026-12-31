"""Exit and mile marker lookup test. Standard library only.

    python run_benchmark.py                 # tests the free Truck Repair Directory lookup
    python run_benchmark.py results.csv     # also writes the results

To test another tool, replace lookup() with a function that takes a location
such as "I-70 mile marker 172 PA" and returns (lat, lng), or None if not found.
"""
import csv, json, math, os, sys, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://truckrepairdirectory.com/api/v1/place?q="


def lookup(text):
    req = urllib.request.Request(API + urllib.parse.quote(text), headers={"User-Agent": "truck-location-benchmark"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    return (d["lat"], d["lng"]) if "lat" in d and "lng" in d else None


def miles(a, b):
    p = math.pi / 180
    x = math.sin((b[0] - a[0]) * p / 2) ** 2 + math.cos(a[0] * p) * math.cos(b[0] * p) * math.sin((b[1] - a[1]) * p / 2) ** 2
    return 7917.5 * math.asin(math.sqrt(x))


def main():
    with open(os.path.join(HERE, "locations.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        hit = lookup(r["location"])
        d = round(miles((float(r["town_lat"]), float(r["town_lng"])), hit), 1) if hit else None
        out.append([r["location"], r["type"], r["town_in_job_record"], *(hit or ("", "")), "" if d is None else d])
        print(f'{r["location"]:32} {"not found" if d is None else str(d) + " mi from " + r["town_in_job_record"]}')
    for t in ("exit", "mile marker"):
        s = [o for o in out if o[1] == t]
        print(f'{t}: {len(s)} tested, {sum(o[5] != "" for o in s)} found, {sum(o[5] != "" and o[5] <= 25 for o in s)} within 25 miles')
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["location", "type", "town_in_job_record", "returned_lat", "returned_lng", "miles_from_town"])
            w.writerows(out)


if __name__ == "__main__":
    main()
