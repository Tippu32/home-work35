from tkinter import *
from datetime import date

# function to calculate age
def calculate_age():
    birth = birth_entry.get().split("-")

    year = int(birth[0])
    month = int(birth[1])
    day = int(birth[2])

    today = date.today()
    age = today.year - year

    # adjust if birthday not yet occurred this year
    if (today.month, today.day) < (month, day):
        age -= 1

    result_label.config(text="Your Age is: " + str(age))

# window
root = Tk()
root.title("Age Calculator")
root.geometry("300x200")

# widgets
Label(root, text="Enter Birth Date (YYYY-MM-DD)").pack(pady=10)

birth_entry = Entry(root)
birth_entry.pack()

Button(root, text="Calculate Age", command=calculate_age).pack(pady=10)

result_label = Label(root, text="")
result_label.pack()

# run app
root.mainloop()
