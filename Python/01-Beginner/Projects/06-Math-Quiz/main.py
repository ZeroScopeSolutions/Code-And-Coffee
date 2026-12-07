import random

def quiz(Questions):
    
    score = 0

    operations = ['+', '-', '*', '/']


    if Questions == 1:
        operation = '+'
    elif Questions == 2:
        operation = '-'
    elif Questions == 3:
        operation = '*'
    elif Questions == 4:
        operation = '/'

    # Prints the questions and checks the answers
    for i in range(10):
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)

        if operation == '+':
            answer = num1 + num2
            user_answer = int(input(f"What is {num1} + {num2}? "))
        elif operation == '-':
            answer = num1 - num2
            user_answer = int(input(f"What is {num1} - {num2}? "))
        elif operation == '*':
            answer = num1 * num2
            user_answer = int(input(f"What is {num1} * {num2}? "))
        elif operation == '/':
            while num2 == 0:
                num2 = random.randint(1, 10)
            answer = round(num1 / num2, 2)
            user_answer = float(input(f"What is {num1} / {num2}? (Round to 2 decimal places) "))

        if user_answer == answer:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect! The correct answer is {answer}.")



    print(f"Your final score is {score}/10.")

    while True:
        try:
            Questions = int(input("how many questions would you like to answer? (1-4): "))
            if Questions in [1, 2, 3, 4]:
                break
            else:
                print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 4.")


    quiz(Questions)