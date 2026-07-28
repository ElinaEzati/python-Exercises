# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 17:23:02 2026

@author: (^STARS^)
"""

group1={"علی","رضا","زهرا","محمد"}
group2={"نگار","رضا","سارا","محمد"}
print(group1)             #سوال1
print(group2)
group1.add("امیر")         #سوال2
group1.remove("زهرا")     #سوال3
print(len(group1))       #سوال4
if "محمد" in group1:     #سوال5
    print("وجود دارد")
else:
    print("وجود ندارد")
inter=group1.intersection(group2)     #سوال6
print(inter)
unio=group1.union(group2)  #سوال7
print(unio)

numbers=[5,8,3,8,2,5,10,3,7]   #چالش
s=set(numbers)
print(s)