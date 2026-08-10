print("Welcome to the Pizza Order System!")
size = input("What size pizza would you like?  (small, medium, large): ").lower()
pepperoni = input("Would you like pepperoni? (yes or no): ").lower()
price = 0
if size == "small":
    price = 15
elif size == "medium":
    price = 18
elif size == "large":
    price = 21
else:
    print("Invalid size. Please choose small, medium, or large.")
    price = 0

if pepperoni == "yes":
    price += 2

print(f"Your total is ${price}.")
