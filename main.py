import os


text = "fix(checkout): revert 4:58 deploy, payments back; Friday resumes"
assert 1 <= len(text) <= 100

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
    output.write(text)
