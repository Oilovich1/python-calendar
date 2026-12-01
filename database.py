import os
import sqlite3

from utils import to_db_date

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "DateDb.db")


class DateDb:
    def __init__(self, db_name=DEFAULT_DB_PATH):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self._create_table()

    def _create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS calendar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                event_name TEXT NOT NULL
            )
        ''')
        self.connection.commit()

    def add_event(self, date: str, name: str):
        date = to_db_date(date)
        self.cursor.execute(
            'INSERT INTO calendar(date, event_name) VALUES (?, ?)',
            (date, name)
        )
        self.connection.commit()
        return date

    def get_events(self, year: int, month: int):
        pattern = f"__-{month:02d}-{year}"
        self.cursor.execute(
            'SELECT date, event_name FROM calendar WHERE date LIKE ?', (pattern,)
        )
        events = []
        for row in self.cursor.fetchall():
            date, name = row
            event = (date, name)
            events.append(event)
        return events

    def clear(self):
        self.cursor.execute('DELETE FROM calendar')
        self.connection.commit()

    def close(self):
        self.connection.close()
