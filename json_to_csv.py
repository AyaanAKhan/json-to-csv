#!/usr/bin/env python3
"""
json-to-csv
===========

This script converts a JSON array of objects to CSV format. It reads the JSON
from standard input and writes the CSV to standard output. The header row is
constructed from the union of keys present in all objects. Missing values are
written as empty strings.

Example usage:

    cat input.json | python json_to_csv.py > output.csv

"""

import csv
import json
import sys
from typing import Dict, Iterable, List, Set


def infer_fields(rows: Iterable[Dict[str, object]]) -> List[str]:
    """Return a sorted list of all keys present in any row."""
    fields: Set[str] = set()
    for row in rows:
        fields.update(row.keys())
    return sorted(fields)


def write_csv(rows: Iterable[Dict[str, object]], fields: List[str]) -> None:
    """Write rows to CSV on stdout using the given fieldnames."""
    writer = csv.DictWriter(sys.stdout, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        # Fill missing keys with empty strings
        normalized = {field: row.get(field, "") for field in fields}
        writer.writerow(normalized)


def main() -> None:
    data = json.load(sys.stdin)
    if not isinstance(data, list):
        raise SystemExit("Input JSON must be an array of objects")
    # Determine header fields
    fields = infer_fields(data)
    # Output CSV
    write_csv(data, fields)


if __name__ == "__main__":
    main()