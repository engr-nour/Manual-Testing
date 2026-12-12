"""Builds test-results-dashboard.png from test-cases/test-cases.csv and defects/defects.csv."""
import csv, os
from collections import Counter, OrderedDict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
tcs = list(csv.DictReader(open(os.path.join(ROOT, "test-cases", "test-cases.csv"), encoding="utf-8-sig")))
defs = [d for d in csv.DictReader(open(os.path.join(ROOT, "defects", "defects.csv"), encoding="utf-8-sig")) if d["Status"] != "Retracted"]

GREEN, RED, ORANGE, BLUE, GREY = "#2e9e5b", "#d64545", "#f0a030", "#4a86c5", "#444444"
passed = sum(1 for t in tcs if t["Status"] == "Pass")
failed = sum(1 for t in tcs if t["Status"] == "Fail")
rate = round(100 * passed / len(tcs))

areas = OrderedDict()
for t in tcs:
    a = areas.setdefault(t["Area"], [0, 0])
    a[0 if t["Status"] == "Pass" else 1] += 1

sev_order = ["High", "Medium", "Low"]
sev_color = {"High": RED, "Medium": ORANGE, "Low": BLUE}
sev = Counter(d["Severity"] for d in defs)
stage = {"Web (SauceDemo)": Counter(), "API (DummyJSON)": Counter()}
for d in defs:
    stage["API (DummyJSON)" if d["Area or user"].startswith("API") else "Web (SauceDemo)"][d["Severity"]] += 1

fig, axes = plt.subplots(2, 2, figsize=(16, 10.5))
fig.suptitle("Test Execution & Defect Dashboard: SauceDemo & DummyJSON", fontsize=22, fontweight="bold", color=GREY, y=0.985)

# 1. Passed vs failed
ax = axes[0][0]
ax.pie([passed, failed], colors=[GREEN, RED], startangle=90, counterclock=False,
       wedgeprops=dict(width=0.38, edgecolor="white", linewidth=3))
ax.text(0, 0.06, f"{rate}%", ha="center", va="center", fontsize=34, fontweight="bold", color=GREY)
ax.text(0, -0.18, "pass rate", ha="center", va="center", fontsize=14, color=GREY)
ax.legend([f"Passed: {passed}", f"Failed: {failed}"], loc="lower center", bbox_to_anchor=(0.5, -0.1), ncol=2, frameon=False, fontsize=14)
ax.set_title(f"{len(tcs)} test cases: passed and failed", fontsize=16, color=GREY, pad=10)

# 2. Results by area
ax = axes[0][1]
names = list(areas.keys())[::-1]
p = [areas[n][0] for n in names]; f = [areas[n][1] for n in names]
ax.barh(names, p, color=GREEN, label="Passed")
ax.barh(names, f, left=p, color=RED, label="Failed")
for i, n in enumerate(names):
    if p[i]: ax.text(p[i] / 2, i, str(p[i]), ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    if f[i]: ax.text(p[i] + f[i] / 2, i, str(f[i]), ha="center", va="center", color="white", fontsize=12, fontweight="bold")
ax.set_title("Results by area", fontsize=16, color=GREY, pad=10)
ax.set_xlabel("Test cases", fontsize=12, color=GREY)
ax.tick_params(labelsize=12)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, frameon=False, fontsize=12)
for s in ("top", "right"): ax.spines[s].set_visible(False)

# 3. Defects by severity
ax = axes[1][0]
vals = [sev[s] for s in sev_order]
bars = ax.bar(sev_order, vals, color=[sev_color[s] for s in sev_order], width=0.55)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.15, str(v), ha="center", va="bottom", fontsize=18, fontweight="bold", color=GREY)
ax.set_ylim(0, max(vals) + 2)
ax.set_title(f"{sum(vals)} defects by severity", fontsize=16, color=GREY, pad=10)
ax.set_ylabel("Defects", fontsize=12, color=GREY)
ax.tick_params(labelsize=14)
for s in ("top", "right"): ax.spines[s].set_visible(False)

# 4. Defects by stage and severity
ax = axes[1][1]
stages = list(stage.keys())
bottom = [0, 0]
for s in sev_order:
    v = [stage[l][s] for l in stages]
    ax.bar(stages, v, bottom=bottom, color=sev_color[s], width=0.55, label=s)
    for i, x in enumerate(v):
        if x: ax.text(i, bottom[i] + x / 2, str(x), ha="center", va="center", color="white", fontsize=14, fontweight="bold")
    bottom = [bottom[i] + v[i] for i in range(2)]
for i, tot in enumerate(bottom):
    ax.text(i, tot + 0.3, f"{tot} defects", ha="center", va="bottom", fontsize=14, fontweight="bold", color=GREY)
ax.set_ylim(0, max(bottom) + 3)
ax.set_title("Defects by stage and severity", fontsize=16, color=GREY, pad=10)
ax.set_ylabel("Defects", fontsize=12, color=GREY)
ax.tick_params(labelsize=13)
ax.legend(loc="upper right", frameon=False, fontsize=12)
for s in ("top", "right"): ax.spines[s].set_visible(False)

fig.text(0.5, 0.012, f"{len(tcs)} test cases | {len(defs)} defects | Chrome, Firefox, Edge | Windows 11 Pro", ha="center", fontsize=12, color=GREY)
fig.tight_layout(rect=[0, 0.03, 1, 0.955], h_pad=3, w_pad=3)
out = os.path.join(HERE, "test-results-dashboard.png")
fig.savefig(out, dpi=110, facecolor="white")
print("saved", out)
