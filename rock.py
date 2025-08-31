import random

print("Winning rules of Rock, Paper, Scissors (with a twist!):\n"
      + "Rock vs Paper -> Paper wins\n"
      + "Rock vs Scissors -> Rock wins\n"
      + "Paper vs Scissors -> Scissors wins\n"
      + "🔥 Fire beats everything except Rock!\n"
      + "⚡ Random Double Points rounds may appear!\n")

# Score tracking
user_score = 0
comp_score = 0
round_num = 0

# Choices including Fire
choices = {1: "Rock", 2: "Paper", 3: "Scissors", 4: "Fire"}

# Game loop
while True:
    round_num += 1
    print(f"\nRound {round_num}")
    print("Enter your choice: \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n 4 - Fire (Secret Move!)")

    # Take input
    choice = int(input("Your choice: "))
    while choice not in [1, 2, 3, 4]:
        choice = int(input("Enter a valid choice (1-4): "))

    user_choice = choices[choice]
    print(f"User choice is: {user_choice}")

    # Computer choice
    comp_choice = random.randint(1, 4)
    comp_choice_name = choices[comp_choice]
    print(f"Computer choice is: {comp_choice_name}")

    # Random chance of Double Points
    double_points = random.choice([True, False, False])  # 1/3 chance
    point_value = 2 if double_points else 1
    if double_points:
        print("⚡ This round is DOUBLE POINTS! ⚡")

    # Winner logic
    if choice == comp_choice:
        print("It's a tie!")
    elif (choice == 1 and comp_choice == 3) or \
         (choice == 2 and comp_choice == 1) or \
         (choice == 3 and comp_choice == 2) or \
         (choice == 4 and comp_choice != 1) or \
         (comp_choice == 4 and choice != 1):
        print("User wins this round!")
        user_score += point_value
    else:
        print("Computer wins this round!")
        comp_score += point_value

    # Display score
    print(f"Score -> User: {user_score} | Computer: {comp_score}")

    # Play again?
    ans = input("Play again? (Y/N): ").lower()
    if ans == 'n':
        break

print("\nThanks for playing!")
print(f"Final Score -> User: {user_score} | Computer: {comp_score}")
