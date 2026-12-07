from app.costs import order_total

def test_price():
    assert order_total(2,2,False)==4

def test_student_discount():
    assert order_total(2,2,True)==3.2

def test_zero_quantity():
    assert order_total(2,0,False)==0.0