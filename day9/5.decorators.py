def log_method(func):
    def wrapper(self):
        print("executong display_details() method..")
        func(self)
    return wrapper

class employee:
    def __init__(self,name,employee_id,salary):
        self.name=name
        self.employee_id = employee_id
        self.salary=salary

    @log_method
    def display_details(self):
        print("employee name:",self.name)
        print("employee id:",self.employee_id)
        print("salary:",self.salary)

obj=employee("rahul",101,30000)
obj.display_details()