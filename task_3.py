import random

number = random.randint(1, 10)
attempts = 3

print("Я загадав число від 1 до 10. Спробуй вгадати!")

for i in range(attempts):
    guess = int(input("Введіть число: "))
    if guess == number:
        print("Вітаю, ви вгадали!")
        break
    elif guess > number:
        print("Менше")
    else:
        print("Більше")
else:
    print(f"Ви не вгадали. Загадане число було {number}.")