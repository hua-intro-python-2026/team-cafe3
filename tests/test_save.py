import pytest

from app.storage import save_records


def test_save_records_normal(tmp_path):
  data = tmp_path / "records.csv"
  records = [
      {"item": "coffee", "quantity": 2, "price": 2.5},
      {"item": "tea", "quantity": 1, "price": 2.0},
  ]
  count = save_records(records, data)
  assert count == 2
  lines = data.read_text(encoding="utf-8").splitlines()
  assert lines == [
      "item,quantity,price",
      "coffee,2,2.5",
      "tea,1,2.0",
  ]


def test_save_records_empty(tmp_path):
  data = tmp_path / "records.csv"
  count = save_records([], data)
  assert count == 0
  lines = data.read_text(encoding="utf-8").splitlines()
  assert lines == ["item,quantity,price"]


def test_save_records_utf8_and_overwrite(tmp_path):
  data = tmp_path / "records.csv"
  data.write_text("item,quantity,price\nold,9,9.9\n", encoding="utf-8")
  records = [{"item": "καφές", "quantity": 3, "price": 1.8}]
  count = save_records(records, data)
  assert count == 1
  lines = data.read_text(encoding="utf-8").splitlines()
  assert lines == [
      "item,quantity,price",
      "καφές,3,1.8",
  ]
  import pytest


def test_save_records_invalid_path():
  with pytest.raises(FileNotFoundError):
    save_records(
        [{"item": "coffee", "quantity": 1, "price": 1.0}],
        "/invalid_folder/records.csv",
    )