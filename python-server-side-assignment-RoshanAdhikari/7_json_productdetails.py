# 7. Parse a JSON file representing product details (name, price, quantity) and display the
# details in tabular format.

import json
from tabulate import tabulate


with open("7_fooditems.json", "r") as file:
    products = json.load(file)

data = []
# Display items in table
for product in products:
    data.append([
        product["name"],
        product["price"],
        product["quantity"]
    ])
print(tabulate(data, headers=["Name", "Price", "Quantity"] , tablefmt="simple_grid"))