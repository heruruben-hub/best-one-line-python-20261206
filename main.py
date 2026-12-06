import os

ENTRY = "print(sum(4*(-1)**k/(2*k+1) for k in range(100000)))"

assert len(ENTRY) <= 500, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
