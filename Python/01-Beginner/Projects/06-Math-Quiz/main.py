import random
import time

def quiz(questions):
    
    score = 0

    operations = ['+', '-', '*', '/']


    if questions == 1:
        operation = '+'
    elif questions == 2:
        operation = '-'
    elif questions == 3:
        operation = '*'
    elif questions == 4:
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

    try:
        while True:
            play_again = input("Do you want to play again? (yes/no): ").lower()
            if play_again == 'yes':
                return quiz(questions)
            elif play_again == 'no':
                print("Thanks for playing!")
                break
    except KeyboardInterrupt:
        print("\nThanks for playing!")
        time.sleep(1)
        exit()
        
if __name__ == "__main__":
    print("Welcome to the Math Quiz!")
    print("Choose the type of questions you want to answer:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    while True:
        try:
            questions = int(input("Enter the number corresponding to your choice (1-4): "))
            if questions in [1, 2, 3, 4]:
                break
            else:
                print("Please enter a valid number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 4.")

    quiz(questions)