class payment:
    def make_payment(self):
        print("making payment")

class creditcard(payment):
    def make_payment(self):
        print("payment made using credit card")

class upi(payment):
    def make_payment(self):
        print("payment made using upi")

class cash(payment):
    def make_payment(self):
        print("payment made using cash")

obj1 = creditcard()
obj2=upi()
obj3=cash()