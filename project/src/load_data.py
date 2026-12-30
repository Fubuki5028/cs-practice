import csv
from datetime import datetime

NUMERIC_COLUMNS = ("Sales", "Quantity", "Discount", "Profit")


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def parse_date(text):
    fmt = "%m/%d/%Y" if "/" in text else "%m-%d-%Y"
    return datetime.strptime(text, fmt)


def convert_row(row):
    new_row = dict(row)
    for column in NUMERIC_COLUMNS:
        new_row[column] = float(row[column])
    new_row["Order Date"] = parse_date(row["Order Date"])
    new_row["Ship Date"] = parse_date(row["Ship Date"])
    return new_row


def load_rows(path):
    return [convert_row(row) for row in read_csv(path)]
