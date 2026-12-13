# Number Analyzer

positive = 0
negative = 0
zero = 0
even = 0
odd = 0

for i in range(1, 6):

    number = int(input(f"Enter number {i}: "))

    # Positive, Negative or Zero
    if number > 0:
        positive = positive + 1
    elif number < 0:
        negative = negative + 1
    else:
        zero = zero + 1

    # Even or Odd
    if number % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("\n--- Number Analysis ---")
print("Positive Numbers:", positive)
print("Negative Numbers:", negative)
print("Zero:", zero)
print("Even Numbers:", even)
print("Odd Numbers:", odd)