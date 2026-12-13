import os

review = "Great speech feature — I can say 'no worries' while actively experiencing several worries: ★★☆☆☆"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(review)
