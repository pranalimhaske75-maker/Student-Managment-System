import random

choices = ["rock", "paper", "scissors"]
computer_score = 0
player_score = 0

print("Rock, Paper, Scissors!")
print("Type rock, paper, or scissors. Type quit to stop.")

while True:
    player = input("\nYour choice: ").strip().lower()

    if player == "quit":
        break

    if player not in choices:
        print("Please type rock, paper, or scissors.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if player == computer:
        print("It's a tie!")
    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        print("You win this round!")
        player_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print(f"Score — You: {player_score} | Computer: {computer_score}")

print("\nFinal score:")
print(f"You: {player_score} | Computer: {computer_score}")
print("Thanks for playing!")
