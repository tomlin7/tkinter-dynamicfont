import tkinter as tk
from tkinter import font
import tkinter_dynamicfont

root = tk.Tk()
root.geometry("400x200")

# Load the custom font file
# Make sure to use the correct relative or absolute path
tkinter_dynamicfont.load_font("assets/fonts/PressStart2P-Regular.ttf")

# Use the font family name
# If you don't know the family name, print(tkinter_dynamicfont.get_families())
custom_style = font.Font(family="Press Start 2P", size=16)

label = tk.Label(root, text="Retro Gaming Font!", font=custom_style)
label.pack(expand=True)

root.mainloop()
