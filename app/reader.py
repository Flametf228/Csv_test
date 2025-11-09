import csv
from pathlib import Path
from typing import List, Dict

def read_csv_files(paths: List[str]) -> List[Dict]:
    records = []
    for path in paths:
        if not Path(path).is_file():
            raise FileNotFoundError(f"File not found: {path}")
        with open(path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["rating"] = float(row["rating"])
                records.append(row)
    return records