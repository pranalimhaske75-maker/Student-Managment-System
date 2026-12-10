
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("350x420")
root.configure(bg="#222222")

current_player = "X"
buttons = []

def check_winner():
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if buttons[a]["text"] == buttons[b]["text"] == buttons[c]["text"] != "":
            return True

    return False

def click_button(index):
    global current_player

    if buttons[index]["text"] != "":
        return

    buttons[index].config(
        text=current_player,
        fg="#00ff99" if current_player == "X" else "#ff6699"
    )

    if check_winner():
        messagebox.showinfo("Game Over", f"Player {current_player} Wins!")
        reset_game()
        return

    if all(button["text"] != "" for button in buttons):
        messagebox.showinfo("Game Over", "It's a Draw!")
        reset_game()
        return

    current_player = "O" if current_player == "X" else "X"
    status.config(text=f"Player {current_player}'s Turn")

def reset_game():
    global current_player
    current_player = "X"

    for button in buttons:
        button.config(text="")

    status.config(text="Player X's Turn")

title = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 24, "bold"),
    bg="#222222",
    fg="white"
)
title.pack(pady=15)

status = tk.Label(
    root,
    text="Player X's Turn",
    font=("Arial", 16),
    bg="#222222",
    fg="yellow"
)
status.pack(pady=10)

frame = tk.Frame(root, bg="#222222")
frame.pack()

for i in range(9):
    button = tk.Button(
        frame,
        text="",
        font=("Arial", 25, "bold"),
        width=5,
        height=2,
        bg="#444444",
        command=lambda i=i: click_button(i)
    )
    button.grid(row=i // 3, column=i % 3, padx=4, pady=4)
    buttons.append(button)

restart = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 13, "bold"),
    bg="#00cc88",
    fg="black",
    command=reset_game
)
restart.pack(pady=20)

root.mainloop()
