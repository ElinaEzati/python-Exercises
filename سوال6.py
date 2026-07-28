# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 19:09:33 2026

@author: (^STARS^)
"""


    
scores = list(map(int, input("پنج نمره را وراد کنید").split()))  #قسمت1
print(scores)          #قسمت2
sum=0                      #قسمت 3    
for i in scores:
    sum+=i
print("مجموع",sum)
avg=1              #قسمت4
for i in scores:
    avg=sum/len(scores) #چالش
print("میانگین",avg)    #قسمت5
print("بیشترین نمره", max(scores)) #قسمت6
print("کمترین نمره",min(scores))     #قسمت7

