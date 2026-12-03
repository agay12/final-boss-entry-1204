import os
d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
entry = (
    "Carol of Accounting, the Last Boss:\n"
    "'Per my last email.'"
)
assert 1 <= len(entry) <= 60, len(entry)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(len(entry))
