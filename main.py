import os

LINE = "Your session expired and took your unsaved work with it; log in again—we saved the empty form perfectly, so call that last hour a rehearsal."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
