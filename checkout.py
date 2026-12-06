# Calculate total, tax, discounts (optional), prices, stock, and payment
import tkinter as tk
from tkinter import ttk, messagebox
from receipts import print_receipt   

# Testing data
cash_given = 0  


cart = []

# Helping Functions
def add_quantity(item_id, product_in_cart):
    for product in product_in_cart:
        if(product["product_id"] == item_id):
            product["quantity"] += 1

def remove_quantity(item_id, product_in_cart):
    for product in product_in_cart:
        if(product["product_id"] == item_id):
            if(product["quantity"] > 0) : product["quantity"] -= 1

def get_total_cost(product_in_cart):
    total_cost = 0
    for item in product_in_cart :
        product_quantity = item["quantity"]
        product_total_cost = product_quantity *  item["price"]
        total_cost += product_total_cost
    return total_cost

def submit_purchase(product_in_cart, cash_given = 0):
    total_cost = get_total_cost(product_in_cart)
    amount_owned = cash_given - total_cost

    if(amount_owned >= 0) : print_receipt(product_in_cart, cash_given)


def get_selected_id():
    selected = table.selection()
    if not selected:
        messagebox.showinfo("Select an item", "Click an item in the cart first.")
        return None
    return int(selected[0])


def update_screen():
    selected = table.selection()
    table.delete(*table.get_children())
    for item in cart:
        line_total = item["price"] * item["quantity"]
        table.insert("", "end", iid=item["product_id"], values=(
            item["product_name"],
            f"${item['price']:.2f}",
            item["quantity"],
            f"${line_total:.2f}",
        ))
    if selected:
        table.selection_set(selected)   # keep the same row selected
    total_label.config(text=f"Total: ${get_total_cost(cart):.2f}")


def add_item(new_item):
    for item in cart:
        if item["product_id"] == new_item["product_id"]:
            add_quantity(item["product_id"], cart)
            update_screen()
            return

    new_item = dict(new_item)          
    if new_item.get("quantity", 0) == 0:
        new_item["quantity"] = 1
    cart.append(new_item)
    update_screen()


# ---------------- Button actions ----------------
def plus_button():
    item_id = get_selected_id()
    if item_id is not None:
        add_quantity(item_id, cart)
        update_screen()


def minus_button():
    item_id = get_selected_id()
    if item_id is not None:
        remove_quantity(item_id, cart)
        update_screen()


def remove_button():
    item_id = get_selected_id()
    if item_id is not None:
        for item in cart:
            if item["product_id"] == item_id:
                item["quantity"] = 0
        update_screen()


def checkout_button():
    global cash_given
    total = get_total_cost(cart)

    if total == 0:
        messagebox.showwarning("Empty cart", "Add some items first.")
        return

    try:
        cash = float(cash_entry.get())
    except ValueError:
        messagebox.showerror("Cash", "Please enter a number for cash given.")
        return

    if cash < total:
        messagebox.showerror("Not enough cash", f"Total is ${total:.2f}")
        return

    cash_given = cash
    messagebox.showinfo("Done", f"Change due: ${cash - total:.2f}")


def receipt_button():
    if cash_given == 0:
        messagebox.showinfo("Receipt", "Checkout first.")
        return
    submit_purchase(cart, cash_given)   


# ---------------- Connecting to the main app ----------------
def load_cart(items):
    global cash_given
    cart.clear()
    cash_given = 0
    cash_entry.delete(0, "end")
    for item in items:
        add_item(item)
    update_screen()


def get_items():
    return [item for item in cart if item["quantity"] > 0]


# ---------------- Screen ----------------
def build_checkout_screen(parent, on_back=None):
    global table, total_label, cash_entry

    # Cart table
    columns = ("name", "price", "qty", "total")
    table = ttk.Treeview(parent, columns=columns, show="headings", height=10)
    table.heading("name", text="Item")
    table.heading("price", text="Price")
    table.heading("qty", text="Qty")
    table.heading("total", text="Total")
    table.column("name", width=200)
    table.column("price", width=80, anchor="e")
    table.column("qty", width=50, anchor="center")
    table.column("total", width=80, anchor="e")
    table.pack(padx=10, pady=10, fill="both", expand=True)

    # Cart buttons
    cart_buttons = tk.Frame(parent)
    cart_buttons.pack(pady=5)
    tk.Button(cart_buttons, text="+", width=5, command=plus_button).pack(side="left", padx=5)
    tk.Button(cart_buttons, text="-", width=5, command=minus_button).pack(side="left", padx=5)
    tk.Button(cart_buttons, text="Remove Item", command=remove_button).pack(side="left", padx=5)

    # Total
    total_label = tk.Label(parent, text="Total: $0.00", font=("Arial", 14, "bold"))
    total_label.pack(pady=5)

    # Cash given
    cash_row = tk.Frame(parent)
    cash_row.pack(pady=5)
    tk.Label(cash_row, text="Cash given: $").pack(side="left")
    cash_entry = tk.Entry(cash_row, width=10)
    cash_entry.pack(side="left")

    # Checkout + receipt buttons
    bottom_buttons = tk.Frame(parent)
    bottom_buttons.pack(pady=10)
    tk.Button(bottom_buttons, text="Checkout", width=12, command=checkout_button).pack(side="left", padx=5)
    tk.Button(bottom_buttons, text="Print Receipt", width=12, command=receipt_button).pack(side="left", padx=5)

    if on_back is not None:
        tk.Button(
            bottom_buttons,
            text="Back",
            width=12,
            command=lambda: on_back(get_items(), cash_given > 0),
        ).pack(side="left", padx=5)

    update_screen()


# Run this file by itself to test the checkout window alone
if __name__ == "__main__":
    window = tk.Tk()
    window.title("Checkout")
    window.geometry("500x420")
    build_checkout_screen(window)
    window.mainloop()
