import csv
import re
import sys

filename = sys.argv[1]

with open(filename, encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

issues = 0
email_rows = {}

print("Data rows:", len(rows))

if len(rows) != 20:
    print(f"Row count: expected 20, found {len(rows)}")
    issues += 1

# Header is row 1, so data starts at row 2.
for number, row in enumerate(rows, start=2):
    for field in ("name", "email", "age", "country", "role"):
        if not (row.get(field) or "").strip():
            print(f"Row {number}: empty field: {field}")
            issues += 1

    email = (row.get("email") or "").strip()
    if not re.fullmatch(r"[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+", email):
        print(f"Row {number}: invalid email: {email!r}")
        issues += 1

    if email:
        email_rows.setdefault(email, []).append(number)

    try:
        age = float(row.get("age") or "")
        if not 0 < age < 120:
            print(f"Row {number}: age outside range: {age}")
            issues += 1
    except ValueError:
        print(f"Row {number}: age is not numeric")
        issues += 1

for email, numbers in email_rows.items():
    if len(numbers) > 1:
        print(f"Rows {numbers}: duplicate email: {email}")
        issues += 1

print("Issues:", issues)
sys.exit(1 if issues else 0)