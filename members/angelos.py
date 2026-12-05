name="ANGELOS KAZOURIS"
background="Banking and Financial Management"
goal="Learning about Computer Science"
print(f"Το όνομά μου είναι {name}, το υπόβαθρό μου είναι {background}, και θέλω να μάθω {goal}.")


def is_open(current_hour):
    """Ελέγχει αν η καφετέρια είναι ανοιχτή βάσει της τρέχουσας ώρας.

    Ωράριο λειτουργίας:
    Πρωινό: 08:00 έως 16:00 
    Απόγευμα: 18:00 έως 22:00 

    Επιστρέφει True αν είναι εντός, αλλιώς False.
    """
    open_morning = 8
    close_morning = 16
    open_afternoon = 18
    close_afternoon = 22

    if open_morning <= current_hour <= close_morning:
        return True
    elif open_afternoon <= current_hour <= close_afternoon:
        return True
    else:
        return False

    assert is_open(10)==True
    assert is_open(23)==False
    assert is_open(8)==True