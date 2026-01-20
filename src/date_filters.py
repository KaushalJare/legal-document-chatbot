from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

def get_next_month_range():
    today = datetime.today()
    first_day_next_month = (today.replace(day=1) + relativedelta(months=1))
    last_day_next_month = first_day_next_month + relativedelta(months=1) - timedelta(days=1)
    return first_day_next_month, last_day_next_month


def is_expiring_next_month(expiry_date_str):
    if not expiry_date_str:
        return False

    expiry_date = datetime.fromisoformat(expiry_date_str)
    start, end = get_next_month_range()
    return start <= expiry_date <= end
