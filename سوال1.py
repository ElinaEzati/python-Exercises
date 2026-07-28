# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 11:08:39 2026

@author: (^STARS^)
"""

shoping=["برنج","تخم مرغ","شیر","نان",]
for shop in shoping:
 print(shop)
shoping.append("ماست")
shoping.remove("شیر")
print(len(shoping))
if "برنج" in shoping:
    print("وجود دارد")
shoping.sort()
print(shoping)

kalla=input("نام کالا را وراد کنید")
if kalla in shoping:
      shoping.remove(kalla)
      print(shoping)
else:
     print("این کالا وجود ندارد")
