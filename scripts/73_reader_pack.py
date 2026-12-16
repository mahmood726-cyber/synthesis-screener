"""Copy of the judging page worded for outside readers, zipped. Writes <outdir>/records-to-check.{html,zip} (holds abstracts; do not commit).
Usage: python scripts/73_reader_pack.py <outdir>"""
import sys, zipfile
from pathlib import Path

R = Path(__file__).resolve().parents[1]; OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
page = (R / "data/raw/hf_judge/judge_labelled.html").read_text(encoding="utf-8")
for old, new in [("<title>Judge disputed records</title>", "<title>Records to check</title>"),
                 ("<header><b>Disputed records</b>", "<header><b>Records to check</b>"),
                 ("then tell Claude it is saved.", "then attach that file to your reply email."),
                 ('localStorage.getItem("disputed1:name")||"reader"', 'localStorage.getItem("disputed1:name")||""'),
                 ("Your protocol: ", "Review protocol: ")]:
    assert old in page, old
    page = page.replace(old, new)
assert "Claude" not in page and "Disputed" not in page
(OUT / "records-to-check.html").write_text(page, encoding="utf-8")
with zipfile.ZipFile(OUT / "records-to-check.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.write(OUT / "records-to-check.html", "records-to-check.html")
print((OUT / "records-to-check.zip").stat().st_size, "bytes")
