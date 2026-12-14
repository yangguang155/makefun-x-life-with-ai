import os

ENTRY = "My AI assistant remembers everything except why I opened the fridge, which is exactly the help I needed."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
