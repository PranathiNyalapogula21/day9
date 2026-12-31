class calculator:
    def add(self,*args):
        return sum(args)

obj=calculator()
print("sum of 2 numbers:",obj.add(10,20))
print("sum of 3 numbers:",obj.add(10,20,30))
print("sum of 4 numbers:",obj.add(10,20,30,40))