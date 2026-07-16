
numbers = (1, 20, 30, 40, 50, 60, 70, 80, 90, 100)
print("Largest Number =", max(numbers))
print("Smallest Number =", min(numbers))
total = 0
for i in numbers:
    total = total + i
print("Sum =", total)
average = total / len(numbers)
print("Average =", average)