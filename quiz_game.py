print("**********************")
print("WELCOME TO THE QUIZ GAME!")
print("**********************")
score = 0
question_bank = [
    {
        "question": "What is the capital of France?",
        "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Saturn"],
        "answer": "B"
    },
    {
        "question": "Who wrote 'To Kill a Mockingbird'?",
        "options": ["A) Harper Lee", "B) Mark Twain", "C) J.K. Rowling", "D) Ernest Hemingway"],
        "answer": "A"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
        "answer": "D"
    },
    {
        "question": "Which element has the chemical symbol 'O'?",
        "options": ["A) Gold", "B) Oxygen", "C) Silver", "D) Hydrogen"],
        "answer": "B"
    },
    {
        "question": "What is the smallest prime number?",
        "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
        "answer": "C"
    }
]
for i, question in enumerate(question_bank):
    print("**********************")
    print(f"Question {i + 1}: {question['question']}")
    for option in question['options']:
        print(option)
    user_answer = input("Your answer (A/B/C/D): ").upper()
    if user_answer == question['answer']:
        print("Correct!")
        print("your score is :",score+1)

    else:
        print(f"Wrong! The correct answer is {question['answer']}.")
    print()
print(f"Your final score is: {score}/{len(question_bank)}")
print("Your percentage is : {:.2f}%".format((score / len(question_bank)) * 100))
print("Thank you for playing the Quiz Game,HAVE A NICE DAY!")


