import pytest
from app.models import Order

def test_total():
    order = Order("Toast",2,2.5)

    assert order.total() == 5

def test_to_dict():
    order = Order("Toast",2,2.5)
    assert order.to_dict() == {"item": "Toast", "quantity": 2, "price": 2.50}

def test_not_zero():
    
    with pytest.raises(ValueError):
        order = Order("Toast",0,2.5)
