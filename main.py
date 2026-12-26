import os

LINE = "Tomorrow I'll get up on the first alarm, I tell myself at 6:47, my thumb already hovering over snooze like it pays rent."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), LINE)
