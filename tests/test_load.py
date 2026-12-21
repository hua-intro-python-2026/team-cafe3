from app.storage import load_records

def test_bad_quantity_is_skipped(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("item,quantity,price\nToast,2,2.50\nCoffee,two,2.80\n", encoding="utf-8")
    assert load_records(data) == [{"item": "Toast", "quantity": 2, "price": 2.50}]

def test_only_header(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("item,quantity,price\n", encoding="utf-8")
    assert load_records(data) == []

def test_normal(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("item,quantity,price\nToast,2,2.50\nCoffee,2,2.80\n", encoding="utf-8")
    assert load_records(data) == [{"item": "Toast", "quantity": 2, "price": 2.50},
                                  {"item": "Coffee", "quantity": 2, "price": 2.80}]
