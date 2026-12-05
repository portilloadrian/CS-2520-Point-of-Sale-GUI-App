# SETUP
import json
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from pathlib import Path
from math import ceil
import cart 
import auth

PRODUCTS_PER_PAGE = 9

# Current product page (0 = Page 1)
current_page = 0


# PRODUCT DATA
data_path = Path(__file__).parent / "data.json"

with open(data_path, encoding="utf-8") as file:
    products = json.load(file)["data"]

filtered_products = products

category_groups = {
    "Produce": ["produce"],
    "Meat & Seafood": ["meat", "seafood"],
    "Dairy & Eggs": ["dairy"],
    "Bread & Pantry": ["bread", "cans", "sauces", "spices"],
    "Snacks": ["snacks"],
    "Frozen Foods": ["frozen"],
    "Drinks": ["drinks"],
    "Alcohol": ["alcohol"],
    "Household": ["household"],
    "Health & Personal Care": ["health", "personal care"],
    "Pets": ["pets"],
    "Baby Supplies": ["baby"],
    "Sports": ["sports"]
}


def show_alert(mssg):
    messagebox.showinfo(title="Alert", message=mssg)

# APPLICATION LAYOUT
window = tk.Tk()
window.title("Py-Mart")
window.geometry("1000x650")
window.minsize(850, 600)

window.grid_columnconfigure(0, weight=1)
window.grid_rowconfigure(1, weight=1)

header = tk.Frame(window, bg="lightblue")
header.grid(row=0, column=0, sticky="ew")

tk.Label(
    header,
    text="Py-Mart",
    font=("Century Gothic", 24, "bold"),
    fg="black",
    bg="lightblue"
).pack(anchor="w", padx=20, pady=(8, 0))

tk.Label(
    header,
    text="Supermarket created using Python",
    fg="black",
    bg="lightblue"
).pack(anchor="w", padx=22, pady=(0, 8))

screen_area = tk.Frame(window)

screen_area.grid(row=1, column=0, sticky="nsew")

screen_area.grid_columnconfigure(0, weight=1)
screen_area.grid_rowconfigure(0, weight=1)

landing_screen = tk.Frame(screen_area)
sign_in_screen = tk.Frame(screen_area)
store_screen = tk.Frame(screen_area)
cart_screen = tk.Frame(screen_area)
checkout_screen = tk.Frame(screen_area)

for screen in [
    landing_screen, store_screen, cart_screen, checkout_screen, sign_in_screen
]:
    screen.grid(row=0, column=0, sticky="nsew")

def show_screen(screen):
    if screen == cart_screen:
        refresh_cart()
    if screen == checkout_screen:
        refresh_checkout()
    screen.tkraise()


# SIGN-IN SCREEN

# Let user decide if they are customer or admin
ttk.Button(
    landing_screen,
    text="Sign in as admin",
    command=lambda: show_screen(sign_in_screen)
).pack(anchor="center", side="bottom", pady=50)

ttk.Button(
    landing_screen,
    text="Customer",
    command=lambda: show_screen(store_screen),
).pack(expand=True, ipadx=10, ipady=5)

# Have user sign in with their admin credentials by reading json file
login_form = ttk.Label(master=sign_in_screen)
login_form.pack(anchor="center")

user_label = ttk.Label(
    master=login_form,
    text="Username:",
    font=("Arial", 11)
    )
user_label.pack(anchor="center", pady=(100,0))

user_entry = ttk.Entry(
    master=login_form, 
    font=("Arial", 11)
    )
user_entry.pack(anchor="center", ipadx=40, ipady=8)

password_label = ttk.Label(
    master=login_form,
    text="Password:",
    font=("Arial", 11)
    )
password_label.pack(anchor="center", pady=(5,0))

password_entry = ttk.Entry(
    master=login_form, 
    font=("Arial", 11)
    )
password_entry.pack(anchor="center", ipadx=40, ipady=8)

def login():
    username = user_entry.get()
    password = password_entry.get()

    if auth.authenticate(username, password):
        # TODO Implement admin view
        return

    show_alert("Mismatch in credentials")

login_button = ttk.Button(
    master=sign_in_screen,
    text="Login",
    command=login
)
login_button.pack(anchor="center", pady=5)




# STORE SCREEN
toolbar = tk.Frame(store_screen)

toolbar.pack(fill="x", padx=20, pady=10)

tk.Label(
    toolbar,
    text="Category:",
).pack(side="left", padx=(0, 8))

category_menu = ttk.Combobox(
    toolbar,
    values=["All Items"] + list(category_groups),
    state="readonly",
    width=25
)

category_menu.set("All Items")

category_menu.pack(side="left")

# TODO: Clear the signed-in user when sign-in is implemented
# Hold off on this for now. Button shouldn't show on customer view
ttk.Button(
    toolbar,
    text="Sign Out",
    command=lambda: show_screen(landing_screen)
).pack(side="right", padx=(8, 0))

ttk.Button(
    toolbar,
    text="Cart Preview",
    command=lambda: show_screen(cart_screen)
).pack(side="right")

navigation = tk.Frame(store_screen)

navigation.pack(side="bottom", fill="x", padx=20, pady=10)

navigation.grid_columnconfigure(1, weight=1)

product_grid = tk.Frame(store_screen)

product_grid.pack(
    fill="both", expand=True, padx=16, pady=(0, 4)
)

for column in range(3):
    product_grid.grid_columnconfigure(
        column, weight=1, uniform="columns"
    )

