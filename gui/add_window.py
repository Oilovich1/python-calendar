from tkinter import *
from tkinter import messagebox

from utils import DATE_HINT, is_valid_date


class AddWindow(Toplevel):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.focus_set()

        self.title("Добавить событие")
        self.geometry("300x300")
        self.resizable(False, False)

        Label(self, text="Название события:").pack(pady=(20, 5))
        self.entry_name = Entry(self, width=30)
        self.entry_name.pack(pady=5)

        Label(self, text=f"Дата ({DATE_HINT}):").pack(pady=5)
        self.entry_date = Entry(self, width=30)
        self.entry_date.pack(pady=5)

        btn_save = Button(self, text="Сохранить", command=self.save_event, width=15)
        btn_save.pack(pady=20)

    def save_event(self):
        name = self.entry_name.get().strip()
        date_input = self.entry_date.get().strip()

        if not name or not date_input:
            messagebox.showwarning("Внимание", "Пожалуйста, заполните оба поля")
            return

        if not is_valid_date(date_input):
            messagebox.showerror("Ошибка", f"Неверный формат даты!\nИспользуйте {DATE_HINT}")
            return

        stored_date = self.db.add_event(date_input, name)
        messagebox.showinfo("Успех", f"Событие {name} добавлено на {stored_date}")
        self.destroy()
