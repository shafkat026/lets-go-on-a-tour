import json
import random
import tkinter as tk

with open("agree.json", "r", encoding="utf-8") as f:
    agree_messages = json.load(f)

with open("disagree.json", "r", encoding="utf-8") as f:
    disagree_messages = json.load(f)

window = tk.Tk()
window.geometry("800x1000")
window.columnconfigure((0, 1), weight=1)
window.rowconfigure((0, 3), weight=1)

agree = tk.BooleanVar(value=False)


def on_agree():
    agree.set(True)
    show_agreement()


def on_disagree():
    agree.set(False)
    show_agreement()


def show_agreement():
    if agree.get():
        label2.config(text=random.choice(agree_messages))
    else:
        label2.config(text=random.choice(disagree_messages))


label = tk.Label(window, text="Let's Go on a Tour", font=("Inter", 18), pady=30)
label.grid(row=1, column=0, columnspan=2, sticky="ew")

button = tk.Button(window, text="Agree", command=on_agree)
button.grid(pady=10, padx=10, row=2, column=0, sticky="e")

button2 = tk.Button(window, text="Disagree", command=on_disagree)
button2.grid(pady=10, padx=10, row=2, column=1, sticky="w")

label2 = tk.Label(window, font=("Inter", 14))
label2.grid(pady=10, row=3, column=0, columnspan=2, sticky="n")

window.mainloop()