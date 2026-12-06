import os

TEXT = "Did you actually test this, or did you just rename the variable until the error message sounded like a feature?"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
