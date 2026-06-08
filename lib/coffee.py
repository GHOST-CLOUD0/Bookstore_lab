#!/usr/bin/env python3

class Coffee:
    def __init__(self,size,price):
        # initializing the coffee object with size and price
        self._size = None
        # attribute to store validated size
        self.size = size
        # setter to validate input
        self.price = round(price, 2)
        # store price rounded to 2 decimals
    
    @property    
    def size(self):
        # getter method for size
        return self._size
    
    @size.setter
    def size(self, value):
        # setter method with validation
        # ensures size is one of Small, medium, or Large
        if value in ["Small","Medium","Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")
            
    def tip(self):
        # tipping simulation method for coffee
        # prints a message and increases the price by 1
        print("This coffee is great, here’s a tip!")
        self.price = round(self.price + 1, 2)     