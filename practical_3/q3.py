
import threading

class Order:
    def __init__(self, order_id, product_name, quantity, stock):
        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity
        self.stock = stock

    def place_order(self):
        print("\n--- Order Processing ---")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product_name)
        print("Quantity:", self.quantity)

        if self.quantity > self.stock:
            raise ValueError("Ordered quantity is greater than available stock!")

        print("Order placed successfully!")

    def update_stock(self):
        self.stock = self.stock - self.quantity
        print("\nStock updated successfully!")
        print("Remaining Stock:", self.stock)

    def display_order(self):
        print("\n--- Order Details ---")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product_name)
        print("Quantity:", self.quantity)
        print("Updated Stock:", self.stock)


try:
    # Accept order details
    oid = input("Enter Order ID: ")

    if not oid.isdigit():
        raise ValueError("Invalid Order ID!")

    name = input("Enter Product Name: ")

    if name.strip() == "":
        raise ValueError("Product Name cannot be empty!")

    qty = int(input("Enter Quantity: "))

    if qty <= 0:
        raise ValueError("Quantity must be greater than zero!")

    stock = int(input("Enter Available Stock: "))

    if stock < 0:
        raise ValueError("Stock cannot be negative!")

    # Create object
    order = Order(oid, name, qty, stock)

    # Create threads
    t1 = threading.Thread(target=order.place_order)

    # Start order processing first
    t1.start()
    t1.join()

    # Update stock only after successful order
    t2 = threading.Thread(target=order.update_stock)
    t2.start()
    t2.join()

    # Display final order details
    order.display_order()

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected Error:", e)
