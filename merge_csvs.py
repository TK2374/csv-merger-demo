"""
merge_csvs.py - merge many CSV files into one.

Usage:
    python merge_csvs.py                         (uses sample_data/ and writes merged.csv)
    python merge_csvs.py my_folder result.csv    (your own folder and output name)

- Reads every .csv file in the folder.
- Files can have different columns: the result has all of them, empty where missing.
- Adds a "source_file" column so you can see where each row came from.
Only the Python standard library is used. Nothing to install.
"""
import csv
import sys
from pathlib import Path


def merge(folder, output):
    folder, output = Path(folder), Path(output)
    files = sorted(p for p in folder.glob("*.csv") if p.resolve() != output.resolve())
    if not files:
        print(f"No .csv files found in {folder}")
        return 1

    columns, rows = [], []
    for path in files:
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for name in reader.fieldnames or []:
                if name not in columns:
                    columns.append(name)
            for row in reader:
                row["source_file"] = path.name
                rows.append(row)
    columns.append("source_file")

    with open(output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns, restval="")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Merged {len(files)} files, {len(rows)} rows -> {output}")
    return 0


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "sample_data"
    output = sys.argv[2] if len(sys.argv) > 2 else "merged.csv"
    sys.exit(merge(folder, output))
