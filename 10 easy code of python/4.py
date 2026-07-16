words = {
    "apple": "fruit",
    "car": "vehicle",
    "python": "programming language"
}

word = input("Enter a word: ")

if word in words:
    print("Meaning:", words[word])
else:
    print("Word not found")