for row in range(3):
    product_grid.grid_rowconfigure(
        row, weight=1, uniform="rows"
    )

def show_page(page_number):
    global current_page

    total_pages = ceil(len(filtered_products) / PRODUCTS_PER_PAGE)

    if total_pages == 0:
        total_pages = 1

    current_page = page_number

    for widget in product_grid.winfo_children():
        widget.destroy()

    start = current_page * PRODUCTS_PER_PAGE
    page_products = filtered_products[start:start + PRODUCTS_PER_PAGE]

    for index, product in enumerate(page_products):
        card = tk.Frame(
            product_grid,
        )

        card.grid(
            row=index // 3,
            column=index % 3,
            sticky="nsew",
            padx=4,
            pady=4
        )

        tk.Label(
            card,
            text=product["product_name"].title(),
            wraplength=230,
        ).pack(anchor="w", padx=10, pady=(8, 2))

        tk.Label(
            card,
            text=f"{product['stock']} available",
        ).pack(anchor="w", padx=10)

        tk.Label(
            card,
            text=f"${product['price']:.2f}",
        ).pack(anchor="w", padx=10, pady=2)

        ttk.Button(
            card,
            text="Add to Cart",
            command = lambda p=product: cart.cart.add_items(p)
        ).pack(fill="x", padx=10, pady=(2, 8))

    page_label.config(
        text=f"Page {current_page + 1} of {total_pages}"
    )

    if current_page == 0:
        previous_button.config(state="disabled")
    else:
        previous_button.config(state="normal")

    if current_page == total_pages - 1:
        next_button.config(state="disabled")
    else:
        next_button.config(state="normal")

def filter_products(event):
    global filtered_products

    selected = category_menu.get()

    if selected == "All Items":
        filtered_products = products
    else:
        matching_categories = category_groups[selected]

        filtered_products = []
        for product in products:
            for category in product["categories"]:
                if category in matching_categories:
                    filtered_products.append(product)
                    # Stop checking so each product is only added once
                    break

    show_page(0)

category_menu.bind("<<ComboboxSelected>>", filter_products)

previous_button = ttk.Button(
    navigation,
    text="Previous",
    command=lambda: show_page(current_page - 1)
)
previous_button.grid(row=0, column=0)

page_label = tk.Label(navigation)
page_label.grid(row=0, column=1)

next_button = ttk.Button(
    navigation,
    text="Next",
    command=lambda: show_page(current_page + 1)
)
next_button.grid(row=0, column=2)


# CART SCREEN
tk.Label(
    cart_screen,
    text="Your Cart",
).pack(anchor="w", padx=25, pady=(20, 5))

tk.Label(
    cart_screen,
    text="Layout preview — example item only",
).pack(anchor="w", padx=25)

cart_row = tk.Frame(cart_screen)
cart_row.pack(fill="x", padx=25, pady=20)

def remove_from_cart(item):
    cart.cart.remove_items(item)
    refresh_cart()

def refresh_cart():
    for widget in cart_row.winfo_children():
        widget.destroy()

    if len(cart.cart.items) == 0:
        tk.Label(
            cart_row,
            text="Your cart is empty",
        ).pack(anchor="w", padx=15, pady=20)
    else:
        for item in cart.cart.items:
            item_row = tk.Frame(cart_row)
            item_row.pack(fill="x", padx=15, pady=5)

            tk.Label(
                item_row,
                text=f'{item["product_id"]}\t{item["product_name"]}\t${item["price"]:.2f}',
            ).pack(side="left")

            ttk.Button(
                item_row,
                text="Remove",
                command=lambda item=item: remove_from_cart(item),
            ).pack(side="right", padx=15)



ttk.Button(
    cart_screen,
    text="Checkout Preview",
    command=lambda: show_screen(checkout_screen)
).pack(anchor="e", padx=25, pady=8)

ttk.Button(
    cart_screen,
    text="Continue Shopping",
    command=lambda: show_screen(store_screen)
).pack(anchor="e", padx=25)


# CHECKOUT SCREEN
tk.Label(
    checkout_screen,
    text="Checkout",
).pack(anchor="w", padx=25, pady=20)

summary = tk.Frame(checkout_screen)
summary.pack(fill="x", padx=25)

tk.Label(
    summary,
    text="Order Summary",
).pack(anchor="w", padx=20, pady=15)

item_count_text = tk.StringVar()
subtotal_text = tk.StringVar()
tax_text = tk.StringVar()
total_text = tk.StringVar()

for text in [item_count_text, subtotal_text, tax_text, total_text]:
    tk.Label(
        summary,
        textvariable=text,
    ).pack(anchor="w", padx=20, pady=5)

def refresh_checkout():
    subtotal = cart.cart.get_total()
    tax = cart.cart.get_tax()

    item_count_text.set(f"Items: {len(cart.cart.items)}")
    subtotal_text.set(f"Subtotal: ${subtotal:.2f}")
    tax_text.set(f"Tax: ${tax:.2f}")
    total_text.set(f"Total: ${subtotal + tax:.2f}")



# TODO: Complete purchase
ttk.Button(
    checkout_screen,
    text="Complete Purchase",
    state="disabled"
).pack(anchor="e", padx=25, pady=15)

ttk.Button(
    checkout_screen,
    text="Back to Cart",
    command=lambda: show_screen(cart_screen)
).pack(anchor="e", padx=25)


# START APPLICATION
show_page(0)

show_screen(landing_screen)

window.mainloop()
