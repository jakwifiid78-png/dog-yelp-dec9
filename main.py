import os

# One-line Yelp review, from the dog.
ENTRY = "★★★★☆ Human runs a 5-star belly-rub spa but enforces a strict no-squirrel-chasing policy, serves the same kibble daily, and panics when I roll in something dead."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
