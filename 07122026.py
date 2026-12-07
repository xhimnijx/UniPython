import random


def multiplication():
    num1 = random.randint(1, 12)
    num2 = random.randint(1, 12)
    user_answer = int(input(f"What is {num1} x {num2}? : "))
    correct_answer = num1 * num2
    if user_answer == correct_answer:
        print("Correct!")
    else:
        print(f"Incorrect. The correct answer is {correct_answer}.")

while True:
    multiplication()