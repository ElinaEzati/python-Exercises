# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 19:50:18 2026

@author: (^STARS^)
"""

students = [" رضا ", " محمد " , " زهرا ", " علی "] 
# سوال1 بله چون یک لیست است
it = iter(students)
print("غضو اول", next(it)) 
print("غضو دوم",next(it)) 
print("غضو سوم",next(it))
print("چالش",next(it))
print("چالش",next(it))
for i  in students:
    print(i)
#در واقع for خودش از next استفاده میکنه ولی اگر بخوایم از next استفاده منیم باید قبلش یک ltertor بسازیم و برای هر داده یک next جدا بزاریم