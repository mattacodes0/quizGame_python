# Python Quiz Game

questions = ("What function is used to display text in Python?: ",
    "Which data type is used to store True or False values?: ",
    "What is the correct way to create a list in Python?: ",
    "Which operator is used to calculate the remainder of a division?: ",
    "What keyword is used to create a function in Python?: ")

options =  (("A) input()", "B) print()", "C) int()", "D) str()"),
            ("A) int", "B) str", "C) bool", "D) float"),
            ("A) {}", "B) ()", "C) []", "D) <>"),
            ("A) /", "B) //", "C) *", "D) %"),
            ("A) function", "B) def", "C) create", "D) func"))

answers = (
    "B",
    "C",
    "C",
    "D",
    "B"
)

guesses = []
score = 0
question_number = 0

for question in questions:
    print("--------------------")
    print(question)
    for option in options[question_number]:
        print(option)

    guess = input("Enter your guess: ").upper()
    guesses.append(guess)
    if guess == answers[question_number]:
        score += 1
        print("You guessed right!")
    else:
        print("Sorry, your guess was wrong!")
        print(f"{answers[question_number]} is correct answer!")
    question_number = question_number + 1

print(f"{score} out of {len(answers)} correct answers!")