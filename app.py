import tkinter as tk
from tkinter import messagebox

from config import MIN_SALARY
from models import Employee


def add():
    try:
        salary = int(salary_entry.get())
        years = int(years_entry.get())
        if salary < MIN_SALARY:
            raise ValueError(f"Ең төмен жалақы: {MIN_SALARY}")
        employee = Employee(name_entry.get(), salary, years)
    except ValueError as error:
        messagebox.showerror("Қате", str(error))
        return

    text = str(employee)
    if hasattr(employee, "bonus"):
        text += f", үстемақы: {employee.bonus()} тг"
    listbox.insert(tk.END, text)


root = tk.Tk()
root.title("Қызметкерлер тізімі")

tk.Label(root, text="Аты").pack()
name_entry = tk.Entry(root, width=50)
name_entry.pack()

tk.Label(root, text="Жалақы").pack()
salary_entry = tk.Entry(root, width=50)
salary_entry.pack()

tk.Label(root, text="Еңбек өтілі (жыл)").pack()
years_entry = tk.Entry(root, width=50)
years_entry.pack()

tk.Button(root, text="Қосу", command=add).pack(pady=5)

listbox = tk.Listbox(root, width=70)
listbox.pack(padx=10, pady=10)

root.mainloop()