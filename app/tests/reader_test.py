import csv
import tempfile
from pathlib import Path
from app.reader import read_csv_files

def test_read_csv_files():
    with tempfile.TemporaryDirectory() as tmpdir:
        f1 = Path(tmpdir) / "test1.csv"
        f2 = Path(tmpdir) / "test2.csv"

        for f, data in [(f1, [("test1", "xing", "9949", "4.9")]),
                        (f2, [("test2", "zenn", "6969", "4.7"), ("test3", "kerg", "11499", "4.8")])]:
            with open(f, "w", newline="", encoding="utf-8") as fh:
                writer = csv.writer(fh)
                writer.writerow(["name", "brand", "price", "rating"])
                writer.writerows(data)

        records = read_csv_files([str(f1), str(f2)])
        assert len(records) == 3
        assert records[0]["brand"] == "xing"
        assert records[0]["rating"] == 4.9
        assert isinstance(records[0]["rating"], float)