# json-to-csv

Converts a JSON array of objects to CSV and writes the result to standard output.

## Usage

This utility reads a JSON array from standard input and writes a CSV file to
standard output. It infers the union of keys across all objects to form the
header row. Fields missing in a given object are filled with empty strings.

```bash
cat data.json | python json_to_csv.py > data.csv
```

For example, given the following `data.json`:

```json
[
  {"name": "Alice", "age": 30},
  {"name": "Bob", "city": "New York"},
  {"name": "Charlie", "age": 25, "city": "San Francisco"}
]
```

Running the script will produce a CSV with columns `age`, `city`, and `name`.