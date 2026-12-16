from app.filters import orders_of

from app.records import SAMPLE

def test_empty():
    assert orders_of([], "Toast") == []

def test_no_product():
    assert orders_of(SAMPLE, "Pizza") == []

def test_normal():
    assert orders_of(SAMPLE,"Toast") == [{"item": "Toast", "quantity": 2, "price": 2.50},
                                        {"item": "Toast", "quantity": 1, "price": 2.50}]
