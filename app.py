import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

from config import MIN_SALARY
from models import Employee


def read_form():
    name = name_entry.get().strip()

    try:
        salary = int(salary_entry.get())
        years = int(years_entry.get())
    except ValueError:
        messagebox.showerror("Қате", "Жалақы мен өтілге бүтін сан жазыңыз")
        return None

    if salary < MIN_SALARY:
        messagebox.showerror("Қате", f"Ең төмен жалақы: {MIN_SALARY}")
        return None

    if years < 0:
        messagebox.showerror("Қате", "Өтіл теріс болмауы керек")
        return None

    try:
        employee = Employee(name, salary, years)
    except ValueError as error:
        messagebox.showerror("Қате", str(error))
        return None

    return (name, salary, years, employee.bonus())


def clear_form():
    name_entry.delete(0, tk.END)
    salary_entry.delete(0, tk.END)
    years_entry.delete(0, tk.END)
    table.selection_remove(table.selection())
    name_entry.focus()


def add_employee():
    values = read_form()
    if values is None:
        return
    table.insert("", tk.END, values=values)
    clear_form()
    update_total()


def edit_employee():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Назар аударыңыз", "Кестеден қызметкерді таңдаңыз")
        return
    values = read_form()
    if values is None:
        return
    table.item(selected[0], values=values)
    clear_form()


def delete_employee():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Назар аударыңыз", "Кестеден қызметкерді таңдаңыз")
        return
    if messagebox.askyesno("Өшіру", "Таңдалған қызметкерді өшіру керек пе?"):
        table.delete(selected[0])
        clear_form()
        update_total()


def fill_form(event):
    selected = table.selection()
    if not selected:
        return
    values = table.item(selected[0], "values")
    name_entry.delete(0, tk.END)
    name_entry.insert(0, values[0])
    salary_entry.delete(0, tk.END)
    salary_entry.insert(0, values[1])
    years_entry.delete(0, tk.END)
    years_entry.insert(0, values[2])


def update_total():
    count = len(table.get_children())
    total_label.config(text=f"Барлығы: {count} қызметкер")


def make_button(parent, text, color, command):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg="white",
        activebackground=color,
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        width=12,
        pady=6,
        cursor="hand2",
    )
    button.pack(side="left", padx=6)


root = tk.Tk()
root.title("Қызметкерлер тізімі")
root.geometry("760x560")
root.configure(bg="#eef2f7")

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    font=("Segoe UI", 10),
    rowheight=28,
)
style.configure(
    "Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
    background="#1e3a5f",
    foreground="white",
)

title_label = tk.Label(
    root,
    text="Қызметкерлер тізімі",
    bg="#1e3a5f",
    fg="white",
    font=("Segoe UI", 18, "bold"),
    pady=12,
)
title_label.pack(fill="x")

form = tk.Frame(root, bg="#eef2f7")
form.pack(pady=15)

tk.Label(form, text="Аты", bg="#eef2f7").grid(row=0, column=0, sticky="w", padx=10, pady=5)
name_entry = ttk.Entry(form, width=35)
name_entry.grid(row=0, column=1)

tk.Label(form, text="Жалақы (тг)", bg="#eef2f7").grid(row=1, column=0, sticky="w", padx=10, pady=5)
salary_entry = ttk.Entry(form, width=35)
salary_entry.grid(row=1, column=1)

tk.Label(form, text="Еңбек өтілі (жыл)", bg="#eef2f7").grid(row=2, column=0, sticky="w", padx=10, pady=5)
years_entry = ttk.Entry(form, width=35)
years_entry.grid(row=2, column=1)

buttons = tk.Frame(root, bg="#eef2f7")
buttons.pack()

make_button(buttons, "Қосу", "#2e7d32", add_employee)
make_button(buttons, "Өзгерту", "#1565c0", edit_employee)
make_button(buttons, "Өшіру", "#c62828", delete_employee)
make_button(buttons, "Тазалау", "#546e7a", clear_form)

columns = ("name", "salary", "years", "bonus")
table = ttk.Treeview(root, columns=columns, show="headings")

table.heading("name", text="Аты")
table.heading("salary", text="Жалақы")
table.heading("years", text="Өтілі")
table.heading("bonus", text="Үстемақы")

table.column("name", width=280)
table.column("salary", width=140, anchor="center")
table.column("years", width=90, anchor="center")
table.column("bonus", width=140, anchor="center")

table.pack(fill="both", expand=True, padx=20, pady=15)
table.bind("<<TreeviewSelect>>", fill_form)

total_label = tk.Label(root, text="Барлығы: 0 қызметкер", bg="#eef2f7")
total_label.pack(pady=(0, 10))

root.mainloop()