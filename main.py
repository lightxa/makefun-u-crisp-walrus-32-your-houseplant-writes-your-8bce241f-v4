from pathlib import Path

ENTRY = "Needs Improvement: you call me 'the green one,' water me with leftover ice from your glass, and rotate me only for guests; my one new leaf this year is not growth, it is documentation for HR."

out = Path("output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
print(len(ENTRY))
