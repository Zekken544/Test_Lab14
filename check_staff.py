#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
PLACEHOLDERS = {"-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}
REQUIRED = (
    "staff_id", "lastname", "firstname", "unit_id", "unit_name",
    "job_title", "education", "email", "hire_date", "updated_at",
)


def is_missing(value):
    text = (value or "").strip()
    return not text or text in PLACEHOLDERS


def check_uniqueness(rows):
    found = []
    seen_rows = set()
    people = {}
    for number, row in rows:
        key = tuple(sorted(row.items()))
        if key in seen_rows:
            found.append((number, "U1 яг ижил мөр"))
        seen_rows.add(key)

        staff_id = row["staff_id"]
        person = (row["lastname"], row["firstname"])
        if not is_missing(staff_id):
            previous = people.setdefault(staff_id, person)
            if previous != person:
                found.append((number, "U2 ID өөр хүнд давхар олгогдсон"))
    return found


def check_completeness(rows):
    found = []
    for number, row in rows:
        for field in REQUIRED:
            if is_missing(row.get(field)):
                found.append((number, f"C1 шаардлагатай утга дутуу: {field}"))
        for field in ("ext_phone", "room"):
            if (row.get(field) or "").strip() in PLACEHOLDERS:
                found.append((number, f"C2 орлуулагч утга: {field}"))
    return found


# ------------------------------------------------------------------ Validity
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
    "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч",
    "Номын санч", "Инженер", "Менежер",
}


def parse_date(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def check_validity(rows):
    found = []
    patterns = {
        "staff_id": ("V1", r"S[0-9]{5}"),
        "email": ("V2", r"[^@\s,;]+@[^@\s.,;]+(?:\.[^@\s.,;]+)+"),
        "ext_phone": ("V3", r"[0-9]{4}"),
        "room": ("V4", r"[0-9]{3}[а-яёөү]?"),
    }
    for number, row in rows:
        for field, (code, pattern) in patterns.items():
            value = row[field]
            if not is_missing(value) and not re.fullmatch(pattern, value):
                found.append((number, f"{code} буруу формат: {field}"))
        for field in ("hire_date", "updated_at"):
            value = row[field]
            if is_missing(value):
                continue
            parsed = parse_date(value)
            if parsed is None:
                found.append((number, f"V5 буруу огноо: {field}"))
            elif field == "hire_date" and parsed > AS_OF:
                found.append((number, "V6 hire_date as-of огнооноос хойш"))
    return found


def check_consistency(rows):
    import unicodedata

    found = []
    for number, row in rows:
        for field in ("lastname", "firstname"):
            value = row[field]
            if is_missing(value):
                continue
            valid = all(
                char == "-" or (
                    char.isalpha() and
                    "CYRILLIC" in unicodedata.name(char, "")
                )
                for char in value
            )
            if not valid:
                found.append((number, f"S1 кирилл нэр/зайны зөрчил: {field}"))
        if not is_missing(row["education"]) and row["education"] not in EDUCATION:
            found.append((number, "S2 education жагсаалтаас гадуур"))
        if not is_missing(row["job_title"]) and row["job_title"] not in JOB_TITLES:
            found.append((number, "S3 job_title жагсаалтаас гадуур"))
    return found


def check_accuracy(rows, units):
    found = []
    for number, row in rows:
        unit_id = row["unit_id"]
        if is_missing(unit_id):
            continue
        if unit_id not in units:
            found.append((number, "A1 unit_id лавлахад байхгүй"))
        elif not is_missing(row["unit_name"]) and row["unit_name"] != units[unit_id]:
            found.append((number, "A2 unit_name лавлахтай таарахгүй"))
    return found


def check_timeliness(rows):
    found = []
    cutoff = date(2024, 9, 1)
    for number, row in rows:
        parsed = parse_date(row["updated_at"])
        if parsed is not None and parsed < cutoff:
            found.append((number, "T1 updated_at хоёр жилээс хуучин"))
    return found


def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    counts = Counter(tuple(row[field] for field in qi) for _, row in rows)
    return [
        number for number, row in rows
        if counts[tuple(row[field] for field in qi)] == 1
    ]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
