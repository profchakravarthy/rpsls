import random

MOVES = ["Rock", "Paper", "Scissors", "Lizard", "Spock"]

RULES = {
    "Scissors": ["Paper", "Lizard"],
    "Paper": ["Rock", "Spock"],
    "Rock": ["Lizard", "Scissors"],
    "Lizard": ["Spock", "Paper"],
    "Spock": ["Scissors", "Rock"]
}

MESSAGES = {
    ("Scissors", "Paper"): "Scissors cuts Paper",
    ("Paper", "Rock"): "Paper covers Rock",
    ("Rock", "Lizard"): "Rock crushes Lizard",
    ("Lizard", "Spock"): "Lizard poisons Spock",
    ("Spock", "Scissors"): "Spock smashes Scissors",
    ("Scissors", "Lizard"): "Scissors decapitates Lizard",
    ("Lizard", "Paper"): "Lizard eats Paper",
    ("Paper", "Spock"): "Paper disproves Spock",
    ("Spock", "Rock"): "Spock vaporizes Rock",
    ("Rock", "Scissors"): "Rock crushes Scissors"
}

def get_computer_move():
    return random.choice(MOVES)

def determine_winner(user_move, computer_move):
    if user_move == computer_move:
        return "Draw", "It's a tie!"
    
    # Normalize input just in case of case sensitivity issues from AI
    user_move = user_move.capitalize()
    computer_move = computer_move.capitalize()

    if user_move not in MOVES:
        return "Error", "Invalid move detected."

    if computer_move in RULES.get(user_move, []):
        # User wins
        message = MESSAGES.get((user_move, computer_move), f"{user_move} beats {computer_move}")
        return "User", message
    else:
        # Computer wins
        message = MESSAGES.get((computer_move, user_move), f"{computer_move} beats {user_move}")
        return "Computer", message
