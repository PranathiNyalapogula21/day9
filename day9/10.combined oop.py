from abc import ABC, abstractmethod


# Decorator
def product_logger(func):
    def wrapper(self):
        print("\nDisplaying Product Details...")
        func(self)
    return wrapper


# Abstract Parent Class
class Product(ABC):

    def __init__(self, product_name, price):
        self.__product_name = product_name
        self.__price = price

    # Getter methods
    def get_product_name(self):
        return self.__product_name

    def get_price(self):
        return self.__price

    # Setter methods
    def set_product_name(self, name):
        self.__product_name = name

    def set_price(self, price):
        if price >= 0:
            self.__price = price
        else:
            print("Invalid product price")

    @abstractmethod
    def calculate_discount(self):
        pass

    @abstractmethod
    def display_details(self):
        pass


# Child Class 1
class Electronics(Product):

    def calculate_discount(self):
        return self.get_price() * 0.10

    @product_logger
    def display_details(self):
        print("Product:", self.get_product_name())
        print("Original Price:", self.get_price())
        print("Discount:", self.calculate_discount())
        print("Final Price:", self.get_price() - self.calculate_discount())


# Child Class 2
class Clothing(Product):

    def calculate_discount(self):
        return self.get_price() * 0.20

    @product_logger
    def display_details(self):
        print("Product:", self.get_product_name())
        print("Original Price:", self.get_price())
        print("Discount:", self.calculate_discount())
        print("Final Price:", self.get_price() - self.calculate_discount())


# Creating objects
obj1 = Electronics("Laptop", 50000)
obj2 = Clothing("Shirt", 2000)

# Displaying details
obj1.display_details()
obj2.display_details()