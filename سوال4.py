# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 17:39:44 2026

@author: (^STARS^)
"""

book={"title" : "python",
      "author": "Ahmadi", 
      "publisher": "Danesh",
      "year": 2024, 
      "pages": 350 
      }
print(book)              #قسمت1
print(book["title"])     #قسمت2
print(len(book.keys()))  #قسمت3
book["year"]= 2025       #قسمت4  
book["pric"]= 450000     #قسمت5
x=book.pop("publisher")  #قسمت6
print(x)
print(book.keys())     #قسمت7
print(book.values())   #قسمت8
for key, value in book.items(): #قسمت9
    print(key, value)


student={"name" : "ali",              #چالش
         "lest-name" : "sadati",
         "age": 18,
         "field" : "math",
         "avg" :  19.25
    }

for key, value in student.items(): 
    print(key, value)

