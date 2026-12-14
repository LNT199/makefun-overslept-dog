import os

LINE = "My dog buried my phone at 5:58, guarded it like a bone, and all three alarms rang underground until noon."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
