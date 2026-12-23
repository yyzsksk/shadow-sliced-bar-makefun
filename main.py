import os

PROMPT = "{subject} off-center at eye level, low sun from left, long shadow on bare ground sliced by one dark bar"
DETAIL = "shadow sliced by one dark bar"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PROMPT + "\n" + DETAIL)
