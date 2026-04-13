from tkinter import *

# Create window
window = Tk()
window.title("interest"" Calculator App")
window.geometry("400x400")

# Function to calculate interest
def calculate_interest():
    try:
        p = float(entry_principal.get())
        t = float(entry_time.get())
        r = float(entry_rate.get())

        # Simple Interest
        si = (p * t * r) / 100

        # Compound Interest
        amount = p * (1 + r/100) ** t
        ci = amount - p

        label_si_result.config(text=f"Simple Interest: {si:.2f}")
        label_ci_result.config(text=f"Compound Interest: {ci:.2f}")

    except:
        label_si_result.config(text="Invalid input")
        label_ci_result.config(text="")

# Labels and Entry fields
label_principal = Label(window, text="Principal:")
label_principal.grid(row=0, column=0, padx=10, pady=10)

entry_principal = Entry(window)
entry_principal.grid(row=0, column=1, padx=10, pady=10)

label_time = Label(window, text="Time (years):")
label_time.grid(row=1, column=0, padx=10, pady=10)

entry_time = Entry(window)
entry_time.grid(row=1, column=1, padx=10, pady=10)

label_rate = Label(window, text="Rate (%):")
label_rate.grid(row=2, column=0, padx=10, pady=10)

entry_rate = Entry(window)
entry_rate.grid(row=2, column=1, padx=10, pady=10)

# Button
button_calculate = Button(window, text="Calculate Interest", command=calculate_interest)
button_calculate.grid(row=3, column=0, columnspan=2, pady=20)

# Result labels
label_si_result = Label(window, text="Simple Interest:")
label_si_result.grid(row=4, column=0, columnspan=2)

label_ci_result = Label(window, text="Compound Interest:")
label_ci_result.grid(row=5, column=0, columnspan=2)

window.mainloop()