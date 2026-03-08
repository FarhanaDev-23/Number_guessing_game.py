import random

random_number = random.randrange(1, 200)

userinput = int(input("Guess the number :"))
print(random_number)
if userinput > random_number:
    print(random_number)
    print("the number is too high")
elif random_number > userinput:
    print(random_number)
    print("the number is too low")
else:
    print(random_number)
    print("yes, your matched the number")
