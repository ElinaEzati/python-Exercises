# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 18:16:01 2026

@author: (^STARS^)
"""

library = { 
    "books": [ 
        ("Python", "Ahmadi", 2023), 
        ("Network+", "Karimi", 2022), 
        ("Python", "Ahmadi", 2023) 
    ], 
    "subjects": {"Python", "Network", "Programming"} 
}

print("تعداد کتاب های داخل لیست:", len(library["books"]))  #قسمت1
print("اطلاعات اولین کتاب:",library["books"][0])            #قسمت2
print("عنوان اولین کتاب:",library["books"][0][0])           #قسمت3
library["books"].append(("Linux", "Rahimi", 2024))       #قسمت4
library["subjects"].add("Security")                      #قسمت5
print("تعداد موضوعات موجود:", len(library["subjects"]))   #قسمت6
for title,author,year in library["books"]:  #قسمت7
    print("عنوان:", title)
    print("نویسنده",author)
    print("سال", year)
    print(".........")
    
print(library["subjects"])             #قسمت8
if "Python" in library["subjects"]:   #قسمت9
    print("وجود دارد")
else:
    print("وجود ندارد")
print(library) #قسمت10

library["manager"] = "Ali Ahmadi"  #چالش



