from datetime import datetime


def normalize_date(date_str):

    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%m/%d/%Y",
        "%d-%m-%Y"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(
                date_str,
                fmt
            ).date()
        except:
            pass

    return None