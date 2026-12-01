from database import DateDb
from gui.main_window import MainWindow

if __name__ == "__main__":
    db = DateDb()
    app = MainWindow(db)
    app.mainloop()
    db.close()
