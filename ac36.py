import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        # Get values from entry fields
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())
        
        # Create date of birth
        dob = date(year, month, day)
        today = date.today()
        
        # Calculate age in years
        age = today.year - dob.year
        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1
        
        # Update label
        result_label.config(text=f"Your Age: {age} years")
    except Exception as e:
        messagebox.showerror("Error", f"Invalid input: {e}")

# Main window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x250")

tk.Label(root, text="Enter Date of Birth").pack(pady=10)

tk.Label(root, text="Day:").pack()
entry_day = tk.Entry(root)
entry_day.pack()

tk.Label(root, text="Month:").pack()
entry_month = tk.Entry(root)
entry_month.pack()

tk.Label(root, text="Year:").pack()
entry_year = tk.Entry(root)
entry_year.pack()

tk.Button(root, text="Calculate Age", command=calculate_age).pack(pady=10)

result_label = tk.Label(root, text="Your Age: ")
result_label.pack(pady=10)

root.mainloop()
