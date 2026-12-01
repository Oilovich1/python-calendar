import os
from tkinter import *


class MainWindow(Tk):
    def __init__(self, db):
        super().__init__()
        self.db = db

        self.title("Календарь событий")
        self.geometry("800x600")

        title_label = Label(self, text="Календарь событий",
                            font=("Arial", 16, "bold"))
        title_label.pack(pady=20)

        try:
            logo_path = os.path.join(os.path.dirname(__file__), "logo.png")
            self.logo_image = PhotoImage(file=logo_path)
            logo_label = Label(self, image=self.logo_image)
            logo_label.pack(pady=10)
        except TclError:
            placeholder = Label(self, text="[Здесь будет логотип]", fg="gray")
            placeholder.pack(pady=10)

        btn_add = Button(self, text="Добавить событие",  command=self.open_add_window, width=25)
        btn_add.pack(pady=10)

        btn_view = Button(self, text="Просмотр событий",  command=self.open_view_window, width=25)
        btn_view.pack(pady=10)

    def open_add_window(self):
        from gui.add_window import AddWindow
        AddWindow(self, self.db)

    def open_view_window(self):
        from gui.view_window import ViewWindow
        ViewWindow(self, self.db)


if __name__ == "__main__":
    from database import DateDb

    db = DateDb()
    app = MainWindow(db)
    app.mainloop()
    db.close()
