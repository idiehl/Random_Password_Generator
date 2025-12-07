import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

def generate_password(length, use_symbols):
    chars = string.ascii_letters + string.digits
    if use_symbols:
        chars += string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

def on_generate():
    length = password_length.get()
    use_symbols = symbols_var.get()
    pwd = generate_password(length, use_symbols)
    password_output.delete(0, tk.END)
    password_output.insert(0, pwd)

def copy_to_clipboard():
    pwd = password_output.get()
    if pwd:
        pyperclip.copy(pwd)
        messagebox.showinfo("Copied", "Password copied to clipboard!")

# GUI setup
root = tk.Tk()
root.title("✨ Password Generator")
root.geometry("400x250")
root.configure(bg="#2e2e2e")  # dark background

# Fonts and colors
FONT = ("Segoe UI", 11)
FG_COLOR = "#ffffff"
BG_COLOR = "#2e2e2e"
BUTTON_COLOR = "#4a90e2"

# Main frame
frame = tk.Frame(root, bg=BG_COLOR, padx=20, pady=20)
frame.pack(expand=True, fill="both")

# Password Length
tk.Label(frame, text="Password Length:", font=FONT, fg=FG_COLOR, bg=BG_COLOR).grid(row=0, column=0, sticky="w")
password_length = tk.IntVar(value=12)
length_slider = tk.Scale(frame, from_=4, to=32, orient="horizontal", variable=password_length,
                         bg=BG_COLOR, fg=FG_COLOR, troughcolor="#444", highlightthickness=0)
length_slider.grid(row=0, column=1, sticky="ew", padx=10)

# Include Symbols
symbols_var = tk.BooleanVar()
symbols_check = tk.Checkbutton(frame, text="Include Symbols", variable=symbols_var,
                               font=FONT, bg=BG_COLOR, fg=FG_COLOR, selectcolor=BG_COLOR, activebackground=BG_COLOR)
symbols_check.grid(row=1, column=0, columnspan=2, sticky="w", pady=10)

# Generate Button
generate_btn = tk.Button(frame, text="Generate Password", command=on_generate,
                         font=FONT, bg=BUTTON_COLOR, fg="white", activebackground="#357ABD", relief="flat")
generate_btn.grid(row=2, column=0, columnspan=2, pady=5, ipadx=10, ipady=4)

# Output Field
password_output = tk.Entry(frame, font=FONT, width=30, justify="center", relief="flat")
password_output.grid(row=3, column=0, columnspan=2, pady=10)

# Copy Button
copy_btn = tk.Button(frame, text="Copy to Clipboard", command=copy_to_clipboard,
                     font=FONT, bg="#5cb85c", fg="white", activebackground="#4cae4c", relief="flat")
copy_btn.grid(row=4, column=0, columnspan=2, pady=5, ipadx=10, ipady=4)

# Make it responsive
frame.grid_columnconfigure(1, weight=1)

root.mainloop()
