#!/usr/bin/env python3
"""Regenerate plugins/opendata-best/skills/opendata-best/references/sources.md
from the live public catalog (no account needed).

    python3 scripts/gen_skill_references.py
"""
import datetime
import json
import pathlib
import sys
import urllib.request

BASE = "https://ai.opendata.best"
OUT = pathlib.Path(__file__).resolve().parent.parent / (
    "plugins/opendata-best/skills/opendata-best/references/sources.md"
)

# Display groups built from the server's verticals. A vertical not listed here
# goes under "Other" instead of stopping the run.
GROUPS = [
    ("Ecommerce and marketplaces", ["ecommerce"]),
    ("Travel and stays", ["travel"]),
    ("Real estate, app stores and public records", ["data"]),
    ("Local businesses, services and maps", ["business", "mapping"]),
    ("Food delivery and groceries", ["food"]),
    ("Jobs and freelance", ["jobs"]),
    ("Events and tickets", ["events"]),
    ("Social and news", ["social", "news-media"]),
    ("Movies and entertainment", ["movies", "entertainment"]),
    ("Finance and prediction markets", ["finance"]),
    ("AI, developer and tools", ["ai-ml", "tools"]),
    ("Sports data", ["sports"]),
    ("Cars and vehicles", ["transportation"]),
    ("Video and music", ["video-images", "music"]),
]

# Catalog categories seen on 2026-12-15. An empty search returns only the first
# 50 sources by name, so walk every known category as well as the ones found.
CATEGORIES = [
    "eCommerce", "Data", "Sports", "Business", "Transportation", "Travel", "Food",
    "Events", "Jobs", "Social", "Finance", "Video, Images", "News, Media",
    "Artificial Intelligence/Machine Learning", "Tools", "Entertainment", "Music",
    "Mapping", "Movies",
]


def vertical_of(category):
    """Map a catalog category such as 'Video, Images' to a vertical slug."""
    if not category:
        return "other"
    if category.startswith("Artificial Intelligence"):
        return "ai-ml"
    return category.lower().replace(", ", "-").replace("/", "-").replace(" ", "-")


def get(path):
    req = urllib.request.Request(BASE + path, headers={"user-agent": "opendata-best-skill-gen"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


_rpc_id = 0


def search(query, category=None):
    global _rpc_id
    _rpc_id += 1
    args = {"query": query, "limit": 50}
    if category:
        args["category"] = category
    body = json.dumps({
        "jsonrpc": "2.0", "id": _rpc_id, "method": "tools/call",
        "params": {"name": "search_sources", "arguments": args},
    }).encode()
    req = urllib.request.Request(
        BASE + "/public/mcp", data=body, method="POST",
        headers={"content-type": "application/json",
                 "accept": "application/json, text/event-stream",
                 "user-agent": "opendata-best-skill-gen"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)["result"]
    return res["structuredContent"]["matches"]


def main():
    packs = get("/packs")["packs"]
    wanted = {s: p["vertical"] for p in packs for s in p["sites"]}
    known = {v for _, vs in GROUPS for v in vs}

    info = {}
    for m in search(""):
        info[m["site"]] = m
    seen = {m.get("category") for m in info.values() if m.get("category")}
    for cat in sorted(seen | set(CATEGORIES)):
        for m in search("", cat):
            info[m["site"]] = m
    for slug in sorted(set(wanted) - set(info)):
        for m in search(slug):
            if m["site"] == slug:
                info[slug] = m
    missing = sorted(set(wanted) - set(info))
    if missing:
        sys.exit(f"no catalog entry for: {missing}")
    # The catalog is the source of truth: include sources that no pack lists.
    for s, m in info.items():
        wanted.setdefault(s, m.get("vertical") or vertical_of(m.get("category")))
    other = sorted({v for v in wanted.values() if v not in known})
    groups = GROUPS + ([("Other", other)] if other else [])
    today = datetime.date.today().isoformat()

    lines = [
        "# Sources by vertical",
        "",
        f"Snapshot of {len(wanted)} sources available through `https://ai.opendata.best/mcp`, generated",
        f"from the live catalog on {today}. The catalog changes; `search_sources` with a site or",
        "category word is the current source of truth. Use the slug in `describe_source` and",
        "`run_extraction`. Prices are per delivered row; `max rows` is the most one job returns.",
        "",
    ]
    for title, verticals in groups:
        sites = sorted((s for s, v in wanted.items() if v in verticals), key=lambda s: info[s]["title"].lower())
        if not sites:
            continue
        lines += [f"## {title} ({len(sites)})", "", "| Slug | Source | Endpoints | Price/row | Max rows | What you get |",
                  "|---|---|---|---|---|---|"]
        for s in sites:
            m = info[s]
            price = m.get("unitPriceMicrousd")
            price_s = f"${price / 1_000_000:.3f}" if isinstance(price, (int, float)) else "see describe_source"
            desc = (m.get("shortDescription") or "").replace("|", "/")
            lines.append(f"| `{s}` | {m['title']} | {', '.join(m.get('endpoints', []))} | {price_s} | {m.get('maxRows', '')} | {desc} |")
        lines.append("")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines))
    print(f"wrote {OUT} ({len(wanted)} sources)")


if __name__ == "__main__":
    main()
