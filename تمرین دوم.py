# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 22:52:34 2026

@author: (^STARS^)
"""

from functools import reduce

customers = ["Ali", "Sara", "Reza", "Nima"]
drinks = ["Coffee", "Tea", "Juice", "Latte"]
prices = [80, 40, 60, 120]
counts = [2, 1, 3, 1]

orders = []
for customer, drink, price, count in zip(customers, drinks, prices, counts):
    orders.append({
        "customer": customer,
        "drink": drink,
        "price": price,
        "count": count
    })


for order in orders:
    print(f"{order['customer']} ordered {order['count']} {order['drink']}")

print()


for i, order in enumerate(orders, start=1):
    print(f"Order {i}: {order['customer']} ordered {order['count']} {order['drink']}")

print()


for order in orders:
    order["total"] = order["price"] * order["count"]


for order in orders:
    print(f"{order['customer']} total = {order['total']}")

print()


today_sale = reduce(lambda acc, order: acc + order["total"], orders, 0)
print("Today's Sale :", today_sale)

print()


