import tkinter as tk
import ttkbootstrap as ttk

windows = ttk.Window()
windows.title("Button Exercise")
windows.geometry("400x300")

#Button
btn_var = tk.StringVar()
exercise_btn = ttk.Button(windows, text="Hi I am a button!", textvariable=btn_var, command=lambda: print("Clicked!")).pack()

#CheckButton
chck_var = tk.IntVar()
exercise_chckbtn = ttk.Checkbutton(windows, text="Hi I am a check button", variable=chck_var, command=lambda: print(chck_var.get())).pack()
#Radio
rad_var = tk.IntVar()
exercise_rd1 = ttk.Radiobutton(windows, text="Button 1", variable=rad_var, command=lambda: print(rad_var.get())).pack()
exercise_rd2 = ttk.Radiobutton(windows, text="Button 2", variable=rad_var, command=lambda: print(rad_var.get())).pack()


# Exercise
def exer():
    print(ex_check.get())
    ex_check.set(False)

ex_rad = tk.StringVar()
ex_check = tk.BooleanVar()
rad1 = ttk.Radiobutton(windows, text="Rad 1", value="A", variable=ex_rad, command=exer).pack()
rad2 = ttk.Radiobutton(windows, text="Rad 2", value="B", variable=ex_rad, command=exer).pack()
check = ttk.Checkbutton(windows, text="Check 1", variable=ex_check, command=lambda: print(ex_rad.get())).pack()


windows.mainloop()