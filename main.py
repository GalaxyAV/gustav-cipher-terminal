import tkinter as tk
from tkinter import scrolledtext

print("GUSTAV VERSION LOADED")

PLAIN = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CIPHER = "GUSTAVBCDEFHIJKLMNOPQRWXYZ"


# -----------------------------
# CIPHER
# -----------------------------
def encrypt(text):
    result = ""

    for c in text:
        if c.upper() in PLAIN:
            i = PLAIN.index(c.upper())
            n = CIPHER[i]

            result += n.lower() if c.islower() else n
        else:
            result += c

    return result


def decrypt(text):
    result = ""

    for c in text:
        if c.upper() in CIPHER:
            i = CIPHER.index(c.upper())
            n = PLAIN[i]

            result += n.lower() if c.islower() else n
        else:
            result += c

    return result


def forge():
    text = input_box.get("1.0", "end-1c")

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert("1.0", encrypt(text))
    output_box.config(state="disabled")


def translate():
    text = input_box.get("1.0", "end-1c")

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert("1.0", decrypt(text))
    output_box.config(state="disabled")


# -----------------------------
# MANUAL PANEL
# -----------------------------

manual_visible = False


def toggle_manual():
    global manual_visible

    if manual_visible:
        manual_frame.pack_forget()
        arrow_button.config(text="◀")
        manual_visible = False
    else:
        manual_frame.pack(side="right", fill="y")
        arrow_button.config(text="▶")
        manual_visible = True


# -----------------------------
# WINDOW
# -----------------------------

root = tk.Tk()
root.title("GUSTAV CIPHER TERMINAL")
root.geometry("1150x650")

BG = "#151126"
FG = "#C084FC"
BOX = "#201A35"

root.configure(bg=BG)

# -----------------------------
# HEADER
# -----------------------------

header = tk.Frame(root, bg=BG)
header.pack(fill="x")

title = tk.Label(
    header,
    text="GUSTAV CIPHER TERMINAL",
    font=("Consolas", 20, "bold"),
    fg=FG,
    bg=BG
)

title.pack(side="left", padx=15, pady=10)

arrow_button = tk.Button(
    header,
    text="◀",
    command=toggle_manual,
    bg=BG,
    fg=FG,
    bd=0,
    font=("Consolas", 14, "bold"),
)

arrow_button.pack(side="right", padx=5)

mog_button = tk.Button(
    header,
    text="M.O.G",
    command=toggle_manual,
    bg=BG,
    fg=FG,
    bd=0,
    font=("Consolas", 12, "bold"),
)

mog_button.pack(side="right")

# -----------------------------
# MAIN AREA
# -----------------------------

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True)

left = tk.Frame(main, bg=BG)
left.pack(side="left", fill="both", expand=True)

input_box = tk.Text(
    left,
    height=10,
    bg=BOX,
    fg=FG,
    insertbackground=FG,
    font=("Consolas", 12)
)
input_box.pack(fill="x", padx=10, pady=5)

buttons = tk.Frame(left, bg=BG)
buttons.pack()

tk.Button(
    buttons,
    text="TRANSLATE",
    command=translate,
    bg=FG,
    fg="black",
    width=15
).pack(side="left", padx=10)

tk.Button(
    buttons,
    text="FORGE",
    command=forge,
    bg=FG,
    fg="black",
    width=15
).pack(side="left", padx=10)

output_box = tk.Text(
    left,
    height=10,
    bg=BOX,
    fg=FG,
    font=("Consolas", 12),
    state="disabled"
)

output_box.pack(fill="both", expand=True, padx=10, pady=10)

# -----------------------------
# MANUAL
# -----------------------------

manual_frame = tk.Frame(
    main,
    bg="#1D1630",
    width=320
)

manual = scrolledtext.ScrolledText(
    manual_frame,
    bg="#1D1630",
    fg=FG,
    font=("Consolas", 10),
    wrap="word",
    bd=0
)

manual.pack(fill="both", expand=True)

manual.insert("1.0",
"""
M.O.G
Manual Of Gustav

==========================
WHAT IS GUSTAV?
==========================

GUSTAV is a keyword substitution language.

It converts readable English into
GUSTAV text.

Example

HELLO

↓

CAHHK

Only members that know the
cipher can translate it.

==========================
HOW TO USE
==========================

FORGE

Turns English into GUSTAV.

TRANSLATE

Turns GUSTAV back into English.

==========================
RULES
==========================

• English only

• Capitalization is preserved.

• Numbers stay unchanged.

• Punctuation stays unchanged.

==========================
COMMUNITY
==========================

Anyone may write in GUSTAV.

Use FORGE before sending.

Use TRANSLATE when receiving.

==========================
VERSION
==========================

GUSTAV TERMINAL

v1.0
""")

manual.config(state="disabled")

root.mainloop()
