import tkinter as tk
from tkinter import messagebox

# ---------------- Calculate Loan ----------------
def calculate():
    try:
        principal = float(principal_entry.get())
        annual_rate = float(rate_entry.get())
        years = int(years_entry.get())

        monthly_rate = annual_rate / 12 / 100
        months = years * 12

        if monthly_rate == 0:
            emi = principal / months
        else:
            emi = (
                principal
                * monthly_rate
                * (1 + monthly_rate) ** months
            ) / (
                (1 + monthly_rate) ** months - 1
            )

        total_payment = emi * months
        total_interest = total_payment - principal

        emi_label.config(text=f"₹ {emi:.2f}")
        payment_label.config(text=f"₹ {total_payment:.2f}")
        interest_label.config(text=f"₹ {total_interest:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# ---------------- Clear Fields ----------------
def clear():
    principal_entry.delete(0, tk.END)
    rate_entry.delete(0, tk.END)
    years_entry.delete(0, tk.END)

    emi_label.config(text="₹ 0.00")
    payment_label.config(text="₹ 0.00")
    interest_label.config(text="₹ 0.00")

# ---------------- Window ----------------
root = tk.Tk()
root.title("Loan Calculator")
root.geometry("450x450")
root.configure(bg="#f0f8ff")

# ---------------- Title ----------------
title = tk.Label(
    root,
    text="Loan Calculator",
    font=("Arial", 20, "bold"),
    bg="#f0f8ff",
    fg="darkblue"
)
title.pack(pady=10)

# ---------------- Loan Amount ----------------
tk.Label(
    root,
    text="Loan Amount (₹)",
    font=("Arial", 12),
    bg="#f0f8ff"
).pack()

principal_entry = tk.Entry(root, font=("Arial", 12), width=25)
principal_entry.pack(pady=5)

# ---------------- Interest Rate ----------------
tk.Label(
    root,
    text="Annual Interest Rate (%)",
    font=("Arial", 12),
    bg="#f0f8ff"
).pack()

rate_entry = tk.Entry(root, font=("Arial", 12), width=25)
rate_entry.pack(pady=5)

# ---------------- Loan Years ----------------
tk.Label(
    root,
    text="Loan Term (Years)",
    font=("Arial", 12),
    bg="#f0f8ff"
).pack()

years_entry = tk.Entry(root, font=("Arial", 12), width=25)
years_entry.pack(pady=5)

# ---------------- Buttons ----------------
button_frame = tk.Frame(root, bg="#f0f8ff")
button_frame.pack(pady=15)

calculate_btn = tk.Button(
    button_frame,
    text="Calculate",
    font=("Arial", 12),
    bg="green",
    fg="white",
    command=calculate
)
calculate_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=clear
)
clear_btn.grid(row=0, column=1, padx=10)

# ---------------- Result Frame ----------------
result_frame = tk.Frame(root, bg="#e6f7ff", bd=2, relief="ridge")
result_frame.pack(fill="x", padx=20, pady=15)

tk.Label(
    result_frame,
    text="Monthly EMI:",
    font=("Arial", 12),
    bg="#e6f7ff"
).grid(row=0, column=0, padx=10, pady=10, sticky="w")

emi_label = tk.Label(
    result_frame,
    text="₹ 0.00",
    font=("Arial", 12, "bold"),
    bg="#e6f7ff",
    fg="blue"
)
emi_label.grid(row=0, column=1, padx=10)

tk.Label(
    result_frame,
    text="Total Payment:",
    font=("Arial", 12),
    bg="#e6f7ff"
).grid(row=1, column=0, padx=10, pady=10, sticky="w")

payment_label = tk.Label(
    result_frame,
    text="₹ 0.00",
    font=("Arial", 12, "bold"),
    bg="#e6f7ff",
    fg="green"
)
payment_label.grid(row=1, column=1, padx=10)

tk.Label(
    result_frame,
    text="Total Interest:",
    font=("Arial", 12),
    bg="#e6f7ff"
).grid(row=2, column=0, padx=10, pady=10, sticky="w")

interest_label = tk.Label(
    result_frame,
    text="₹ 0.00",
    font=("Arial", 12, "bold"),
    bg="#e6f7ff",
    fg="red"
)
interest_label.grid(row=2, column=1, padx=10)

root.mainloop()