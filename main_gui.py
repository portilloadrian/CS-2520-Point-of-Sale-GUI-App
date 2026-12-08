# SETUP
import json
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from pathlib import Path
from math import ceil
import cart 
import auth
import checkout

PRODUCTS_PER_PAGE = 9

# Current product page (0 = Page 1)
current_page = 0
admin_logged_in = False


# PRODUCT DATA
data_path = Path(__file__).parent / "data.json"

with open(data_path, encoding="utf-8") as file:
    products = json.load(file)["data"]

# getting data from data.json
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
admin_screen = tk.Frame(screen_area)

for screen in [
    landing_screen, store_screen, cart_screen, checkout_screen, sign_in_screen, admin_screen
]:
    screen.grid(row=0, column=0, sticky="nsew")

def show_screen(screen):
    if screen == admin_screen and not admin_logged_in:
        show_alert("Please sign in as an admin first.")
        return
    if screen == cart_screen:
        refresh_cart()
    if screen == checkout_screen:
        # Send the cart to checkout.py, which combines repeats into quantities
        checkout.load_cart(cart.cart.items)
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
    global admin_logged_in

    username = user_entry.get()
    password = password_entry.get()

    if auth.authenticate(username, password):
        admin_logged_in = True
        show_screen(admin_screen)
        return

    show_alert("Mismatch in credentials")

login_button = ttk.Button(
    master=sign_in_screen,
    text="Login",
    command=login
)
login_button.pack(anchor="center", pady=5)


ttk.Button(
    sign_in_screen,
    text="Go Back",
    command=lambda: show_screen(landing_screen)
).pack(anchor="center", pady=5)


# ADMIN SCREEN
# Sign out returns to the customer/admin choice screen
def admin_sign_out():
    global admin_logged_in
    admin_logged_in = False
    user_entry.delete(0, "end")
    password_entry.delete(0, "end")
    show_screen(landing_screen)

