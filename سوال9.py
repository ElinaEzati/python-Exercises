# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 20:12:54 2026

@author: (^STARS^)
"""

with open("students.txt", "w", encoding="utf-8") as file:
    file.write("ali\n") 
    file.write("sara\n") 
    file.write("mobina\n") 
with open("students.txt", "r", encoding="utf-8") as file:
    print(file.read())
name=input("نام را وراد کنید")
with open("students.txt", "a", encoding="utf-8") as file:
    file.write("\n" + name)
with open("students.txt", "r", encoding="utf-8") as file:
    print(file.read())
    
with open("students.txt", "r", encoding="utf-8") as file:
 num=0
 for i in file:
      num+=1
      print(f"{num}- {i.strip()}")

    