
import random

print("==============================")
print("   TOSH - QAYCHI - QOG'OZ")
print("==============================")

player_score = 0
computer_score = 0

while True:
    print("\nTanlang:")
    print("1. Tosh")
    print("2. Qaychi")
    print("3. Qog'oz")
    print("0. Chiqish")

    choice = input("\nSizning tanlovingiz: ")

    if choice == "0":
        break

    options = {
        "1": "Tosh",
        "2": "Qaychi",
        "3": "Qog'oz"
    }

    if choice not in options:
        print("Noto'g'ri tanlov!")
        continue

    player = options[choice]
    computer = random.choice(list(options.values()))

    print("\nSiz:", player)
    print("Kompyuter:", computer)

    if player == computer:
        print("DURRANG!")
    elif (
        (player == "Tosh" and computer == "Qaychi") or
        (player == "Qaychi" and computer == "Qog'oz") or
        (player == "Qog'oz" and computer == "Tosh")
    ):
        print("SIZ YUTDINGIZ!")
        player_score += 1
    else:
        print("KOMPYUTER YUTDI!")
        computer_score += 1

    print("\n--- HISOB ---")
    print("Siz:", player_score)
    print("Kompyuter:", computer_score)

print("\nO'YIN TUGADI!")
print("Yakuniy hisob:", player_score, "-", computer_score)
print("Rahmat!")
