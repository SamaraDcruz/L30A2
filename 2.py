class Empolyee:
    def __init__(self):
        print("Employee object created (IN).")

    def __del__(self):
        print("Employee object deleted (OUT).")

def create_and_delete():
    emp = Empolyee()     # object created
    del emp              # object deleted



# Calling the function
create_and_delete()