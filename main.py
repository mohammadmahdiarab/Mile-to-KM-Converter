from tkinter import Tk, Label, Entry, Button, messagebox

window = Tk()
window.title("Mile to KM")

label = Label(window, text="Mile")
label.grid(row=0, column=0, padx=10, pady=10, sticky="e")

entry = Entry(window, width=40)
entry.grid(row=0, column=1, padx=(0, 20), pady=10, sticky="w")


def calculate():
    try:
        mile = float(entry.get())
    except ValueError:
        messagebox.showerror("Error", "Invalid value. Please enter a number.")
        result.config(text="Invalid value", fg="red")
    else:
        km = round(mile * 1.6, 2)
        result.config(text=f"{mile} miles is equal to {km} km", fg="green")


result = Label(window, text="")
result.grid(row=1, column=1, padx=10, pady=(0, 10))

calculate_button = Button(window, text="Calculate", command=calculate)
calculate_button.grid(row=2, column=1, padx=10, pady=10)

window.mainloop()
