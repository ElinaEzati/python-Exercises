# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 19:28:35 2026

@author: (^STARS^)
"""

scores = [12, 18, 9, 20, 15, 7, 19, 14] 
result = list(filter(lambda x: x >= 10, scores))
print("نمرات قبولی",result)
print("تعداد قبولی ها", len(result))

numbers = [5, 8, 11, 14, 17, 20, 23]
even = list(filter(lambda y:y%2 == 0, numbers))
print("اعدادزوج:",even)