"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

# TODO: U2 болон бусад 5 хэмжүүрийн тестүүд

import pytest
from check_staff import (
    check_completeness, check_validity, check_consistency,
    check_accuracy, check_timeliness, k_anonymity,
)

UNITS = {"U01": "Компьютерийн ухааны тэнхим"}


@pytest.mark.parametrize(
    ("checker", "changes", "code"),
    [
        (check_completeness, {"email": ""}, "C1"),
        (check_validity, {"email": "a@@example.edu"}, "V2"),
        (check_consistency, {"firstname": "Бoлд"}, "S1"),
        (check_timeliness, {"updated_at": "2024-08-31"}, "T1"),
    ],
)
def test_dimension_detects_defect(checker, changes, code):
    assert any(reason.startswith(code) for _, reason in checker(rows_of(row(**changes))))


@pytest.mark.parametrize(
    "checker",
    [check_completeness, check_validity, check_consistency, check_timeliness],
)
def test_dimension_accepts_clean_row(checker):
    assert checker(rows_of(row())) == []


def test_u2_reused_id_for_different_person():
    result = check_uniqueness(rows_of(row(), row(firstname="Сүх")))
    assert result == [(3, "U2 ID өөр хүнд давхар олгогдсон")]


def test_accuracy_detects_unknown_unit():
    assert check_accuracy(rows_of(row(unit_id="U99")), UNITS)[0][1].startswith("A1")


def test_accuracy_detects_wrong_name():
    assert check_accuracy(rows_of(row(unit_name="Буруу нэр")), UNITS)[0][1].startswith("A2")


def test_accuracy_accepts_reference_match():
    assert check_accuracy(rows_of(row()), UNITS) == []


def test_timeliness_accepts_exact_cutoff():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []


def test_placeholder_is_completeness_only():
    data = rows_of(row(email="0", room="мэдээлэл байхгvй"))
    assert len(check_completeness(data)) == 2
    assert check_validity(data) == []


def test_optional_blank_fields_are_allowed():
    data = rows_of(row(ext_phone="", room=""))
    assert check_completeness(data) == []
    assert check_validity(data) == []


def test_validity_detects_invalid_and_future_dates():
    data = rows_of(row(hire_date="2026-09-02", updated_at="2026-02-30"))
    codes = {reason.split()[0] for _, reason in check_validity(data)}
    assert codes == {"V5", "V6"}


def test_k_anonymity_returns_only_single_combinations():
    data = rows_of(row(), row(staff_id="S10002"), row(education="Доктор"))
    assert k_anonymity(data) == [4]
