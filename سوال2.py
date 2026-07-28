# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 13:02:40 2026

@author: (^STARS^)
"""

students=("رضا","علی","محمد","زهرا","علی")
print(students)  #قسمت1
print(len(students))  #قسمت2
print(students[3]) #قسمت3
if "علی" in students:
    print("وحود دارد") #قسمت4
else:
    print("وجود ندارد")
count=0      #قسمت5
for c in students:
    if c == "علی":
      count+=1
print(count)
print(students.index("رضا"))  #قسمت 6
print(students[:2]) #قسمت7
for student in students:  #قسمت8
    print(student)
student=list(students) #قسمت9
student.append("سارا")
print(student)
name=input("نام مورد نظر خود را وارد کنید:")
if name in students:
       print(students.index(name))
else:
       print("این نام در تاپل موجود نیست")
      
    


