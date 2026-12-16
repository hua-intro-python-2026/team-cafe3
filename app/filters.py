def orders_of(orders, item):

    """ΕΠΙΣΤΡΕΦΕΙ ΝΕΑ ΛΙΣΤΑ ΜΕ ΤΙΣ ΠΑΡΑΓΓΕΛΙΕΣ TOY ΠΡΟΙΟΝΤΟΣ ΙΤΕΜ, ΜΕ ΤΗΝ ΙΔΙΑ ΣΕΙΡΑ ΠΟΥ ΕΙΝΑΙ ΣΤΟ ORDERS. ΑΝ  Η ΛΙΣΑ ΕΙΝΑΙ ΑΔΕΙΑ ΤΟΤΕ 
ΕΠΙΣΤΡΕΦΕΙ []. Η ΛΙΣΤΑ ORDERS ΠΑΡΑΜΕΝΕΙ ΑΝΕΠΑΦΗ"""

    new_list = []
    for products in orders:
        if products["item"] == item :
            new_list.append(products)
    return(new_list)       