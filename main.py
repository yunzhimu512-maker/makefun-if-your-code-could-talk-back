# shipped Friday, still running — longer than your last three managers
# three managers later, still zero downtime
# new name, new deploy, same uptime
from pathlib import Path
s = "You renamed me final_v2_REAL and shipped me Friday. I have been in production longer than your last three managers."
ok = False
for p in (Path("/output/entry.txt"), Path("/output/output.txt")):
    try: p.write_text(s, encoding="utf-8"); ok = True
    except OSError: pass
if not ok: Path("entry.txt").write_text(s, encoding="utf-8"); Path("output.txt").write_text(s, encoding="utf-8")
raise SystemExit(0)
