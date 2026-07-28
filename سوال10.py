# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 21:09:51 2026

@author: (^STARS^)
"""

with open("text.txt", "w", encoding="utf-8") as file:
    file.write("python programming")
count = 0 
with open("text.txt", "r", encoding="utf-8") as file: 
    while True: 
        ch = file.read(1) 
 
        if ch == "": 
            break 
        print(ch) 
        
        if ch.isalpha(): #چالش
            count += 1 
print("تعداد کاراکترها:", count)
    
    