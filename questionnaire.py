import random

# ============================
#   QUESTION BANK (20 total)
# ============================

questions = [
    {
        "q": "What is the capital of France?",
        "choices": ["A. Paris", "B. Rome", "C. Madrid", "D. Berlin"],
        "answer": "A"
    },
    {
        "q": "How many continents are there?",
        "choices": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "q": "What gas do plants breathe in?",
        "choices": ["A. Oxygen", "B. Carbon Dioxide", "C. Nitrogen", "D. Helium"],
        "answer": "B"
    },
    {
        "q": "Which planet is known as the Red Planet?",
        "choices": ["A. Venus", "B. Saturn", "C. Mars", "D. Jupiter"],
        "answer": "C"
    },
    {
        "q": "Who wrote Harry Potter?",
        "choices": ["A. J.K. Rowling", "B. Rick Riordan", "C. Tolkien", "D. C.S. Lewis"],
        "answer": "A"
    },
    {
        "q": "What is H2O?",
        "choices": ["A. Oxygen", "B. Salt", "C. Water", "D. Hydrogen"],
        "answer": "C"
    },
    {
        "q": "Which animal is the largest on Earth?",
        "choices": ["A. Elephant", "B. Blue Whale", "C. Shark", "D. Giraffe"],
        "answer": "B"
    },
    {
        "q": "How many degrees in a right angle?",
        "choices": ["A. 30", "B. 45", "C. 60", "D. 90"],
        "answer": "D"
    },
    {
        "q": "Which one is a mammal?",
        "choices": ["A. Dolphin", "B. Eagle", "C. Turtle", "D. Frog"],
        "answer": "A"
    },
    {
        "q": "What is the largest ocean?",
        "choices": ["A. Indian", "B. Atlantic", "C. Pacific", "D. Arctic"],
        "answer": "C"
    },
    {
        "q": "What force pulls objects downward?",
        "choices": ["A. Friction", "B. Gravity", "C. Magnetism", "D. Wind"],
        "answer": "B"
    },
    {
        "q": "Which number is a prime number?",
        "choices": ["A. 9", "B. 12", "C. 13", "D. 15"],
        "answer": "C"
    },
    {
        "q": "What part of the plant makes food?",
        "choices": ["A. Roots", "B. Stem", "C. Leaves", "D. Flower"],
        "answer": "C"
    },
    {
        "q": "Who painted the Mona Lisa?",
        "choices": ["A. Van Gogh", "B. Da Vinci", "C. Picasso", "D. Monet"],
        "answer": "B"
    },
    {
        "q": "How many players on a soccer team (on the field)?",
        "choices": ["A. 9", "B. 10", "C. 11", "D. 12"],
        "answer": "C"
    },
    {
        "q": "Which metal is liquid at room temperature?",
        "choices": ["A. Iron", "B. Mercury", "C. Gold", "D. Aluminum"],
        "answer": "B"
    },
    {
        "q": "What is the fastest land animal?",
        "choices": ["A. Cheetah", "B. Lion", "C. Horse", "D. Tiger"],
        "answer": "A"
    },
    {
        "q": "Which food group gives the most energy?",
        "choices": ["A. Proteins", "B. Fats", "C. Carbs", "D. Vitamins"],
        "answer": "C"
    },
    {
        "q": "How many days are in a leap year?",
        "choices": ["A. 364", "B. 365", "C. 366", "D. 367"],
        "answer": "C"
    },
    {
        "q": "What is the boiling point of water (Celsius)?",
        "choices": ["A. 50", "B. 90", "C. 95", "D. 100"],
        "answer": "D"
    }
]


# ============================
#          MAIN QUIZ
# ============================

def run_quiz():

    # Choose number of questions
    while True:
        total = input("How many questions? (5 to 20): ")
        if total in [str(i) for i in range(5, 21)]:
            total = int(total)
            break
        print("Please enter 5 to 20.")

    # Choose difficulty
    print("\nDifficulty:")
    print("1. Normal (keep going even if wrong)")
    print("2. Hard (stop when you get one wrong)")

    while True:
        diff = input("Choose 1 or 2: ")
        if diff in ["1", "2"]:
            break
        print("Invalid choice.")

    # Shuffle questions
    selected_questions = random.sample(questions, total)

    wrong_count = 0

    print("\n============================")
    print("       QUIZ START")
    print("============================\n")

    # Quiz loop
    for idx, q in enumerate(selected_questions, start=1):

        print(f"Question {idx}: {q['q']}")
        for c in q["choices"]:
            print(c)
        while True:
            ans = input("Your answer (A-D): ").upper()
            if ans in ["A", "B", "C", "D"]:
                break
            print("Please enter only A, B, C, or D.")

        if ans == q["answer"]:
            print("Correct!\n")
        else:
            print("Wrong!\n")
            wrong_count += 1
            if diff == "2":  # Hard mode
                print("You got one wrong. Quiz over.")
                print(f"Score: {idx - 1} correct before failing.")
                return

    # Normal mode results
    print("============================")
    print("          RESULTS")
    print("============================")
    print(f"Questions: {total}")
    print(f"Wrong answers: {wrong_count}")
    print(f"Correct answers: {total - wrong_count}")


# Run the quiz
run_quiz()
