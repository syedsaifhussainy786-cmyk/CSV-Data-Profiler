import argparse
import csv
import json
import math


def profile(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        headers = next(reader, [])
        if not headers or len(set(headers)) != len(headers) or any(not h.strip() for h in headers):
            raise ValueError("CSV must have unique, non-empty column names")
        rows = []
        for line, row in enumerate(reader, 2):
            if len(row) != len(headers):
                raise ValueError(f"Invalid column count at row {line}")
            rows.append(row)
    columns = {}
    for i, name in enumerate(headers):
        values = [row[i].strip() for row in rows if row[i].strip()]
        result = {"missing": len(rows) - len(values), "unique": len(set(values))}
        try:
            nums = [float(v) for v in values]
            if nums and all(math.isfinite(n) for n in nums):
                result.update(min=min(nums), max=max(nums), mean=math.fsum(n / len(nums) for n in nums))
        except ValueError:
            pass
        columns[name] = result
    return {"rows": len(rows), "columns": columns}


def main():
    parser = argparse.ArgumentParser(description="Profile a CSV file")
    parser.add_argument("path")
    args = parser.parse_args()
    try:
        print(json.dumps(profile(args.path), ensure_ascii=False, indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
