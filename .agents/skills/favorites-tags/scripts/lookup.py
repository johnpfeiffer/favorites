"""Read local Favorites keywords and titles. No network or writes."""
import argparse
import json
import unicodedata
from collections import defaultdict
from pathlib import Path


def fold(value):
    # Discovery only. Display the original spelling for exact filter matches.
    return "".join(c for c in unicodedata.normalize("NFKD", value.casefold())
                   if c.isalnum())


def matches_term(query, value):
    # Avoid short terms crossing word boundaries (e.g. FDE in Jeff Dean).
    if len(query) <= 3:
        return query == fold(value) or any(fold(word) == query for word in value.split())
    return query in fold(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="one or more tag or title fragments")
    parser.add_argument("--all", action="store_true", help="list all tags and counts")
    parser.add_argument("--limit", type=int, default=3, help="examples per term")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit must be nonnegative")
    if args.all == bool(args.terms) or any(not fold(q) for q in args.terms):
        parser.error("provide search terms containing letters or digits, or use --all")

    labels = defaultdict(list)
    records = []
    for path in sorted(Path("content").glob("*.jsonld")):
        for item in json.loads(path.read_text(encoding="utf-8"))["itemListElement"]:
            records.append(item)
            for tag in dict.fromkeys(item["keywords"]):
                labels[tag].append(item)
    if not records:
        parser.error("no Favorites entries found, run from the repository root")

    names = sorted(labels, key=str.casefold)
    if args.all:
        for name in names:
            print(f"{len(labels[name])}\t{name}")
        return

    entities = json.loads(Path("graph/entities.json").read_text(encoding="utf-8"))["entities"]
    path = Path(__file__).resolve().parents[1] / "references" / "precedents.json"
    precedents = {k.casefold(): v for k, v in json.loads(path.read_text(encoding="utf-8")).items()}
    for term in args.terms:
        query = fold(term)
        matches = [t for t in names if matches_term(query, t)]
        matches.sort(key=lambda t: (t != term, fold(t) != query, -len(labels[t])))
        print(f"{term} | exact records: {len(labels.get(term, []))}")
        prior = precedents.get(term.casefold())
        if term not in labels and prior in labels:
            print(f"  Prior review: {prior} (check meaning)")
            matches = [prior] + [t for t in matches if t != prior]
        for entity in entities:
            if query == fold(entity["name"]) or entity["name"] == prior:
                print(f"  Graph name: {entity['name']}")
        for tag in matches[:8]:
            print(f"  {tag} ({len(labels[tag])})")
        if len(matches) > 8:
            print(f"  {len(matches) - 8} more tags, narrow the query")
        hits = labels[matches[0]] if matches else [
            r for r in records if matches_term(query, r["name"])]
        if not hits:
            print("  No matching tags or titles")
            continue
        if not args.limit:
            continue
        print(f"  Examples for {matches[0]}" if matches else "  Title matches only")
        # Spread examples across categories before repeating any one category.
        first, rest = {}, []
        for item in hits:
            category = item["keywords"][0] if item["keywords"] else None
            if category in first:
                rest.append(item)
            else:
                first[category] = item
        for item in (list(first.values()) + rest)[:args.limit]:
            print(f"    {item['name']} | {', '.join(item['keywords'])}")


if __name__ == "__main__":
    main()
