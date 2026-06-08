#!/usr/bin/env python3

class Book:
    def __init__(self,title,page_count):
        # initialize the book object with a title and page count
        self._page_count = None
        # attribute to store validated page count
        self.title = title
        self.page_count = page_count
        # using settter to validate input
    
    @property    
    def page_count(self):
        # getter method for page_count
        return self._page_count
    
    @page_count.setter
    def page_count(self, value):
        # setter method with validation
        # Ensures page_count is an integer, otherwise it will print an error message
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")
    
    def turn_page(self):
        # a page turning simulation method in the book
        print("Flipping the page...wow, you read fast!")                