import os

LINE = "Alex. Dry since 11:39. Refill by 3:04 or I submit my stain ring as your performance review: 'mostly circles, no follow-through.'"
LIMIT = 159

assert len(LINE) <= LIMIT, f"line too long: {len(LINE)} > {LIMIT}"
assert "\n" not in LINE, "line must not contain a newline"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
print(len(LINE))
