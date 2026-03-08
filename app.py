import customtkinter as ctk
import random

# ============================================================
# ORIGINAL CODE FROM hangman.py (untouched)
# ============================================================

words = ("apple", "orange", "banana", "coconut")

hangman = {0 : ("  ",
                "  ",
                "  "),
           1 : (" ° ",
                "  ",
                "  "),
           2 : (" ° ",
                " | ",
                "  "),
           3 : (" ° ",
                "/| ",
                "  "),
           4 : (" ° ",
                "/|\\ ",
                "  "),
           5 : (" ° ",
                "/|\\ ",
                "/ "),
           6 : (" ° ",
                "/|\\ ",
                "/ \\ "),}

def display_man(worog_guesses):
    for line in hangman[worog_guesses]:
        print(line)



def display_hint(hint):
    print(" ".join(hint))

def display_answer(answer):
    print(" ".join(answer))

# ============================================================
# GUI WRAPPER (uses the original code above)
# ============================================================


class HangmanApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🎯 Hangman Game")
        self.geometry("500x600")
        self.resizable(False, False)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.answer = ""
        self.hint = []
        self.worog_guesses = 0
        self.guessess_lettre = set()
        self.isrinning = True

        self._build_ui()
        self.new_game()

    def _build_ui(self):
        # Title
        ctk.CTkLabel(self, text="🎯 Hangman", font=("Segoe UI", 28, "bold"),
                      text_color="#7C3AED").pack(pady=(15, 3))
        ctk.CTkLabel(self, text="Guess the fruit — one letter at a time!",
                      font=("Segoe UI", 13), text_color="#888").pack()

        # Hangman ASCII display
        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(pady=(10, 0), fill="x", padx=30)

        self.hangman_label = ctk.CTkLabel(top_frame, text="", font=("Courier New", 28),
                                           justify="center", text_color="#FF6B6B",
                                           width=120, height=100)
        self.hangman_label.pack(side="left", padx=(40, 0))

        self.wrong_label = ctk.CTkLabel(top_frame, text="0 / 6", font=("Segoe UI", 16, "bold"),
                                         text_color="#666")
        self.wrong_label.pack(side="right", padx=(0, 40))

        # Word hint display (uses display_hint logic)
        self.word_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 32, "bold"),
                                        text_color="#fff")
        self.word_label.pack(pady=(10, 5))

        # Result
        self.result_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 15, "bold"))
        self.result_label.pack(pady=(0, 10))

        # Keyboard
        self.keyboard_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.keyboard_frame.pack(pady=5, padx=20)

        self.key_buttons = {}
        rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
        for r_idx, row in enumerate(rows):
            row_frame = ctk.CTkFrame(self.keyboard_frame, fg_color="transparent")
            row_frame.pack(pady=2)
            for letter in row:
                btn = ctk.CTkButton(row_frame, text=letter.upper(), width=38, height=38,
                                     font=("Segoe UI", 13, "bold"), corner_radius=8,
                                     fg_color="#2a2a3e", hover_color="#4a3a6e",
                                     command=lambda l=letter: self.gesse(l))
                btn.pack(side="left", padx=2)
                self.key_buttons[letter] = btn

        # New Game button
        self.new_game_btn = ctk.CTkButton(self, text="🔄 New Game", font=("Segoe UI", 14, "bold"),
                                           height=38, corner_radius=10,
                                           fg_color="#7C3AED", hover_color="#6D28D9",
                                           command=self.new_game)
        self.new_game_btn.pack(pady=(10, 15))

    def new_game(self):
        # Same as main() init in hangman.py
        self.answer = random.choice(words)
        self.hint = ["_"] * len(self.answer)
        self.worog_guesses = 0
        self.guessess_lettre = set()
        self.isrinning = True

        self.hangman_label.configure(text="")
        self.wrong_label.configure(text="0 / 6", text_color="#666")
        self.result_label.configure(text="")
        # display_hint(hint) → GUI version
        self.word_label.configure(text=" ".join(self.hint))

        for btn in self.key_buttons.values():
            btn.configure(state="normal", fg_color="#2a2a3e")

    def gesse(self, gessue):
        """Same logic as the while loop in hangman.py main()"""
        if not self.isrinning or gessue in self.guessess_lettre:
            return

        self.guessess_lettre.add(gessue)

        if gessue in self.answer:
            # Same as: if gessue in answer → reveal matching letters
            self.key_buttons[gessue].configure(fg_color="#065F46", state="disabled")
            for i in range(len(self.answer)):
                if self.answer[i] == gessue:
                    self.hint[i] = gessue
            # display_hint(hint) → GUI version
            self.word_label.configure(text=" ".join(self.hint))
        else:
            # Same as: worog_guesses += 1
            self.worog_guesses += 1
            self.key_buttons[gessue].configure(fg_color="#7F1D1D", state="disabled")
            # display_man(worog_guesses) → GUI version
            self.hangman_label.configure(text="\n".join(hangman[self.worog_guesses]))
            self.wrong_label.configure(text=f"{self.worog_guesses} / 6",
                                        text_color="#FF6B6B")

        # Same as: if worog_guesses == len(hangman)-1
        if self.worog_guesses == len(hangman) - 1:
            self.isrinning = False
            # display_man(worog_guesses)
            self.hangman_label.configure(text="\n".join(hangman[self.worog_guesses]))
            self.result_label.configure(
                text=f'you lose the right answer is {self.answer}',
                text_color="#FF6B6B")
            self._disable_all_keys()

        # Same as: if "_" not in hint → you win
        if "_" not in self.hint:
            self.isrinning = False
            # display_man(worog_guesses) + display_answer(answer)
            self.hangman_label.configure(text="\n".join(hangman[self.worog_guesses]))
            self.word_label.configure(text=" ".join(self.answer))
            self.result_label.configure(text="you win", text_color="#00FF88")
            self._disable_all_keys()

    def _disable_all_keys(self):
        for btn in self.key_buttons.values():
            btn.configure(state="disabled")


if __name__ == "__main__":
    app = HangmanApp()
    app.mainloop()
