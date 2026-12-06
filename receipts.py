# Creates and saves receipts

# product sample
product_sample = [
    {"product_id": 1,  "product_name": "bananas",                "price": 1.86, "tax_rate": 0,      "quantity": 2},
    {"product_id": 2,  "product_name": "Top Ramen",              "price": 0.20, "tax_rate": 0,      "quantity": 10},
    {"product_id": 3,  "product_name": "Lucerne Mexican Cheese", "price": 4.99, "tax_rate": 0,      "quantity": 1},
    {"product_id": 4,  "product_name": "Hollywood Mayo",         "price": 2.79, "tax_rate": 0,      "quantity": 1},
    {"product_id": 5,  "product_name": "Kikkoman Soy Sauce",     "price": 1.09, "tax_rate": 0,      "quantity": 3},
    {"product_id": 6,  "product_name": "whole milk 1 gal",       "price": 3.49, "tax_rate": 0,      "quantity": 2},
    {"product_id": 7,  "product_name": "large eggs 12ct",        "price": 2.99, "tax_rate": 0,      "quantity": 1},
    {"product_id": 8,  "product_name": "paper towels 6pk",       "price": 8.99, "tax_rate": 0.0725, "quantity": 1},
    {"product_id": 9,  "product_name": "Coca-Cola 12pk",         "price": 6.49, "tax_rate": 0.0725, "quantity": 2},
    {"product_id": 10, "product_name": "dish soap",              "price": 3.29, "tax_rate": 0.0725, "quantity": 4},
]

# print_receipt function that take 2 arug "items[{}] and cash_given"
def print_receipt(items = [], cash_given = 0):

    header = """
        +-----------------------------------------+
        |              Cal Poly Pomona            |
        |-----------------------------------------|
        |  QTY  PRODUCT                    PRICE  |
        |-----------------------------------------|"""

    total_cost = 0
    items_count = len(items)
    
    print(header)

    for item in items :
        product_name = item["product_name"][0].upper() +  item["product_name"][1:]
        product_quantity = item["quantity"]
        product_total_cost = product_quantity *  item["price"]
        total_cost += product_total_cost
        print(f"\t| {product_quantity:4}  {product_name:22}   {product_total_cost:6.2f} $ |")

    change_due = cash_given - total_cost


    footer = f"""\t|-----------------------------------------|
        |  Subtotal                      {total_cost:6.2f} $ |
        |                                         |
        |  TOTAL                         {total_cost:6.2f} $ |
        |  Cash                          {cash_given:6.2f} $ |
        |  Change Due                    {change_due:6.2f} $ |
        |                                         |
        |  Item Count:  {items_count:4}                      |
        |                                         |
        |               THANK YOU!                |
        +-----------------------------------------+"""

    print(footer)
    print()

# testing feature
def testing():
    given_cash = 100
    print_receipt(product_sample, given_cash)

if __name__ == "__main__":
    testing()


# Receipt Template
"""
+-----------------------------------------+
|              Cal Poly Pomona            |
|-----------------------------------------|
|  QTY  PRODUCT                    PRICE  |
|-----------------------------------------|
|  10   Top Ramen                   1.00  |
|   2   Italian Seasoning           1.98  |
|   1   Lucerne Mexican Cheese 32oz 4.99  |
|   1   Hollywood Mayo              2.79  |
|   1   Kikkoman Soy Sauce          1.09  |
|-----------------------------------------|
|  Subtotal                         12.04 |
|                                         |
|  TOTAL                            12.04 |
|  Cash                             15.04 |
|  Change Due                        3.00 |
|                                         |
|  Item Count:  5                         |
|                                         |
|               THANK YOU!           :F_P:|
+-----------------------------------------+

"""


# Data recive should look like this 
"""
        {
            "product_id": 1,
            "product_name": "bananas",
            "price": 1.86,
            "tax_rate": 0,
            "quantity": 2
        }
"""