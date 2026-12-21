"""Load and save the team's records in data/records.csv."""
import csv

def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""
    orders = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            try:
                row["quantity"] = int(row["quantity"])
                row["price"] = float(row["price"])
            except ValueError:
                                continue
            orders.append(row)
        return orders


def save_records(records, path):
    """records is a list of dictionaries, each with keys "item", "quantity", "price".
    Write them to the file at path in CSV format, with a header row.
    Return the number of records written (not counting the header).
    Overwrite any existing file.
    Use UTF-8 encoding.

    >>> save_records([{"item": "coffee", "quantity": 2, "price": 2.5}], "records.csv")
    1
    """
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "quantity", "price"])
        writer.writeheader()
        writer.writerows(records)
    return len(records)

