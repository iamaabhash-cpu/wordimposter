import random

players = int(input("Enter number of players: "))

word_bank = {
    "Fruits": [
        {"word": "Apple", "hint": "Red or green, grows on trees"},
        {"word": "Banana", "hint": "Long, yellow, monkeys love it"}
    ],
    "Animals": [
        {"word": "Dog", "hint": "Domesticated, barks"},
        {"word": "Cat", "hint": "Small, furry, says meow"}
    ],
    "Places": [
        {"word": "Beach", "hint": "Sand, waves, vacation spot"},
        {"word": "City", "hint": "Many buildings, busy life"}
    ]
}

# Random selections
category = random.choice(list(word_bank.keys()))
selected = random.choice(word_bank[category])

word = selected["word"]
hint = selected["hint"]

impostor_player = random.randint(1, players)

print("\nCategory:", category)
print("Impostor has been chosen!\n")

for player in range(1, players + 1):
    input(f"Player {player}, press Enter to see your info...")
    
    if player == impostor_player:
        print("You are the IMPOSTOR 😈")
        print("Your hint:", hint)
    else:
        print("Your word is:", word)
    
    print("\n" * 30)

print("All roles assigned! Start discussion 🔍")
