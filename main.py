import os

ENTRY = "Sorry, I worried about the meeting all morning, so my brain marked me present."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
