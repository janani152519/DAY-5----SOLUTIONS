prices = {
    "pen": 20,
    "bag": 600
}
cart = []
while True:
    print("\n1. Add Product")
    print("2. Remove Product")
    print("3. Display Cart")
    print("4. Calculate Bill")
    print("5. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        product = input("Enter product name: ").strip().lower()
        if product in prices:
            cart.append(product)
            print("Product added")
        else:
            print("Product not found")
    elif ch == 2:
        product = input("Enter product to remove: ").strip().lower()
        if product in cart:
            cart.remove(product)
            print("Product removed")
        else:
            print("Product not in cart")
    elif ch == 3:
        print("Unique products:", sorted(set(cart)))
        quantity = {}
        for product in cart:
            quantity[product] = quantity.get(product, 0) + 1
        print("Quantity:", quantity)
    elif ch == 4:
        total = 0
        for product in cart:
            total += prices[product]
        print("Total: ₹", total)
        if total > 1000:
            discount = total * 0.10
            total = total - discount
            print("Discount: ₹", discount)
        print("Amount after discount: ₹", total)
    elif ch == 5:
        break
    else:
        print("Invalid choice")
