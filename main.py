import tkinter as tk
from tkinter import font as tkfont, messagebox
import random
import string

BG = "#0a0a1a"
CARD = "#13131f"
ACCENT = "#22d3ee"
GREEN = "#22c55e"
RED = "#ef4444"
ORANGE = "#f59e0b"
FG = "#e2e8f0"


class PasswordGenerator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Password Generator")
        self.resizable(True, True)
        self.configure(bg=BG)
        self.geometry("500x560")
        self._build()
        self._generate()

    def _build(self):
        tk.Label(self, text="🔐  Password Generator", bg=BG, fg=FG,
                 font=tkfont.Font(family="Helvetica", size=20, weight="bold")).pack(pady=(24,6))

        card = tk.Frame(self, bg=CARD, padx=30, pady=24)
        card.pack(padx=24, fill="x")

        # Length
        lf = tkfont.Font(family="Helvetica", size=11)
        tk.Label(card, text="Length:", bg=CARD, fg="#94a3b8", font=lf).pack(anchor="w")
        self.length_var = tk.IntVar(value=16)
        len_f = tk.Frame(card, bg=CARD)
        len_f.pack(fill="x", pady=(4,14))
        self.len_lbl = tk.Label(len_f, textvariable=self.length_var, bg=CARD, fg=ACCENT,
                                font=tkfont.Font(family="Courier", size=14, weight="bold"), width=4)
        self.len_lbl.pack(side="right")
        tk.Scale(len_f, variable=self.length_var, from_=6, to=64,
                 orient="horizontal", bg=CARD, fg=FG, troughcolor="#252540",
                 sliderrelief="flat", highlightthickness=0, length=300,
                 command=lambda e: self._generate()).pack(side="left", fill="x", expand=True)

        # Options
        self.opts = {}
        for text, key, default in [
            ("Uppercase (A-Z)", "upper", True),
            ("Lowercase (a-z)", "lower", True),
            ("Digits (0-9)",    "digits", True),
            ("Symbols (!@#...)", "symbols", True),
            ("No Ambiguous (0O1Il)", "noambig", False),
        ]:
            var = tk.BooleanVar(value=default)
            self.opts[key] = var
            tk.Checkbutton(card, text=text, variable=var, command=self._generate,
                           bg=CARD, fg=FG, selectcolor=ACCENT, activebackground=CARD,
                           font=lf).pack(anchor="w", pady=2)

        # Password display
        pw_f = tk.Frame(self, bg="#090916", padx=16, pady=14)
        pw_f.pack(padx=24, pady=16, fill="x")
        self.pw_var = tk.StringVar()
        tk.Entry(pw_f, textvariable=self.pw_var, font=tkfont.Font(family="Courier", size=18),
                 bg="#090916", fg=ACCENT, insertbackground=ACCENT, relief="flat",
                 state="readonly", readonlybackground="#090916", justify="center").pack(fill="x")

        # Strength bar
        self.strength_frame = tk.Frame(self, bg=BG)
        self.strength_frame.pack(padx=24, fill="x")
        self.strength_canvas = tk.Canvas(self.strength_frame, height=8, bg="#1e1e3a",
                                         highlightthickness=0)
        self.strength_canvas.pack(fill="x")
        self.strength_lbl = tk.Label(self.strength_frame, text="", bg=BG, fg=GREEN,
                                     font=tkfont.Font(family="Helvetica", size=11))
        self.strength_lbl.pack(anchor="e")

        # Buttons
        btn_f = tk.Frame(self, bg=BG)
        btn_f.pack(pady=16)
        bf = tkfont.Font(family="Helvetica", size=13, weight="bold")
        tk.Button(btn_f, text="🔄  Generate", command=self._generate,
                  bg=ACCENT, fg="#090916", relief="flat", font=bf,
                  padx=20, pady=10, cursor="hand2").pack(side="left", padx=8)
        tk.Button(btn_f, text="📋  Copy", command=self._copy,
                  bg=GREEN, fg="white", relief="flat", font=bf,
                  padx=20, pady=10, cursor="hand2").pack(side="left", padx=8)

        self.copy_lbl = tk.Label(self, text="", bg=BG, fg=GREEN,
                                 font=tkfont.Font(family="Helvetica", size=11))
        self.copy_lbl.pack()

    def _generate(self, *_):
        chars = ""
        ambig = "0O1Il"
        if self.opts["upper"].get():
            pool = string.ascii_uppercase
            if self.opts["noambig"].get():
                pool = "".join(c for c in pool if c not in ambig)
            chars += pool
        if self.opts["lower"].get():
            pool = string.ascii_lowercase
            if self.opts["noambig"].get():
                pool = "".join(c for c in pool if c not in ambig)
            chars += pool
        if self.opts["digits"].get():
            pool = string.digits
            if self.opts["noambig"].get():
                pool = "".join(c for c in pool if c not in ambig)
            chars += pool
        if self.opts["symbols"].get():
            chars += "!@#$%^&*()-_=+[]{}|;:,.<>?"
        if not chars:
            chars = string.ascii_lowercase
        length = self.length_var.get()
        pw = "".join(random.choices(chars, k=length))
        self.pw_var.set(pw)
        self._update_strength(pw)
        self.copy_lbl.config(text="")

    def _update_strength(self, pw):
        score = 0
        if len(pw) >= 12: score += 1
        if len(pw) >= 20: score += 1
        if any(c.isupper() for c in pw): score += 1
        if any(c.islower() for c in pw): score += 1
        if any(c.isdigit() for c in pw): score += 1
        if any(c in "!@#$%^&*()" for c in pw): score += 1

        labels = ["Very Weak","Weak","Fair","Good","Strong","Very Strong"]
        colors = [RED, ORANGE, ORANGE, "#eab308", GREEN, ACCENT]
        idx = min(score, 5)
        w = self.strength_canvas.winfo_width() or 400
        self.strength_canvas.delete("all")
        fill_w = int(w * (idx+1) / 6)
        self.strength_canvas.create_rectangle(0, 0, fill_w, 8, fill=colors[idx], outline="")
        self.strength_lbl.config(text=labels[idx], fg=colors[idx])

    def _copy(self):
        self.clipboard_clear()
        self.clipboard_append(self.pw_var.get())
        self.copy_lbl.config(text="✅ Copied to clipboard!")


if __name__ == "__main__":
    PasswordGenerator().mainloop()
