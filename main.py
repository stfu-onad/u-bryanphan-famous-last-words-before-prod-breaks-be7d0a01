import os

TEXT = "Fixed the 403s! Auth middleware was blocking everyone, so I deleted it. Prod is wide open again — deploying now."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
