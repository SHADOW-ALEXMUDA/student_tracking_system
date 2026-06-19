from datetime import datetime


def current_time():

    return datetime.utcnow()


def percentage(
    value,
    total
):

    if total == 0:

        return 0

    return round(
        value / total * 100,
        2
    )