def build_admin_screen(parent, products, on_sign_out):
    # Page heading and sign-out button
    toolbar = tk.Frame(parent)
    toolbar.pack(fill="x", padx=20, pady=(15, 10))

    tk.Label(
        toolbar,
        text="Admin Dashboard",
        font=("Arial", 18, "bold")
    ).pack(side="left")

    ttk.Button(
        toolbar,
        text="Sign Out",
        command=on_sign_out
    ).pack(side="right")

    tk.Label(
        parent,
        text="Select a product to view its details, or choose New Product."
    ).pack(anchor="w", padx=20, pady=20)

    # Product list on the left, editing form on the right
    content = tk.Frame(parent)
    content.pack(fill="both", expand=True, padx=20, pady=(0, 15))
    content.grid_columnconfigure(0, weight=1)
    content.grid_rowconfigure(0, weight=1)

    list_area = tk.Frame(content)
    list_area.grid(row=0, column=0, sticky="nsew", padx=(0, 15))
    list_area.grid_columnconfigure(0, weight=1)
    list_area.grid_rowconfigure(0, weight=1)

    columns = ("id", "name", "price", "stock")
    table = ttk.Treeview(
        list_area,
        columns=columns,
        show="headings",
        selectmode="browse"
    )

    for column, heading in zip(columns, ["ID", "Product", "Price", "Stock"]):
        table.heading(column, text=heading)

    table.column("id", width=45, minwidth=40, stretch=False, anchor="center")
    table.column("name", width=190, minwidth=110)
    table.column("price", width=75, minwidth=70, stretch=False, anchor="e")
    table.column("stock", width=60, minwidth=55, stretch=False, anchor="center")
    table.grid(row=0, column=0, sticky="nsew")

    scrollbar = ttk.Scrollbar(list_area, orient="vertical", command=table.yview)
    scrollbar.grid(row=0, column=1, sticky="ns")
    table.configure(yscrollcommand=scrollbar.set)

    def table_values(product):
        return (
            product["product_id"],
            product["product_name"].title(),
            f"${product['price']:.2f}",
            product["stock"]
        )

    for index, product in enumerate(products):
        table.insert(
            "", "end", iid=str(index),
            values=table_values(product)
        )

    # Form fields match the existing product records in data.json
    form = ttk.LabelFrame(content, text="Product Details", padding=12)
    form.grid(row=0, column=1, sticky="ns")

    fields = {}
    labels = [
        ("product_id", "Product ID"),
        ("product_name", "Product name"),
        ("price", "Price ($)"),
        ("stock", "Stock"),
        ("categories", "Categories (separate with commas)"),
        ("tax_rate", "Tax rate (example: 0.0825)")
    ]

    for row, (key, label) in enumerate(labels):
        ttk.Label(form, text=label).grid(row=row * 2, column=0, sticky="w")
        fields[key] = tk.StringVar()
        entry = ttk.Entry(form, textvariable=fields[key], width=30)
        entry.grid(row=row * 2 + 1, column=0, sticky="ew", pady=(2, 8))
        if key == "product_id":
            entry.configure(state="readonly")

    status = tk.StringVar(value="No product selected.")

    def select_product(event):
        selected = table.selection()
        if not selected:
            return

        product = products[int(selected[0])]
        fields["product_id"].set(str(product["product_id"]))
        fields["product_name"].set(product["product_name"])
        fields["price"].set(f"{product['price']:.2f}")
        fields["stock"].set(str(product["stock"]))
        fields["categories"].set(", ".join(product["categories"]))
        fields["tax_rate"].set(str(product["tax_rate"]))
        status.set(f"Editing {product['product_name'].title()}.")

    def new_product():
        selected = table.selection()
        if selected:
            table.selection_remove(*selected)
        for field in fields.values():
            field.set("")
        fields["product_id"].set("Assigned when saved")
        status.set("Fill in the fields, then click Save Changes.")

    table.bind("<<TreeviewSelect>>", select_product)

    ttk.Button(
        form,
        text="New Product",
        command=new_product
    ).grid(row=12, column=0, sticky="ew", pady=(5, 5))

    def save_changes():
        if not admin_logged_in:
            show_alert("Please sign in as an admin first.")
            return

        # Read and check every field before changing anything
        name = fields["product_name"].get().strip().lower()
        if not name:
            show_alert("Product name cannot be empty.")
            return
        try:
            price = round(float(fields["price"].get()), 2)
            stock = int(fields["stock"].get())
            tax_rate = float(fields["tax_rate"].get() or 0)
        except ValueError:
            show_alert("Price and tax rate must be numbers, and stock must be a whole number.")
            return
        if price < 0 or stock < 0 or not 0 <= tax_rate < 1:
            show_alert("Price and stock cannot be negative, and tax rate must be between 0 and 1.")
            return
        categories = [
            c.strip().lower()
            for c in fields["categories"].get().split(",")
            if c.strip()
        ]

        selected = table.selection()
        if selected:
            # Update the selected product in place
            index = int(selected[0])
            product = products[index]
        else:
            # No selection means this is a new product
            next_id = max((p["product_id"] for p in products), default=0) + 1
            product = {"product_id": next_id}
            products.append(product)
            index = len(products) - 1

        product["product_name"] = name
        product["price"] = price
        product["stock"] = stock
        product["categories"] = categories
        product["tax_rate"] = tax_rate

        with open(data_path, "w", encoding="utf-8") as file:
            json.dump({"data": products}, file, indent=4)

        # Refresh the admin table and keep the saved product selected
        if table.exists(str(index)):
            table.item(str(index), values=table_values(product))
        else:
            table.insert("", "end", iid=str(index), values=table_values(product))
        table.selection_set(str(index))
        table.see(str(index))

        # Refresh the store so customers see the change
        filter_products(None)

        status.set(f"Saved {name.title()}.")

    ttk.Button(
        form,
        text="Save Changes",
        command=save_changes
    ).grid(row=13, column=0, sticky="ew", pady=5)

    def delete_product():
        if not admin_logged_in:
            show_alert("Please sign in as an admin first.")
            return

        selected = table.selection()
        if not selected:
            show_alert("Select a product to delete first.")
            return

        index = int(selected[0])
        product = products[index]
        name = product["product_name"].title()

        confirmed = messagebox.askyesno(
            "Delete Product",
            f"Delete {name}? This also removes it from the current cart."
        )
        if not confirmed:
            return

        remaining_products = products[:index] + products[index + 1:]

        # Save first, so a file error leaves the displayed inventory unchanged
        temporary_path = data_path.with_suffix(".tmp")
        try:
            with open(data_path, encoding="utf-8") as file:
                inventory = json.load(file)
            inventory["data"] = remaining_products
            with open(temporary_path, "w", encoding="utf-8") as file:
                json.dump(inventory, file, indent=4)
            temporary_path.replace(data_path)
        except (OSError, ValueError) as error:
            show_alert(f"Could not delete the product: {error}")
            return

        products[:] = remaining_products
        products_by_id.pop(product["product_id"], None)

        for item in list(cart.cart.items):
            if item["product_id"] == product["product_id"]:
                cart.cart.remove_items(item)

        # Rebuild row numbers so selecting the next product still works
        for row in table.get_children():
            table.delete(row)
        for row, item in enumerate(products):
            table.insert("", "end", iid=str(row), values=table_values(item))

        new_product()
        filter_products(None)
        status.set(f"Deleted {name}.")

    ttk.Button(
        form,
        text="Delete Product",
        command=delete_product
    ).grid(row=14, column=0, sticky="ew", pady=5)

    ttk.Label(
        form,
        textvariable=status,
        wraplength=225
    ).grid(row=15, column=0, sticky="w", pady=(8, 0))

