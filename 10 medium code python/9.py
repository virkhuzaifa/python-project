def analyze_string():

    sentence = input("Enter a sentence: ")
    print("\nTotal Characters:", len(sentence))
    words = sentence.split()
    print("Total Words:", len(words))

    vowels = 0
    consonants = 0
    digits = 0
    spaces = 0
    for ch in sentence:

        if ch.lower() in "aeiou":
            vowels += 1

        elif ch.isalpha():
            consonants += 1

        elif ch.isdigit():
            digits += 1

        elif ch == " ":
            spaces += 1

    print("Total Vowels:", vowels)
    print("Total Consonants:", consonants)
    print("Total Digits:", digits)
    print("Total Spaces:", spaces)
    print("Reverse String:", sentence[::-1])
    text = sentence.replace(" ", "").lower()

    if text == text[::-1]:
        print("Palindrome: Yes")
    else:
        print("Palindrome: No")
    frequency = {}

    for word in words:
        word = word.lower()

        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    print("\nWord Frequency:")
    for word, count in frequency.items():
        print(word, ":", count)
    unique_words = set(words)

    print("\nUnique Words:")
    for word in unique_words:
        print(word)

analyze_string()