import tkinter as tk
from tkinter import messagebox
from datetime import datetime, date
import calendar


def calculate_contributions():
    # Получаем данные из полей ввода
    start_str = entry_start.get().strip()
    end_str = entry_end.get().strip()
    amount_str = entry_amount.get().strip()

    # Проверка на пустые поля
    if not start_str or not end_str or not amount_str:
        messagebox.showerror("Ошибка", "Пожалуйста, заполните все поля.")
        return

    try:

        start_date = datetime.strptime(start_str, "%d.%m.%Y").date()
        end_date = datetime.strptime(end_str, "%d.%m.%Y").date()
        annual_amount = float(amount_str)

        if annual_amount <= 0:
            raise ValueError("Сумма должна быть больше нуля.")
        if start_date > end_date:
            raise ValueError("Дата регистрации не может быть позже даты закрытия.")

    except ValueError as e:
        # Если пользователь ввел что-то не то (или перепутал даты)
        messagebox.showerror("Ошибка ввода", f"Проверьте правильность ввода.\nФормат даты: ДД.ММ.ГГГГ\nДетали: {e}")
        return

    # Логика расчета
    total = 0.0
    monthly_amount = annual_amount / 12.0

    current_year = start_date.year
    current_month = start_date.month

    while (current_year < end_date.year) or (current_year == end_date.year and current_month <= end_date.month):
        days_in_month = calendar.monthrange(current_year, current_month)[1]


        start_day = start_date.day if (current_year == start_date.year and current_month == start_date.month) else 1
        end_day = end_date.day if (current_year == end_date.year and current_month == end_date.month) else days_in_month


        worked_days = end_day - start_day + 1


        month_contribution = (monthly_amount / days_in_month) * worked_days
        total += month_contribution


        current_month += 1
        if current_month > 12:
            current_month = 1
            current_year += 1

    # Вывод результата (округляем до 2 знаков и меняем точку на запятую для красоты)
    result_str = f"{total:.2f}".replace(".", ",")
    label_result.config(text=f"{result_str} руб.", fg="#1abc9c")



root = tk.Tk()
root.title("Взносы ИП")
root.geometry("350x350")
root.resizable(True, True)

# Настройки шрифтов
font_label = ("Arial", 10)
font_entry = ("Arial", 11)

# Дата начала
tk.Label(root, text="Дата регистрации (ДД.ММ.ГГГГ):", font=font_label).pack(pady=(15, 0))
entry_start = tk.Entry(root, font=font_entry, justify="center")
entry_start.pack(pady=5)

# Дата окончания
tk.Label(root, text="Дата закрытия (ДД.ММ.ГГГГ):", font=font_label).pack(pady=(10, 0))
entry_end = tk.Entry(root, font=font_entry, justify="center")
entry_end.pack(pady=5)

# Годовая сумма
tk.Label(root, text="Годовая сумма взносов (руб.):", font=font_label).pack(pady=(10, 0))
entry_amount = tk.Entry(root, font=font_entry, justify="center")
entry_amount.pack(pady=5)

# Кнопка расчета
btn_calc = tk.Button(root, text="Рассчитать", font=("Arial", 11, "bold"),
                     bg="#3498db", fg="white", activebackground="#2980b9",
                     command=calculate_contributions, cursor="hand2")
btn_calc.pack(pady=15, fill="x", padx=40)

# Поле для вывода результата
label_result = tk.Label(root, text="0,00 руб.", font=("Arial", 16, "bold"), fg="gray")
label_result.pack(pady=10)

# Запуск главного цикла приложения
root.mainloop()