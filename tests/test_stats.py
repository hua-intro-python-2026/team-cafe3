from app.stats import revenue


def test_empty_orders():
    assert revenue([]) == 0


def test_revenue_calculation():
    orders = [
        {"item": "Toast", "quantity": 2, "price": 2.50},  # 5.00
        {"item": "Coffee", "quantity": 1, "price": 2.80},  # 2.80
    ]
    assert revenue(orders) == 7.80


def test_order_list_unchanged():
    orders = [{"item": "Toast", "quantity": 2, "price": 2.50}]
    revenue(orders)
    assert orders == [{"item": "Toast", "quantity": 2, "price": 2.50}]