import tkinter as tk
import random

CHOICES = ['Rock', 'Paper', 'Scissors']

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock-Paper-Scissors Game")
        self.user_score = 0
        self.computer_score = 0

        self.label = tk.Label(root, text="Choose Rock, Paper, or Scissors!", font=("Arial", 14))
        self.label.pack(pady=10)

        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack()
        for i, choice in enumerate(CHOICES):
            btn = tk.Button(self.buttons_frame, text=choice, width=12, font=("Arial", 12),
                            command=lambda c=choice: self.play_round(c))
            btn.grid(row=0, column=i, padx=10)

        self.result_label = tk.Label(root, text="", font=("Arial", 12))
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(root, text="Your Score: 0 | Computer Score: 0", font=("Arial", 12))
        self.score_label.pack(pady=10)

    def play_round(self, user_choice):
        computer_choice = random.choice(CHOICES)
        result = self.determine_winner(user_choice, computer_choice)

        result_text = (
            f"Your choice: {user_choice}\n"
            f"Computer's choice: {computer_choice}\n"
        )
        if result == "tie":
            result_text += "It's a TIE! 🤝"
        elif result == "win":
            result_text += "You WIN! 🎉"
            self.user_score += 1
        else:
            result_text += "You LOSE! 😢"
            self.computer_score += 1

        self.result_label.config(text=result_text)
        self.score_label.config(
            text=f"Your Score: {self.user_score} | Computer Score: {self.computer_score}"
        )

    def determine_winner(self, user, computer):
        if user == computer:
            return "tie"
        elif (
            (user == 'Rock' and computer == 'Scissors') or
            (user == 'Paper' and computer == 'Rock') or
            (user == 'Scissors' and computer == 'Paper')
        ):
            return "win"
        else:
            return "lose"

if __name__ == "__main__":
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()