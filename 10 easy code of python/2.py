text = input ("enter a string: ")
vowels = 0 
digits = 0
consonants = 0
spaces = 0
for ch in text:
    if ch in "aeiouAEIOU":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        space += 1
print("Vowels =", vowels)
print("Digits =", digits)
print("Consonants =", consonants)
print("Spaces =", spaces)