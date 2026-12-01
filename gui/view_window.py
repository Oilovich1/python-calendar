from datetime import datetime
from tkinter import *

from utils import DATE_FORMAT, days_diff, event_status, week


class ViewWindow(Toplevel):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.focus_set()

        self.title("Просмотр событий")
        self.geometry("700x400")

        self.top_frame = Frame(self)
        self.top_frame.pack(side=TOP, fill=X, padx=10, pady=10)

        today = datetime.now()
        today_str = today.strftime(DATE_FORMAT) + ", " + week(today.strftime(DATE_FORMAT))
        Label(self.top_frame, text=f"Сегодня: {today_str}", font=("Arial", 12, "bold")).pack()

        self.left_frame = Frame(self)
        self.left_frame.pack(side=LEFT, fill=Y, padx=10, pady=10)

        Label(self.left_frame, text="Год:").pack(anchor=W)
        self.entry_year = Entry(self.left_frame, width=10)
        self.entry_year.insert(0, str(today.year))
        self.entry_year.pack(pady=5)

        Label(self.left_frame, text="Месяц:").pack(anchor=W)
        self.months = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
                       'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']

        self.months_list = Listbox(self.left_frame, selectmode=SINGLE, height=12, exportselection=0)
        for month in self.months:
            self.months_list.insert(END, month)
        self.months_list.select_set(today.month - 1)
        self.months_list.pack(pady=5)

        self.right_frame = Frame(self)
        self.right_frame.pack(side=RIGHT, fill=BOTH, expand=True, padx=10, pady=10)

        Label(self.right_frame, text="Название | Дата | День недели | Статус",
              font=("Arial", 10, "bold")).pack(anchor=W)

        self.events_list = Listbox(self.right_frame, width=70, height=15,exportselection=0)
        self.events_list.pack(fill=BOTH, expand=True)

        self.bottom_frame = Frame(self)
        self.bottom_frame.pack(side=BOTTOM, fill=X, padx=10, pady=10)

        btn_view = Button(self.bottom_frame, text="Просмотр",
                          command=self.load_events, width=15)
        btn_view.pack(side=LEFT, padx=5)

        btn_back = Button(self.bottom_frame, text="Назад",
                          command=self.destroy, width=15)
        btn_back.pack(side=RIGHT, padx=5)

    def load_events(self):
        self.events_list.delete(0, END)
        try:
            year = int(self.entry_year.get())
        except ValueError:
            return

        selected = self.months_list.curselection()
        if not selected:
            return
        month = selected[0] + 1

        events = self.db.get_events(year, month)

        for date_str, name in events:
            days = days_diff(date_str)
            status = event_status(days)
            day_of_week = week(date_str)

            row = f"{name} | {date_str} | {day_of_week} | {status}"
            self.events_list.insert(END, row)
