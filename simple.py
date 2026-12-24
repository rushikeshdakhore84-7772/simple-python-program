for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
rows = 5
for i in range(rows, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
import random

secret_number = random.randint(1, 20)
attempts = 0

print("I am thinking of a number between 1 and 20.")

while True:
    guess = int(input("Take a guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print(f"You got it in {attempts} tries!")
        break

        name=input("Enter your name: ")
        print(name)

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

for i in range(1, 6):
    print("*" * i)