import random

print("===== QUIZ APPLICATION =====")
print("Welcome to the Quiz!")

question1 = {
    "question": "What is Python?",
    "option1": "Programming Language",
    "option2": "Web Browser",
    "option3": "Operating System",
    "option4": "Database",
    "answer": "1",
    "answer_text": "Programming Language"
}

question2 = {
    "question": "What is HTML?",
    "option1": "Programming Language",
    "option2": "Markup Language",
    "option3": "Operating System",
    "option4": "Database",
    "answer": "2",
    "answer_text": "Markup Language"
}

question3 = {
    "question": "What is CPU?",
    "option1": "Computer Processing Unit",
    "option2": "Central Processing Unit",
    "option3": "Computer Personal Unit",
    "option4": "Central Program Unit",
    "answer": "2",
    "answer_text": "Central Processing Unit"
}


question4 = {
    "question": "Which language is used for web page structure?",
    "option1": "Python",
    "option2": "HTML",
    "option3": "C",
    "option4": "Java",
    "answer": "2",
    "answer_text": "HTML"
}

question5 = {
    "question": "Which of these is an operating system?",
    "option1": "MySQL",
    "option2": "Python",
    "option3": "Linux",
    "option4": "HTML",
    "answer": "3",
    "answer_text": "Linux"
}

quiz_questions = [question1, question2, question3, question4, question5]

play_again = "yes"

while play_again == "yes":
    score = 0
    random.shuffle(quiz_questions)

    for question in quiz_questions:

        print("\n" + question["question"])
        print("1.", question["option1"])
        print("2.", question["option2"])
        print("3.", question["option3"])
        print("4.", question["option4"])

        while True:
            answer = input("Enter your answer: ").strip()

            if answer in ["1", "2", "3", "4"] or answer.lower() in [
                question["option1"].lower(),
                question["option2"].lower(),
                question["option3"].lower(),
                question["option4"].lower()
            ]:
                    break

            print("Invalid option! Try again.")

        if answer == question["answer"] or answer.lower() == question["answer_text"].lower():
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", question["answer_text"])

    print("\n===== QUIZ COMPLETED =====")
    print("Final Score:", score, "/", len(quiz_questions))

    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if play_again == "yes" or play_again == "no":
            break

        print("Invalid input! Please enter yes or no.")