class bankaccount:
    def __init__(self,balance):
        self._balance =balance

    def get_balance(self):
        return self._balance

    def set_balance(self,amount):
        if amount>=0:
            self._balance=amount
        else:
            print("invalid balance")

obj=bankaccount(5000)
print("initial balance:",obj.get_balance())

obj.set_balance(8000)
print("updated balance:",obj.get_balance())

obj.set_balance(-2000)