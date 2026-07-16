
questions = [
    "1. What is the capital of Pakistan?",
    "2. Which keyword is used to define a function in Python?",
    "3. What is 10 + 20?",
    "4. Which data type stores multiple values in Python?",
    "5. What is the national language of Pakistan?"
]

answers = {
    1: "Islamabad",
    2: "def",
    3: "30",
    4: "list",
    5: "Urdu"
}

subjects = ("General Knowledge", "Python", "Math")

def start_quiz():

    print("\nSubjects:")
    for subject in subjects:
        print(subject)

    score = 0

    print("\n===== Quiz Started =====")

    for i in range(len(questions)):
        print("\n", questions[i])

        user_answer = input("Your Answer: ").strip()

        if user_answer.lower() == answers[i + 1].lower():
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")
            print("Correct Answer is:", answers[i + 1])

    print("\n===== Result =====")

    print("Total Questions :", len(questions))
    print("Correct Answers :", score)

    percentage = (score / len(questions)) * 100

    print("Percentage :", percentage, "%")

    if percentage >= 50:
        print("Status : Pass")
    else:
        print("Status : Fail")

while True:

    start_quiz()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("Thank You for Playing!")
        break