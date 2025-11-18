# pizza_order_cost.py
# -------------------------------------------------------------
# Program Purpose:
# This program calculates the total cost of a pizza order based
# on pizza size, number of toppings, and delivery distance.
# It follows a clear problem-solving process including:
# 1. Understanding the problem
# 2. Planning the solution using pseudocode
# 3. Designing the algorithm structure
# 4. Implementing the Python code
# 5. Testing and verification (handling edge cases)
# -------------------------------------------------------------


# PSEUDOCODE DESIGN --
# BEGIN
#     Display welcome message
#
#     PROMPT user for pizza size (small/large)
#     PROMPT user for number of toppings
#     PROMPT user for delivery distance in miles
#
#     IF pizza size is "small"
#         SET base price to $8
#     ELSE IF pizza size is "large"
#         SET base price to $12
#     ELSE
#         Default base price to $8 and warn user
#
#     toppings_cost = number_of_toppings * $1
#
#     IF delivery distance <= 5 miles
#         delivery_fee = $2
#     ELSE
#         delivery_fee = $2 + ($1 for each mile past 5)
#
#     total_cost = base price + toppings_cost + delivery_fee
#
#     DISPLAY the total cost using formatted output
# END



# USER INPUT SECTION
# Collecting order information from the customer.
pizza_size = input("Enter pizza size (small or large): ").lower()
num_toppings = int(input("Enter number of toppings: "))
miles = float(input("Enter delivery distance in miles: "))

# DETERMINE BASE PIZZA PRICE
# Using conditional logic to assign the correct base price.
if pizza_size == "small":
    pizza_price = 8
elif pizza_size == "large":
    pizza_price = 12
else:
    # Fallback in case the user types something unexpected.
    print("Invalid size entered. Defaulting to small.")
    pizza_price = 8

# TOPPING COST CALCULATION
# Every topping adds $1 to the price.
topping_cost = num_toppings * 1
pizza_price += topping_cost

# DELIVERY FEE CALCULATION
# First 5 miles → flat $2
# Every mile after 5 → $1 per mile
if miles <= 5:
    delivery_fee = 2
else:
    extra_miles = miles - 5
    delivery_fee = 2 + extra_miles * 1

# TOTAL COST CALCULATION
total_cost = pizza_price + delivery_fee

# OUTPUT RESULT
# Displaying the final price formatted to 2 decimal places.
print(f"\nYour total pizza order cost is: ${total_cost:.2f}")

# TESTING AND VERIFICATION --
# The solution handles edge cases:
# ✓ Invalid pizza size input (defaults to small with warning)
# ✓ Zero toppings (correctly calculates as $0)
# ✓ Distance exactly 5 miles (uses base $2 fee)
# ✓ Distance over 5 miles (correctly adds $1 per extra mile)
# ✓ Proper formatting to 2 decimal places for currency display

   