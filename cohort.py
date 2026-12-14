import sqlite3, csv
from PIL import Image, ImageDraw, ImageFont
rows = sqlite3.connect("shop.db").execute(open("cohort.sql").read()).fetchall()
n = {(c, m): a for c, m, a in rows}
cohorts = sorted({c for c, _ in n})
size = {c: n[c, 0] for c in cohorts}
ret = {(c, m): 100*n.get((c, m), 0)/size[c] for c in cohorts for m in range(13-c)}
with open("retention_table.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cohort", "customers"] + [f"M{m}" for m in range(12)])
    for c in cohorts:
        w.writerow([f"2026-{c:02d}", size[c]] + [round(ret[c, m], 1) if (c, m) in ret else "" for m in range(12)])
def F(s, b=False): return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", s)
im = Image.new("RGB", (1200, 900), "#0f172a"); d = ImageDraw.Draw(im)
d.text((40, 30), "Monthly Cohort Retention, 2026 (%)", font=F(44, True), fill="white")
d.text((40, 95), "Sample data • M0 = first order month", font=F(24), fill="#94a3b8")
d.text((40, 160), "Cohort (size)", font=F(20, True), fill="white")
for m in range(12): d.text((250+m*75, 160), f"M{m}", font=F(20, True), fill="white")
for i, c in enumerate(cohorts):
    y = 200 + i*75
    d.text((40, y+22), f"2026-{c:02d} ({size[c]})", font=F(22), fill="#cbd5e1")
    for m in range(13-c):
        v = ret[c, m]; k = v/100
        col = tuple(int(a+(b-a)*k) for a, b in zip((30, 41, 59), (14, 165, 233)))
        d.rectangle((240+m*75, y, 310+m*75, y+70), fill=col)
        d.text((275+m*75, y+35), f"{v:.0f}", font=F(22), fill="white", anchor="mm")
im.save("cohort_heatmap.png")
for c in cohorts: print(c, size[c], [round(ret[c, m]) for m in range(13-c)])
for m in (1, 2, 3, 6):
    cs = [c for c in cohorts if c+m <= 12]
    print("weighted M", m, round(100*sum(n.get((c, m), 0) for c in cs)/sum(size[c] for c in cs), 1))
