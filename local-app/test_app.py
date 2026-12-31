from app import analyze
assert len(analyze(["Product expired", "Good quality"])["safety_review_flags"]) == 1
assert analyze([])["review_count"] == 0
