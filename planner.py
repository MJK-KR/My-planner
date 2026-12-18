def format_activity(start_time, title):
    hour, minute = start_time.split(":")
    start_minutes = int(hour) * 60 + int(minute)
    end_minutes = (start_minutes + 30) % (24 * 60)

    end_hour, end_minute = divmod(end_minutes, 60)
    return f"{start_time}-{end_hour:02d}:{end_minute:02d} {title}"

activities= []

while True:
    start_time = input("Enter the start time (HH:MM), or press Enter to finish: ")
    if start_time == "":
        break
    else:
        title = input("Enter activity name: ")
        activity = format_activity(start_time, title)
        activities.append(activity)

print("Today's plan")
with open("daily_plan.txt", "w", encoding="utf-8") as file:
    for activity in activities:
        print(activity)
        file.write(activity + "\n")