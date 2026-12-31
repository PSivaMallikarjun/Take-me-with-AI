import argparse
import json
import re
from collections import Counter

def analyze(reviews):
    flags = []
    for i, review in enumerate(reviews):
        words = set(re.findall(r"\w+", review.lower()))
        hits = words & {"contaminated", "adulterated", "unsafe", "mold", "expired", "poison", "injury"}
        if hits:
            flags.append({"review_index": i, "terms": sorted(hits), "text": review})
    return {"review_count": len(reviews), "safety_review_flags": flags,
            "note": "Flags require human verification and do not establish contamination."}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("reviews", help="JSON file containing an array of review strings")
    with open(p.parse_args().reviews, encoding="utf-8") as f:
        reviews = json.load(f)
    if not isinstance(reviews, list) or not all(isinstance(r,str) for r in reviews):
        raise SystemExit("Expected an array of strings")
    print(json.dumps(analyze(reviews), indent=2))
