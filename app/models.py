class Order:
 

    def __init__(self, item, quantity,price):
        """ ΑΠΟΘΗΚΕΥΟΝΑΤΙ ΟΙ 3 ΜΕΤΑΒΛΗΤΕΣ ΚΑΙ ΕΜΦΑΝΙΖΕΙ
  VALUEERROR ΑΝ Η ΠΟΣΟΤΗΤΑ ΕΙΝΑΙ ΙΣΗ Ή ΜΙΚΡΟΤΤΕΡΗ ΑΠΟ 0 """
        if quantity <= 0:
                raise ValueError("H ΠΟΣΟΤΗΤΑ ΠΡΕΠΕΙ ΝΑ ΕΙΝΑΙ ΜΕΓΑΛΥΤΕΡΗ ΑΠΟ 0")
        if price < 0:
                raise ValueError("H ΤΙΜΗ ΔΕΝ ΠΡΕΠΕΙ ΝΑ ΕΙΝΑΙ ΑΡΝΗΤΙΚΗ ")
        self.item = item
        self.quantity = quantity
        self.price = price
        
        
    def total(self):
        """ ΕΠΙΣΤΡΕΦΕΙ ΤΟ ΣΥΝΟΛΟ (ΠΟΣΟΤΗΤΑ Χ ΤΙΜΗ) """
        total = self.quantity * self.price
        return(total)
     
    def to_dict(self):
        """ΕΠΙΣΤΡΕΦΕΙ ΕΝΑ ΛΕΞΙΚΟ ΜΕ ΤΙΣ ΜΕΤΑΒΛΗΤΕΣ ΤΗΣ INIT ΜΕΣΑ"""
        order_dict = {"item": self.item, "quantity":  self.quantity, "price" : self.price }
        return(order_dict)
    def __repr__(self):    
        """ ΕΠΙΣΤΡΕΦΕΙ ΜΟΡΦΗ ΚΑΤΑΝΟΗΤΗ (Π.Χ Τoast,2,2.5)"""
        return f"Order({self.item!r}, {self.quantity!r}, {self.price!r})"