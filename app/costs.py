def order_total(price,quantity,is_student):
    """Η ΠΑΡΑΠΑΝΩ ΕΙΝΑΙ ΜΙΑ ΣΥΑΝΡΤΗΣΗ Η ΟΠΟΙΑ ΕΛΕΓΧΕΙ ΤΟ ΣΥΝΟΛΙΚΟ ΠΟΣΟ ΠΟΥ ΚΑΛΕΙΤΑΙ ΝΑ ΠΛΗΡΩΣΕΙ ΚΑΠΟΙΟΣ
    
    Ο ΤΥΠΟΣ ΥΠΟΛΟΓΙΣΜΟΥ ΕΙΝΑΙ price * quantity

    AN KAΠΟΙΟΣ ΕΙΝΑΙ ΦΟΙΤΗΤΗΣ ΕΧΕΙ 20% ΕΚΠΤΩΣΗ(is_student = True )

    AN EXOYMΕ ΑΡΝΗΤΙΚΕΣ 'H MHΔΕΝΙΚΕΣ ΤΙΜΕΣ, ΕΠΙΣΤΡΕΦΕΙ 0.0

    ΟΙ ΤΙΜΕΣ ΣΤΡΟΓΓΥΛΟΠΟΙΟΥΝΤΑΙ ΣΤΑ ΔΥΟ ΨΗΦΙΑ


    """

    if quantity <= 0:
        return(0.0)
    total = price * quantity
    if is_student == True:
            total = total-(total*20/100)
    return(round(total, 2))

