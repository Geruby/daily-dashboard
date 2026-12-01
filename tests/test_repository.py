from datetime import date

import pytest

from expense_dashboard import repository
from expense_dashboard.database import DEFAULT_CATEGORIES, init_db


@pytest.fixture
def db_path(tmp_path):
    path = tmp_path / "test.db"
    init_db(path)
    return path


def test_default_categories_are_created(db_path):
    names = [name for _, name in repository.list_categories(db_path)]
    assert sorted(names) == sorted(DEFAULT_CATEGORIES)


def test_init_db_is_idempotent(db_path):
    init_db(db_path)
    assert len(repository.list_categories(db_path)) == len(DEFAULT_CATEGORIES)


def test_add_and_get_expense(db_path):
    category_id = repository.list_categories(db_path)[0][0]
    repository.add_expense(12.5, " Lunch ", category_id, date(2026, 3, 10), db_path)

    df = repository.get_expenses(date(2026, 3, 1), date(2026, 3, 31), db_path)

    assert len(df) == 1
    assert df.loc[0, "amount"] == 12.5
    assert df.loc[0, "description"] == "Lunch"


def test_get_expenses_filters_by_period(db_path):
    category_id = repository.list_categories(db_path)[0][0]
    repository.add_expense(5, "in", category_id, date(2026, 3, 10), db_path)
    repository.add_expense(7, "out", category_id, date(2026, 4, 10), db_path)

    df = repository.get_expenses(date(2026, 3, 1), date(2026, 3, 31), db_path)

    assert list(df["description"]) == ["in"]


def test_add_expense_rejects_non_positive_amount(db_path):
    category_id = repository.list_categories(db_path)[0][0]
    with pytest.raises(ValueError):
        repository.add_expense(0, "", category_id, date.today(), db_path)


def test_delete_expense(db_path):
    category_id = repository.list_categories(db_path)[0][0]
    expense_id = repository.add_expense(5, "x", category_id, date(2026, 3, 10), db_path)

    assert repository.delete_expense(expense_id, db_path) is True
    assert repository.delete_expense(expense_id, db_path) is False
