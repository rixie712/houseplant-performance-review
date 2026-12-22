import os

LINE = "My houseplant's performance review said 'exceeds at photosynthesis, absent from every meeting' — promoted to the sunny corner."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
