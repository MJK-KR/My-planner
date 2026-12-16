def format_activity(start_time, title):
    hour, minute = start_time.split(":")
    start_minutes = int(hour) * 60 + int(minute)
    end_minutes = (start_minutes + 30) % (24 * 60)

    end_hour, end_minute = divmod(end_minutes, 60)
    return f"{start_time}-{end_hour:02d}:{end_minute:02d} {title}"


start_time = input("Enter the start time (HH:MM): ")
title = input("Enter your activity: ")
print(format_activity(start_time, title))