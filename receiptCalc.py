# Importing the necessary modules
import tkinter as tk
from tkinter import messagebox

# Function to calculate the discounted price
def calculate_discounted_price(price, discount_percentage):
    discount_amount = (discount_percentage / 100) * price
    discounted_price = price - discount_amount
    return discounted_price

# Initialize the variable to store the total without discounts
total_without_discount = 0

# Function to calculate and display the item information
def calculate_and_display():
    global total_without_discount  # Use the global variable
    try:
        item_price = float(item_price_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Invalid input. Please enter a valid price.")
        return

    apply_discount = apply_discount_var.get()

    if apply_discount == 'yes':
        try:
            discount_percentage = float(discount_percentage_entry.get())
            discounted_price = calculate_discounted_price(item_price, discount_percentage)
            original_price = item_price
            items_listbox.insert(tk.END, f"{item_name_var.get()}: ₱{original_price:.2f} (Original Price), ₱{discounted_price:.2f} ({discount_percentage}% off)")
            total_without_discount += original_price
        except ValueError:
            messagebox.showerror("Error", "Invalid input. Please enter a valid discount percentage.")
    elif apply_discount == 'no':
        original_price = item_price
        items_listbox.insert(tk.END, f"{item_name_var.get()}: ₱{original_price:.2f} (No discount)")
        total_without_discount += original_price
    
    # Update the total amount with and without discounts
    total_var.set(f"Total Amount: ₱{calculate_total()}")
    total_without_discount_var.set(f"Total Amount (Without Discounts): ₱{total_without_discount:.2f}")

    # Update the total amount of all items without discounts
    global total_all_items
    total_all_items += original_price

    # Update the total amount with and without discounts
    total_var.set(f"Total Amount: ₱{calculate_total()}")
    total_without_discount_var.set(f"Total Amount (Without Discounts): ₱{total_without_discount:.2f}")

# Function to calculate the total amount of all items
def calculate_total():
    total = 0
    for item in items_listbox.get(0, tk.END):
        price = 0
        splitString = item.split("(Original Price),")
        if len(splitString) != 1: # If discounted
            price = float(item.split("(Original Price),")[1].split("(")[0].replace("₱", "").strip())
        else: # No discount
            firstChange = item.split(": ")[1]  # Remove name from string
            secondChange = firstChange.split(" (No discount)")[0] # Remove " (No discount)" from string
            thirdChange = float(secondChange.replace("₱", "")) # Remove peso sign "₱", and turn into float
            price = thirdChange

        total += price
    return round(total, 2)

# Function to show a summary window with detailed information
def show_summary():
    summary_window = tk.Toplevel(root)
    summary_window.title("Summary")

    tk.Label(summary_window, text="Summary:").pack()

    # Display all inputted and outputted information in the summary window
    for item in items_listbox.get(0, tk.END):
        tk.Label(summary_window, text=item).pack()

    tk.Label(summary_window, text="Total Amount: ₱{:.2f}".format(calculate_total())).pack()
    tk.Label(summary_window, text=total_without_discount_var.get()).pack()

    amount_paid_var = tk.DoubleVar()
    tk.Label(summary_window, text="Amount Paid: ₱").pack()
    amount_paid_entry = tk.Entry(summary_window, textvariable=amount_paid_var, justify="right")
    amount_paid_entry.pack()

    change_label = tk.Label(summary_window, text="Change: ₱0.00")
    change_label.pack()

    tk.Button(summary_window, text="Calculate Change", command=lambda: calculate_change(amount_paid_var.get(), change_label, amount_paid_var)).pack()

# Function to calculate the change and display it
def calculate_change(amount_paid, change_label, amount_paid_var):
    total_amount = calculate_total()
    if amount_paid >= total_amount:
        change = amount_paid - total_amount
        change_label.config(text="Change: ₱{:.2f}".format(change))
        
        # Display Amount Paid and Change in the main window
        tk.Label(root, text="Amount Paid: ₱{:.2f}".format(amount_paid)).grid(row=9, column=0, columnspan=2, pady=5)
        tk.Label(root, text="Change: ₱{:.2f}".format(change)).grid(row=10, column=0, columnspan=2, pady=5)
    else:
        messagebox.showerror("Error", "Amount paid is less than the total amount.")

# Function to add a new item entry frame to the main window
def add_item():
    new_item_frame = tk.Frame(root)
    new_item_frame.grid(row=items_listbox.size(), column=0, columnspan=2, padx=5, pady=5)

    tk.Label(new_item_frame, text="Item Name:").grid(row=0, column=0, padx=5, pady=5)
    item_name_entry = tk.Entry(new_item_frame)
    item_name_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(new_item_frame, text="Item Price: ₱").grid(row=1, column=0, padx=5, pady=5)
    item_price_entry = tk.Entry(new_item_frame)
    item_price_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(new_item_frame, text="Apply Discount?").grid(row=2, column=0, padx=5, pady=5)
    apply_discount_var = tk.StringVar()
    apply_discount_var.set('no')  # Default to no discount
    apply_discount_checkbox = tk.Checkbutton(new_item_frame, variable=apply_discount_var, onvalue='yes', offvalue='no')
    apply_discount_checkbox.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(new_item_frame, text="Discount Percentage:").grid(row=3, column=0, padx=5, pady=5)
    discount_percentage_entry = tk.Entry(new_item_frame)
    discount_percentage_entry.grid(row=3, column=1, padx=5, pady=5)

    calculate_button = tk.Button(new_item_frame, text="Calculate", command=calculate_and_display)
    calculate_button.grid(row=4, column=0, columnspan=2, pady=10)

# Create the main window
root = tk.Tk()
root.title("Discount Calculator App")

# Initialize the total amount of all items without discounts
total_all_items = 0

# GUI components
tk.Label(root, text="Item Name:").grid(row=0, column=0, padx=5, pady=5)
item_name_var = tk.StringVar()
item_name_entry = tk.Entry(root, textvariable=item_name_var)
item_name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Item Price: ₱").grid(row=1, column=0, padx=5, pady=5)
item_price_entry = tk.Entry(root)
item_price_entry.grid(row=1, column=1, padx=5, pady=5)

apply_discount_var = tk.StringVar()
apply_discount_var.set('no')  # Default to no discount

tk.Label(root, text="Apply Discount?").grid(row=2, column=0, padx=5, pady=5)
apply_discount_checkbox = tk.Checkbutton(root, variable=apply_discount_var, onvalue='yes', offvalue='no')
apply_discount_checkbox.grid(row=2, column=1, padx=5, pady=5)

tk.Label(root, text="Discount Percentage:").grid(row=3, column=0, padx=5, pady=5)
discount_percentage_entry = tk.Entry(root)
discount_percentage_entry.grid(row=3, column=1, padx=5, pady=5)

calculate_button = tk.Button(root, text="Calculate", command=calculate_and_display)
calculate_button.grid(row=4, column=0, columnspan=2, pady=10)

summary_button = tk.Button(root, text="Summary", command=show_summary)
summary_button.grid(row=5, column=0, columnspan=2, pady=10)

items_listbox = tk.Listbox(root, width=40, height=10)
items_listbox.grid(row=6, column=0, columnspan=2, padx=5, pady=5)

total_var = tk.StringVar()
total_var.set("Total Amount: ₱0.00")
tk.Label(root, textvariable=total_var).grid(row=7, column=0, columnspan=2, pady=5)

total_without_discount_var = tk.StringVar()
total_without_discount_var.set("Total Amount (Without Discounts): ₱0.00")
tk.Label(root, textvariable=total_without_discount_var).grid(row=8, column=0, columnspan=2, pady=5)

# Run the application
root.mainloop()