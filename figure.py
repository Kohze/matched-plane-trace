"""Generate the manuscript figure from the recorded benchmark values."""
from pathlib import Path
import json
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

root = Path(__file__).parent
data = json.loads((root / "benchmarks.json").read_text())
c = canvas.Canvas(str(root / "comparison.pdf"), pagesize=(480, 122), invariant=1)
c.setTitle("Matched-plane benchmarks")
c.setAuthor("Robin Gounder and Samuel Schmidt")
navy, teal, gray = "#123D59", "#086A63", "#486072"

def label(x, y, s, size=9, color=navy, bold=False):
    c.setFillColor(HexColor(color))
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawString(x, y, s)

def bar(x, y, width, color):
    c.setFillColor(HexColor(color))
    c.rect(x, y, width, 9, fill=1, stroke=0)

for x in [0, 245]:
    c.setFillColor(HexColor("#F0F6F6"))
    c.roundRect(x, 0, 235, 122, 5, fill=1, stroke=0)
label(10, 104, "A   Revealing the 20-bit switch", 10, bold=True)
label(10, 88, "Accumulated defect by number of matched bits", 8.5, gray)
s = next(a for a in data["switch"] if a["d"] == 20)
for i, k in enumerate([8, 14, 18, 20]):
    y = 67 - 18*i
    v = s["defect"][k]
    label(10, y+1, f"{k} bits")
    bar(50, y, 128*v/1.4, teal)
    label(188, y+1, f"{v:.3f}")
label(255, 104, "B   Weighting the binary square", 10, bold=True)
label(255, 88, "Derivative at precision 2 and correlation 0.8", 8.5, gray)
s = next(a for a in data["square"] if a["t"] == 2)
for i, (key, title) in enumerate([("difference","Finite difference"),("rate","Matched weight"),("naive","Unweighted")]):
    y = 65 - 24*i
    v = s[key]
    label(255, y+1, title, 8.5)
    bar(327, y, 92*v/.18, teal if i < 2 else gray)
    label(430, y+1, f"{v:.5f}")
c.save()