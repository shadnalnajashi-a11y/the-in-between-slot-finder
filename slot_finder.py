from datetime import date, timedelta

DEFAULT_START_TIMES = ("08:00", "10:00", "12:00", "14:00", "16:00", "18:00")


def _normalize_time(time_str):
    """Normalize a 24-hour 'H:MM' or 'HH:MM' string to 'HH:MM'."""
    parts = time_str.strip().split(":")
    if len(parts) != 2 or not all(p.isdigit() for p in parts):
        raise ValueError(f"Invalid time format: {time_str!r} (expected HH:MM)")
    hour, minute = int(parts[0]), int(parts[1])
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(f"Invalid time value: {time_str!r} (expected HH:MM)")
    return f"{hour:02d}:{minute:02d}"


def find_earliest_slot(booked, blocked_days, start_date, days_ahead=90,
                       start_times=DEFAULT_START_TIMES):
    if days_ahead <= 0:
        return None

    normalized_booked = {(day, _normalize_time(start)) for day, start in booked}
    normalized_starts = tuple(_normalize_time(start) for start in start_times)

    for offset in range(days_ahead):
        day = start_date + timedelta(days=offset)
        if day in blocked_days:
            continue
        for start in normalized_starts:
            if (day, start) not in normalized_booked:
                return (day, start)
    return None


if __name__ == "__main__":
    d1 = date(2027, 2, 1)
    booked = {(d1, "08:00"), (d1, "10:00")}
    blocked = set()
    print(find_earliest_slot(booked, blocked, d1))
