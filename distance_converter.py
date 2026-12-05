import tkinter as tk
import ttkbootstrap as ttk


# Command Logic for Convert
def convert():
    miles = miles_int.get()
    operations = miles * 1.6
    output = f"{miles} kilometers is {operations} miles!"
    output_var.set(output)

# Theme change logic/function
def themechange():
    picked_theme = theme.get()
    windows.style.theme_use(picked_theme)

# Window
n = "journal"
windows = ttk.Window(themename=n)
windows.title("Distance Conver by jeryc0")
windows.geometry("600x300")

# Widgets

# Title and subheader
title_label = ttk.Label(
    master= windows, 
    text= "Distance Converter", 
    font="Calibri 24 bold"
    )
header2 = ttk.Label(
    master=windows, 
    text="Kilometers to Miles", 
    font="Calibri 14 bold"
    )
title_label.pack(pady=5)
header2.pack(pady=5)

# Distance input and button
entry_frame = ttk.Frame(master= windows)
miles_int = tk.IntVar()
distance_input = ttk.Entry(
    master=entry_frame, 
    textvariable=miles_int
    )
entry_button = ttk.Button(
    master=entry_frame, 
    text="Convert", 
    command=convert
    )
distance_input.pack(side="left", padx= 5)
entry_button.pack(side="left", padx= 5)
entry_frame.pack()

# Output text
output_var = tk.StringVar()
output_label = ttk.Label(
    master=windows, 
    textvariable=output_var, 
    font="Calibri 17"
    )
output_label.pack(pady=10)

# Theme Changer
theme = tk.StringVar()
theme_label = ttk.Label(
    master=windows, 
    text="Change theme", 
    font="Calibri 15 bold"
    ).pack()
option_frame = ttk.Frame(
    master=windows
    ).pack()
radio1 = ttk.Radiobutton(
    option_frame, 
    text="Dark Mode", 
    value="darkly", 
    variable=theme
    ).pack(side="left", padx= 2, pady= 2)
radio2 = ttk.Radiobutton(
    option_frame, 
    text="Light Mode", 
    value= "journal", 
    variable=theme
    ).pack(side="left", padx= 2, pady= 2)
btn =  ttk.Button(
    windows, 
    text="Change", 
    command=themechange
    ).pack()

# Creating the main loop
windows.mainloop()