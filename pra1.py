import time
import datetime
import threading
import pram

class Product:
    def __init__(self,pid,name,__price,qty):
        self.pid=pid
        self.name=name
        self.__price=__price
        self.qty=qty

    def display(self):
        print("Product ID",self.pid)
        print("Product Name:",self.name)
        print("Product Price:",self.__price)
        print("Product Quantity:",self.qty)

    def get_price(self):
        return self.__price

    def set_price(self,price):
        if price<=0:
            raise ValueError("Product Price Must be Greater Than zero.")
        self.__price=price

    def total_price(self):
        TotalPrice=self.price()*self.qty
        discount=(TotalPrice*10)/100
        if TotalPrice>5000:
            return TotalPrice-discount
        else:
            return TotalPrice

class ShoppingCart:
    def __init__(self,prod_name):
        self.prod_name=prod_name
        self.products=[]

    def add_product(self,product):
        self.products.append(product)

    def display_cart(self):

        for product in self.products:
            product.display()

class Premium(Product):
    def total_price(self):
        TotalPrice=self.get_price()*self.qty
        discount=discount=(TotalPrice*20)/100
        return TotalPrice-discount

def generate_report(ShoppingCart):
    print("Report Generation Started....")
    time.sleep(2)
    ShoppingCart.display_cart()
    time.sleep(1)
    print("Report Generated.")

try:
    p1=Product(1,"Book",40,2)
    p2=Product(2,"Pen",10,5)
    p3=Premium(3,"Mat",6000,2)



    if product.price<0:
        raise ValueError("Price Should not be Zero")

except Exception as e:
    print("Error:",e)

else:
    p1.display()
    p2.display()
    p3.display()

sc = ShoppingCart("Amazon")
sc.add_product(p1)
sc.add_product(p2)
sc.add_product(p3)

t1 = threading.Thread(target=generate_report, args=(sc,))
t1.start()
t1.join()
print("Order ID:",pram.order_id())
print("Order Date:",pram.order_date())

