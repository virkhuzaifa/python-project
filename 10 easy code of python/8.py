from array import *

numbers = array('i', [10, 15, 20, 25, 30, 35, 40, 45, 50, 55])

print("Largest Number =", max(numbers))
print("Smallest Number =", min(numbers))
total = 0
for i in numbers:
    total = total + i

print("Sum =", total)
average = total / len(numbers)
print("Average =", average)
print("Even Numbers:")
for i in numbers:
    if i % 2 == 0:
        print(i)
print("Odd Numbers:")
for i in numbers:
    if i % 2 != 0:
        print(i)