build_admin_screen(
    admin_screen,
    products,
    on_sign_out=admin_sign_out
)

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


def store_sign_out():
    # Empty the cart so the next customer starts fresh
    cart.cart.clear()
    show_screen(landing_screen)

ttk.Button(
    toolbar,
    text="Sign Out",
    command=store_sign_out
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
        ).grid(row=0, column=0, sticky="w", padx=15, pady=20)
    else:
        # Group identical products so each one shows once with a quantity.
        # A dict keeps insertion order, so items appear in the order first added.
        grouped = {}
        for item in cart.cart.items:
            product_id = item["product_id"]
            if product_id in grouped:
                grouped[product_id]["quantity"] += 1
            else:
                grouped[product_id] = {"item": item, "quantity": 1}

        cart_row.grid_columnconfigure(0, weight=1)

        # Column headings
        for column, heading in enumerate(["Item", "Qty", "Price", "Total"]):
            tk.Label(
                cart_row,
                text=heading,
                font=("Arial", 11, "bold"),
            ).grid(row=0, column=column, sticky="w", padx=15, pady=(0, 5))

        for row, entry in enumerate(grouped.values(), start=1):
            item = entry["item"]
            quantity = entry["quantity"]

            tk.Label(
                cart_row,
                text=item["product_name"].title(),
            ).grid(row=row, column=0, sticky="w", padx=15, pady=5)

            tk.Label(
                cart_row,
                text=f"x{quantity}",
            ).grid(row=row, column=1, sticky="w", padx=15)

            tk.Label(
                cart_row,
                text=f'${item["price"]:.2f}',
            ).grid(row=row, column=2, sticky="w", padx=15)

            tk.Label(
                cart_row,
                text=f'${item["price"] * quantity:.2f}',
            ).grid(row=row, column=3, sticky="w", padx=15)

            # Removes one unit; the row disappears when quantity reaches 0
            ttk.Button(
                cart_row,
                text="Remove",
                command=lambda item=item: remove_from_cart(item),
            ).grid(row=row, column=4, padx=15)



ttk.Button(
    cart_screen,
    text="Checkout",
    command=lambda: show_screen(checkout_screen)
).pack(anchor="e", padx=25, pady=8)

ttk.Button(
    cart_screen,
    text="Continue Shopping",
    command=lambda: show_screen(store_screen)
).pack(anchor="e", padx=25)


# CHECKOUT SCREEN (built by checkout.py)
products_by_id = {product["product_id"]: product for product in products}

def leave_checkout(items, purchased):
    """Called by checkout.py's Back button."""
    cart.cart.clear()

    if purchased:
        # Order is finished: start a fresh, empty cart
        show_screen(store_screen)
        return

    # Copy any +/-/remove changes made in checkout back into the main cart
    for item in items:
        product = products_by_id[item["product_id"]]
        for _ in range(item["quantity"]):
            cart.cart.add_items(product)

    show_screen(cart_screen)

checkout.build_checkout_screen(checkout_screen, on_back=leave_checkout)


# START APPLICATION
show_page(0)

show_screen(landing_screen)

window.mainloop()