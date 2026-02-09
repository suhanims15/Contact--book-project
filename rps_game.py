import tkinter as tk
import random

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors - CodSoft Task")
        self.root.geometry("420x420")
        self.root.resizable(False, False)

        self.user_score = 0
        self.computer_score = 0
        self.options = ["Rock", "Paper", "Scissors"]

        self.create_ui()

    def create_ui(self):
        tk.Label(self.root, text="Rock Paper Scissors", font=("Segoe UI", 20, "bold")).pack(pady=10)
        tk.Label(self.root, text="Select your move:", font=("Segoe UI", 12)).pack()

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)

        for move in self.options:
            tk.Button(
                btn_frame,
                text=move,
                width=12,
                font=("Segoe UI", 11),
                command=lambda m=move: self.play_round(m)
            ).pack(side="left", padx=5)

        self.info_label = tk.Label(self.root, text="", font=("Segoe UI", 12))
        self.info_label.pack(pady=10)

        self.result_label = tk.Label(self.root, text="", font=("Segoe UI", 14, "bold"))
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(self.root, text="You: 0 | Computer: 0", font=("Segoe UI", 12))
        self.score_label.pack(pady=10)

        tk.Button(self.root, text="Reset Game", command=self.reset_game).pack(pady=10)

    def play_round(self, user_move):
        computer_move = random.choice(self.options)

        outcome = self.check_winner(user_move, computer_move)

        self.info_label.config(
            text=f"You chose: {user_move} | Computer chose: {computer_move}"
        )
        self.result_label.config(text=outcome)
        self.score_label.config(text=f"You: {self.user_score} | Computer: {self.computer_score}")

    def check_winner(self, user, comp):
        if user == comp:
            return "It's a Tie 🤝"

        rules = {
            "Rock": "Scissors",
            "Scissors": "Paper",
            "Paper": "Rock"
        }

        if rules[user] == comp:
            self.user_score += 1
            return "You Win 🎉"
        else:
            self.computer_score += 1
            return "Computer Wins 😢"

    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.info_label.config(text="")
        self.result_label.config(text="")
        self.score_label.config(text="You: 0 | Computer: 0")


if __name__ == "__main__":
    root = tk.Tk()
    app = RPSGame(root)
    root.mainloop()
