LINE = "Running late: my cat is sitting on both shoes, staring like she pays rent, and moving her would void the peace treaty."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
