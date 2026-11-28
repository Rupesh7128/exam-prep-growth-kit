#!/usr/bin/env python3
"""Rating gap: see where your exam-prep app stands on the App Store, in one command.

Searches the public iTunes Search API (no key, no login) for an exam and lists every
app with its ratings count, average, release date, price and seller, so a solo founder
can see who they're really up against and how far their own listing has to go.

Usage:
    python3 rating_gap.py "NCLEX"
    python3 rating_gap.py "EPPP" --country gb --mine "EPPP Study"
    python3 rating_gap.py "PANCE" --csv pance.csv
"""
import argparse, csv, json, statistics, sys, urllib.parse, urllib.request
from collections import Counter

API = "https://itunes.apple.com/search"


def search(term, country, limit=50):
    q = urllib.parse.urlencode({"term": term, "entity": "software", "country": country, "limit": limit})
    with urllib.request.urlopen(f"{API}?{q}", timeout=30) as r:
        return json.load(r).get("results", [])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("exam", help='exam name or keyword, e.g. "NCLEX", "CCRN", "bar exam"')
    ap.add_argument("--country", default="us", help="two-letter App Store country (default us)")
    ap.add_argument("--mine", help="part of your app's name, to show where it ranks")
    ap.add_argument("--csv", help="also write the table to this CSV file")
    ap.add_argument("--all", action="store_true", help="keep apps that never mention the exam (the API matches loosely)")
    a = ap.parse_args()

    apps = search(a.exam, a.country)
    if not a.all:
        words = [w.lower() for w in a.exam.split() if len(w) > 2] or [a.exam.lower()]
        apps = [x for x in apps if all(w in (x.get("trackName", "") + " " + x.get("description", "")).lower() for w in words)]
    if not apps:
        sys.exit("No apps found. Try a broader keyword.")
    sellers = Counter(x.get("sellerName", "") for x in apps)
    rows = []
    for x in apps:
        rows.append({
            "app": x.get("trackName", ""),
            "seller": x.get("sellerName", ""),
            "seller_apps_in_results": sellers[x.get("sellerName", "")],
            "ratings": x.get("userRatingCount", 0),
            "average": round(x.get("averageUserRating", 0) or 0, 2),
            "released": (x.get("releaseDate") or "")[:10],
            "price": x.get("formattedPrice", ""),
            "url": (x.get("trackViewUrl") or "").split("?")[0],
        })
    rows.sort(key=lambda r: r["ratings"], reverse=True)

    print(f'{"#":>3}  {"ratings":>7}  {"avg":>4}  {"released":10}  app  (seller)')
    for i, r in enumerate(rows, 1):
        mark = "  <- yours" if a.mine and a.mine.lower() in r["app"].lower() else ""
        mill = "  [studio: %d apps here]" % r["seller_apps_in_results"] if r["seller_apps_in_results"] >= 3 else ""
        print(f'{i:>3}  {r["ratings"]:>7}  {r["average"]:>4}  {r["released"]:10}  {r["app"][:48]}  ({r["seller"][:28]}){mill}{mark}')

    counts = [r["ratings"] for r in rows]
    print()
    print(f"{len(rows)} apps. Median ratings: {statistics.median(counts):g}. Top app: {counts[0]}. "
          f"Apps with under 10 ratings: {sum(c < 10 for c in counts)}.")
    print("Apps marked [studio] come from sellers with 3+ apps in these results: usually template app studios, "
          "not practitioners. A credentialed founder's story is the edge they can't copy.")
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader(); w.writerows(rows)
        print(f"Wrote {a.csv}")


if __name__ == "__main__":
    main()
