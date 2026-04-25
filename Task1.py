import random
import tkinter as tk
from tkinter import messagebox

words = ["apple", "table", "chair", "plant", "light"]
word = random.choice(words)

display = ["_"] * len(word)
guessed_letters = []
chances = 6

root = tk.Tk()
root.title(" Hangman Game")
root.geometry("500x600")
root.config(bg="#1e272e")

# Title
title = tk.Label(root, text="HANGMAN GAME", font=("Arial", 26, "bold"),
                 fg="white", bg="#1e272e")
title.pack(pady=10)

# Word display
word_label = tk.Label(root, text=" ".join(display), font=("Arial", 32, "bold"),
                      fg="#00cec9", bg="#1e272e")
word_label.pack(pady=20)

# Info
info_label = tk.Label(root, text=f" Chances: {chances}",
                      font=("Arial", 14), fg="white", bg="#1e272e")
info_label.pack()

guessed_label = tk.Label(root, text=" Guessed: []",
                         font=("Arial", 12), fg="lightgray", bg="#1e272e")
guessed_label.pack(pady=10)

# Result function
def check_letter(letter):
    global chances

    if letter in guessed_letters:
        return

    guessed_letters.append(letter)

    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                display[i] = letter
    else:
        chances -= 1

    word_label.config(text=" ".join(display))
    info_label.config(text=f" Chances: {chances}")
    guessed_label.config(text=f" Guessed: {guessed_letters}")

    buttons[letter]["state"] = "disabled"
    buttons[letter].config(bg="#636e72")

    if "_" not in display:
        messagebox.showinfo("Result", "You Won!")
        root.destroy()

    elif chances == 0:
        messagebox.showinfo(" Result", f"You Lost!\nWord: {word}")
        root.destroy()

# Buttons frame
frame = tk.Frame(root, bg="#1e272e")
frame.pack(pady=20)

buttons = {}

# Stylish buttons
for i, letter in enumerate("abcdefghijklmnopqrstuvwxyz"):
    btn = tk.Button(frame,
                    text=letter.upper(),
                    width=4,
                    height=2,
                    font=("Arial", 10, "bold"),
                    bg="#0984e3",
                    fg="white",
                    activebackground="#74b9ff",
                    command=lambda l=letter: check_letter(l))
    
    btn.grid(row=i//6, column=i%6, padx=6, pady=6)
    buttons[letter] = btn

# Restart button
def restart():
    root.destroy()
    import subprocess
    subprocess.call(["python", __file__])

restart_btn = tk.Button(root, text="🔄 Restart Game",
                        font=("Arial", 12, "bold"),
                        bg="#00b894", fg="white",
                        padx=10, pady=5,
                        command=restart)
restart_btn.pack(pady=10)

root.mainloop()