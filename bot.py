import random

health = 100

while True:
    action = random.choice(["attack", "defend", "heal"])

    if action == "attack":
        print("Bot attacks! ⚔️")

    elif action == "defend":
        print("Bot defends! 🛡️")

    elif action == "heal":
        if health < 100:
            health += 10
            print("Bot heals! ❤️ Health:", health)
        else:
            print("Bot is already full health!")

    user = input("Press enter to continue or q to quit: ")
    if user == "q":
        break
