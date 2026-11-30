import time
import threading
import datetime

class Product:
    def __init__(self,pid,name,__price,qty):
        self.pid=pid
        self.name=name
        self.__price=__price
        self.qty=qty

    def get_price(self,__price):
        if __price>0:
            self.price=__price

    def set_price(self):
        self.__price=__price

    def display(self):
        print("Product ID:",self.pid)
        print("Product Name:",self.name)
        print("Product Price:",self.__price)
        print("Product Quantity:",self.qty)

    def calculate_bill(self):
        total_price=self.__price*self.qty

        if total_price>5000:
            dis=(total_price*10)/100
            return dis
        else:
            return total_price

class ShoppingCart:
    def __init__(self,prod_name):
        self.prod_name=prod_name
        self.products=[]
    def add_product(self,product):
        self.products.append(product)

    def display_cart(self):
        for product in self.products:
            product.display()

p1=Product(1,"Book",40,1)
p2=Product(2,"Pen",10,5)
sc=ShoppingCart("Amazon")
sc.add_product(p1)
sc.add_product(p2)
p1.display()
p2.display()



