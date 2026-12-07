
# TODO:  Problem: Simple Shopping Calculator 
# * Create a Python program that:
# * 1. Asks the user for their name.
# * 2. Asks the user for the price of an item.
# * 3. Asks how many items they want to buy.
# * 4. Calculates the total amount they need to pay.
# * 5. Displays a message depending on the total amount.
# * Conditions
# * - If the total is 1,000 or above, give the customer a 10% discount.
# * - If the total is 500–999, give the customer a 5% discount.
# * - If the total is below 500, no discount is given.


name = (input("Please enter your name: "))
item_price = float(input("Please enter the price of the item: "))
quantity = int(input("How many items do you want to buy? "))

if quantity < 0:
    print("Quantity cannot be negative. Please enter a valid quantity.")
elif item_price < 0:
    print("Item price cannot be negative. Please enter a valid price.")
else:
    total_amount = item_price * quantity
    if total_amount >= 1000:
        discount = total_amount * 0.10
        total_amount -= discount
        print(f"Hello {name}, your total amount after a 10% discount is: ${total_amount:.2f}")
    elif 500 <= total_amount < 1000:
        discount = total_amount * 0.05
        total_amount -= discount
        print(f"Hello {name}, your total amount after a 5% discount is: ${total_amount:.2f}")
    else:
        print(f"Hello {name}, your total amount is: ${total_amount:.2f}. No discount applied.")