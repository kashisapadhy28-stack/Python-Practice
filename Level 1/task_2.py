# Mini Shopping Bill Generator

name = input("Enter your Name: ")

total = 0

for i in range(1, 6):

    product = float(input(f"Product Price {i}: "))
    quantity = int(input("Quantity: "))

    total_cost = product * quantity
    total = total + total_cost

print("\nName:", name)
print("Total Bill:", total)

if total >= 5000:
    discount = 500
elif total >= 3000:
    discount = 300
elif total >= 1000:
    discount = 100
else:
    discount = 0

print("Discount:", discount)

final_amount = total - discount

print("Final Amount:", final_amount)