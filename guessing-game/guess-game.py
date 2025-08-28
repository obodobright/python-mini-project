import random

print("Let's play a guessing game")
print("""
Instruction: You will input a lucky number 
from 1 - 10 until you get a correct lucky number.
If the number selected is not correct, you will continue to input several number
""")


random_number = random.randint(1, 10)
user_input = int(input("Choose a lucky number from 1-10: "))

while random_number != user_input:
    print("Try again with another number")
    user_input = int(input("Choose a lucky number from 1-10: "))


print("Yaaayyyy, you won yourself a prize", random_number)
