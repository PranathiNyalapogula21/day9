from abc import ABC, abstractmethod

class employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass

    def display_company(self):
        print("company: ABC technologies")

class fulltimeemployee(employee):
    def calculate_salary(self):
        print("full time salary: 50000")

class parttimeemployee(employee):
    def calculate_salary(self):
        print("part time salary: 20000")

obj1=fulltimeemployee()
obj2=parttimeemployee()

obj1.display_company()
obj1.calculate_salary()

obj2.display_company()
obj2.calculate_salary()
    