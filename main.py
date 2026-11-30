
import tkinter as tk
import random

# Game settings
BG = "#080D1A"
CARD = "#111D33"
CYAN = "#00E5FF"
BLUE = "#2563EB"
WHITE = "#F1F5F9"
MUTED = "#94A3B8"
GREEN = "#39FF88"
RED = "#FF3864"
PURPLE = "#A855F7"

choices = ["Rock", "Paper", "Scissors"]

winning_moves = {
    "Rock": "Scissors",
    "Paper": "Rock",
    "Scissors": "Paper"
}

player_score = 0
computer_score = 0
rounds = 0
game_over = False

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("700x580")
root.minsize(500, 520)
root.configure(bg=BG)

# Game functions
def play(player_choice):
    global player_score, computer_score, rounds, game_over

    if game_over:
        return

    computer_choice = random.choice(choices)
    rounds += 1

    if player_choice == computer_choice:
        result = "IT'S A DRAW!"
        color = CYAN

    elif winning_moves[player_choice] == computer_choice:
        result = "YOU WIN!"
        color = GREEN
        player_score += 1

    else:
        result = "COMPUTER WINS!"
        color = RED
        computer_score += 1

    player_label.config(text=player_choice.upper())
    computer_label.config(text=computer_choice.upper())

    result_label.config(text=result, fg=color)

    score_label.config(
        text=f"{player_score}  -  {computer_score}"
    )

    round_label.config(text=f"ROUND {rounds} / 7")

    # Check final round
    if rounds == 7:
        game_over = True

        if player_score > computer_score:
            final_text = "🏆 YOU ARE THE CHAMPION!"
            final_color = GREEN

        elif computer_score > player_score:
            final_text = "COMPUTER WINS THE GAME!"
            final_color = RED

        else:
            final_text = "IT'S A MATCH DRAW!"
            final_color = CYAN

        result_label.config(
            text=final_text,
            fg=final_color,
            font=("Arial", 15, "bold")
        )

        # Disable choice buttons
        for button in choice_buttons:
            button.config(
                state="disabled",
                bg="#202A3D",
                fg=MUTED
            )

        # Show New Game button
        new_game_button.pack(pady=25)


def reset_game():
    global player_score, computer_score, rounds, game_over

    player_score = 0
    computer_score = 0
    rounds = 0
    game_over = False

    player_label.config(text="READY")
    computer_label.config(text="READY")

    result_label.config(
        text="MAKE YOUR MOVE",
        fg=CYAN,
        font=("Arial", 17, "bold")
    )

    score_label.config(text="0  -  0")
    round_label.config(text="ROUND 0 / 7")

    # Enable choice buttons
    for button in choice_buttons:
        button.config(
            state="normal",
            bg=CARD,
            fg=WHITE
        )

    new_game_button.pack_forget()


# Main container
main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=30, pady=25)


# Heading
tk.Label(
    main,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=CYAN
).pack(pady=(0, 5))

tk.Label(
    main,
    text="CHALLENGE THE COMPUTER",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=PURPLE
).pack(pady=(0, 25))


# Score card
score_card = tk.Frame(
    main,
    bg=CARD,
    padx=25,
    pady=15,
    highlightbackground=CYAN,
    highlightthickness=1
)
score_card.pack(fill="x", pady=5)

tk.Label(
    score_card,
    text="PLAYER          SCORE          COMPUTER",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=MUTED
).pack()

score_label = tk.Label(
    score_card,
    text="0  -  0",
    font=("Arial", 32, "bold"),
    bg=CARD,
    fg=CYAN
)
score_label.pack(pady=5)

round_label = tk.Label(
    score_card,
    text="ROUND 0 / 7",
    font=("Arial", 9, "bold"),
    bg=CARD,
    fg=PURPLE
)
round_label.pack()


# Player choices display
players = tk.Frame(main, bg=BG)
players.pack(fill="x", pady=25)

players.columnconfigure((0, 1), weight=1)

player_label = tk.Label(
    players,
    text="READY",
    font=("Arial", 17, "bold"),
    bg=CARD,
    fg=CYAN,
    height=2,
    highlightbackground=CYAN,
    highlightthickness=1
)
player_label.grid(row=0, column=0, sticky="ew", padx=5)

computer_label = tk.Label(
    players,
    text="READY",
    font=("Arial", 17, "bold"),
    bg=CARD,
    fg=PURPLE,
    height=2,
    highlightbackground=PURPLE,
    highlightthickness=1
)
computer_label.grid(row=0, column=1, sticky="ew", padx=5)

tk.Label(
    players,
    text="YOU",
    font=("Arial", 9, "bold"),
    bg=BG,
    fg=CYAN
).grid(row=1, column=0, pady=5)

tk.Label(
    players,
    text="COMPUTER",
    font=("Arial", 9, "bold"),
    bg=BG,
    fg=PURPLE
).grid(row=1, column=1, pady=5)


# Result
result_label = tk.Label(
    main,
    text="MAKE YOUR MOVE",
    font=("Arial", 17, "bold"),
    bg=BG,
    fg=CYAN
)
result_label.pack(pady=5)


# Choice buttons
tk.Label(
    main,
    text="SELECT YOUR MOVE",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=MUTED
).pack(pady=(15, 10))

button_frame = tk.Frame(main, bg=BG)
button_frame.pack(fill="x")

choice_buttons = []

for i, choice in enumerate(choices):

    button = tk.Button(
        button_frame,
        text=choice.upper(),
        font=("Arial", 11, "bold"),
        bg=CARD,
        fg=CYAN,
        activebackground=CYAN,
        activeforeground=BG,
        relief="flat",
        highlightbackground=CYAN,
        highlightthickness=1,
        cursor="hand2",
        pady=14,
        command=lambda c=choice: play(c)
    )

    button.grid(row=0, column=i, padx=5, sticky="ew")

    choice_buttons.append(button)

button_frame.columnconfigure((0, 1, 2), weight=1)


# New Game button
new_game_button = tk.Button(
    main,
    text="NEW GAME",
    font=("Arial", 11, "bold"),
    bg=GREEN,
    fg=BG,
    activebackground=CYAN,
    activeforeground=BG,
    relief="flat",
    cursor="hand2",
    padx=30,
    pady=12,
    command=reset_game
)


# Footer
tk.Label(
    main,
    text="BUILT WITH PYTHON & TKINTER",
    font=("Arial", 8),
    bg=BG,
    fg=MUTED
).pack(side="bottom", pady=5)


# Run application
root.mainloop()
