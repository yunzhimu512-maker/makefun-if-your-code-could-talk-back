# final_v2_REAL, still in production.

import os
TEXT = "You renamed me final_v2_REAL and shipped me Friday. I have been in production longer than your last three managers."
os.makedirs("/output", exist_ok=True)
for p in ["/output/entry.txt", "/output/output.txt"]:
    open(p, "w", encoding="utf-8").write(TEXT)
open("entry.txt", "w", encoding="utf-8").write(TEXT)
open("output.txt", "w", encoding="utf-8").write(TEXT)
print(TEXT)
