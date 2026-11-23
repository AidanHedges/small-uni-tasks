#Compute the total price of an item including tax, where tax is optional.

def compute_total_price(cost, tax_rate):
    tax_amount = cost * tax_rate
    total_price = cost + tax_amount
    return total_price

cost = float(input("Enter the cost of the item: "))
tax_rate_input = input("Enter the tax rate (as a decimal, e.g., 0.07 for 7%) or leave blank for no tax: ")
if tax_rate_input:
    tax_rate = float(tax_rate_input)
    total_price = compute_total_price(cost, tax_rate)
else:
    tax_rate = 0.0
    total_price = compute_total_price(cost, tax_rate)

print(f"The total price of the item is: ${total_price:.2f}")