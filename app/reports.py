from typing import List, Dict
from collections import defaultdict

def average_rating(records: List[Dict]) -> List[Dict]:
    brand_ratings = defaultdict(list)
    for row in records:
        brand_ratings[row["brand"]].append(row["rating"])

    result = [
        {"brand": brand, "average_rating": round(sum(ratings) / len(ratings), 2)}
        for brand, ratings in brand_ratings.items()
    ]
    return sorted(result, key=lambda x: x["average_rating"], reverse=True)

SUPPORTED_REPORTS = {
    "average-rating": average_rating,
}
