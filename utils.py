from datetime import datetime

DATE_FORMAT = "%d-%m-%Y"
DATE_HINT = "ДД-ММ-ГГГГ"


def is_valid_date(value: str) -> bool:
    try:
        datetime.strptime(value, DATE_FORMAT)
        return True
    except ValueError:
        return False


def parse_db_date(date: str):
    return datetime.strptime(date, DATE_FORMAT)


def to_db_date(value: str) -> str:
    return datetime.strptime(value, DATE_FORMAT).strftime(DATE_FORMAT)


def week(date: str) -> str:
    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
    date_obj = parse_db_date(date)
    return days[date_obj.weekday()]


def days_diff(date: str) -> int:
    date_obj = parse_db_date(date).date()
    curr_day = datetime.now().date()
    diff = curr_day - date_obj
    return diff.days


def event_status(days: int):
    if days == 0:
        return "Сегодня"
    elif days > 0:
        return f"Прошло {days} дней"
    else:
        return f"Осталось {-days} дней"
