import random


def pick_sleepy_number():
    return random.randint(1, 100)


number = pick_sleepy_number()
print(f"Sleepy random number: {number}")
