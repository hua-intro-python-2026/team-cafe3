def revenue(orders):
    """Return the total revenue from orders, rounded to 2 decimals."""
    total = 0
    for order in orders:
        total += order["quantity"] * order["price"]
    return round(total, 2)