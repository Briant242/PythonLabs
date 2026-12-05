import tkinter as tk
import ttkbootstrap as ttk
import random


#Random number
secret_number = random.randint(1, 100)

#Function
def guesslogic():
    number = guess_int.get()
    print(secret_number)
    if number == secret_number:
        text = f"You've got it! The secret number was {secret_number}!"
        output_str.set(text)
    elif number > secret_number:
        text = "Your guess was too high"
        output_str.set(text)
    elif number < secret_number:
        text = "Your guess was to low"
        output_str.set(text)
    else:
        text = "Input number only!(1-100)"
        output_str.set(text)


#Initial windows
app = ttk.Window(themename = "darkly")
app.title("Number Guess by jeryc0")
app.geometry("800x500")

#Header
header = ttk.Label(app, text= "Number Guess", font= "Calibri 24 bold").pack(pady= 8, padx= 4)
subheader = ttk.Label(app, text= "Pick any number 1-100", font="Calibri 15 bold").pack()

#Data
guess_int = tk.IntVar()
output_str = tk.StringVar()

#Number guessing entry
frame1 = ttk.Frame(app).pack(pady= 4)
guess = ttk.Entry(frame1, textvariable= guess_int).pack(side="left", padx= 2, pady=2)
button1 = ttk.Button(frame1, text="Guess", command= guesslogic).pack(side="left", padx=2, pady=2)


#Output
output_label = ttk.Label(app, textvariable=output_str, font="Calibri 15 bold").pack()

#App run
app.mainloop()