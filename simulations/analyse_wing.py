"""Post-process the XFLR5 exports for the NACA 2412 airfoil and wing, and draw the plots.

Run from the simulations/ folder:  python analyse_wing.py
Needs numpy and matplotlib. Reads the .txt files XFLR5 exported; writes plots to images/.
"""
import glob, os, re, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "images")
os.makedirs(OUT, exist_ok=True)

# ---------- palette (validated) ----------
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
SEQ = ["#84b9f3", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]   # one hue, light -> dark
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "axes.titlecolor": INK,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "lines.linewidth": 2, "legend.frameon": False, "legend.labelcolor": INK2,
    "figure.dpi": 150, "savefig.facecolor": "white",
})

# ---------- readers ----------
NUM = re.compile(r"^\s*-?\d+\.\d+\s+-?\d")

def foil_polar(path):
    rows = [l.split()[:7] for l in open(path) if NUM.match(l)]
    a = np.array(rows, float)
    return dict(alpha=a[:, 0], cl=a[:, 1], cd=a[:, 2], cdp=a[:, 3], cm=a[:, 4], xtr_top=a[:, 5], xtr_bot=a[:, 6])

def plane_polar(path):
    rows = [l.split() for l in open(path) if NUM.match(l) and len(l.split()) >= 13]
    a = np.array(rows, float)
    return dict(alpha=a[:, 0], CL=a[:, 2], CDi=a[:, 3], CDv=a[:, 4], CD=a[:, 5], Cm=a[:, 8])

def oppoint(path, surface="Main Wing"):
    L = open(path).read().split("\n")
    i = [k for k, l in enumerate(L) if l.strip() == surface][0]
    rows = []
    for l in L[i + 2:]:
        p = l.split()
        if len(p) < 12:
            break
        rows.append([float(x) for x in p])
    a = np.array(rows)
    return dict(y=a[:, 0], chord=a[:, 1], ai=a[:, 2], cl=a[:, 3])

foils = {}
for f in glob.glob(os.path.join(HERE, "polars", "*_T1_*.txt")):
    name = os.path.basename(f).split("_T1_")[0]
    Re = float(re.search(r"Re(\d+\.\d+)", f).group(1)) * 1e6
    foils.setdefault(name, {})[Re] = foil_polar(f)
n2412 = foils["NACA 2412"]

wing = plane_polar(os.path.join(HERE, "wing-only_polar_T1_12ms.txt"))

# ---------- geometry (from the XFLR5 model) ----------
S, b, AR = 0.503, 1.96, 7.631
y = np.linspace(0, 0.98, 20001)
c = np.where(y < 0.04, 0.300, 0.300 - 0.090 * (y - 0.04) / 0.94)
xle = np.where(y < 0.04, 0.0, 0.027 * (y - 0.04) / 0.94)
area_half = np.trapezoid(c, y)
MAC = np.trapezoid(c * c, y) / area_half
XLE_MAC = np.trapezoid(c * xle, y) / area_half
RIB7 = 0.040 + 6 * 0.072            # flap / aileron break (rib 7)

def fit(x, yv, lo, hi):
    m = (x >= lo) & (x <= hi)
    return np.polyfit(x[m], yv[m], 1)

res = {}
# ---------- airfoil summary ----------
print("NACA 2412 airfoil (XFoil inside XFLR5, Ncrit 9):")
print(" Re       Clmax  a@Clmax  Cd_min   (L/D)max  a@L/Dmax  a0     slope/deg  Cm(a=0)")
air_rows = []
for Re in sorted(n2412):
    p = n2412[Re]
    i = np.argmax(p["cl"]); ld = p["cl"] / p["cd"]; j = np.argmax(ld)
    s = fit(p["alpha"], p["cl"], -2, 4)
    row = (Re, p["cl"][i], p["alpha"][i], p["cd"].min(), ld[j], p["alpha"][j], -s[1] / s[0], s[0], np.interp(0, p["alpha"], p["cm"]))
    air_rows.append(row)
    print(" %-8.0f %.3f  %5.1f    %.5f  %6.1f    %5.1f    %5.2f  %.4f    %.4f" % row)

clmax_Re = np.array([[r[0], r[1]] for r in air_rows])

# ---------- wing summary ----------
s = fit(wing["alpha"], wing["CL"], -3, 5)
ldw = wing["CL"] / wing["CD"]; j = np.argmax(ldw)
e = wing["CL"] ** 2 / (np.pi * AR * wing["CDi"])
res["wing"] = dict(CLa=s[0], a0=-s[1] / s[0], CL0=np.interp(0, wing["alpha"], wing["CL"]),
                   a_last=wing["alpha"][-1], CL_last=wing["CL"][-1], LD=ldw[j], a_LD=wing["alpha"][j],
                   CL_LD=wing["CL"][j], e=np.median(e[(wing["alpha"] >= 2) & (wing["alpha"] <= 10)]))
print("\nWing only (VLM2 + viscous, 12 m/s):", {k: round(float(v), 4) for k, v in res["wing"].items()})

# ---------- span loading ----------
op_hi = oppoint(glob.glob(os.path.join(HERE, "wing-only_oppoint_alpha13.5*.txt"))[0])
op_lo = oppoint(glob.glob(os.path.join(HERE, "wing-only_oppoint_alpha4.5*.txt"))[0])
def local_clmax(chord, V=12.0, nu=1.5e-5):
    return np.interp(V * chord / nu, clmax_Re[:, 0], clmax_Re[:, 1])
m = op_hi["y"] > 0
marg = local_clmax(op_hi["chord"][m]) - op_hi["cl"][m]
k = np.argmin(marg)
res["span"] = dict(y_first=op_hi["y"][m][k], margin_aileron=marg[op_hi["y"][m] > RIB7].min(), margin_root=marg[0])
print("\nSpan loading at wing alpha 13.5:", {kk: round(float(v), 3) for kk, v in res["span"].items()})

# =====================================================================
# Figure 1: airfoil polars (small multiples, one hue light->dark = Re)
REs = [100e3, 160e3, 200e3, 300e3, 500e3]
fig, ax = plt.subplots(2, 2, figsize=(10, 7.4))
for Re, col in zip(REs, SEQ):
    p = n2412[Re]; mm = p["alpha"] <= 16
    lab = "Re %dk" % (Re / 1e3)
    ax[0, 0].plot(p["alpha"][mm], p["cl"][mm], color=col, label=lab)
    sel = mm & (p["cd"] <= 0.05)
    ax[0, 1].plot(p["cd"][sel], p["cl"][sel], color=col, label=lab)
    ax[1, 0].plot(p["alpha"][mm], (p["cl"] / p["cd"])[mm], color=col, label=lab)
    ax[1, 1].plot(p["alpha"][mm], p["cm"][mm], color=col, label=lab)
ax[0, 0].set(title="Lift vs angle of attack", xlabel="angle of attack α (°)", ylabel="lift coefficient Cl")
ax[0, 1].set(title="Drag polar", xlabel="drag coefficient Cd", ylabel="lift coefficient Cl", xlim=(0, 0.05))
ax[1, 0].set(title="Lift-to-drag ratio", xlabel="angle of attack α (°)", ylabel="Cl / Cd")
ax[1, 1].set(title="Pitching moment about ¼ chord", xlabel="angle of attack α (°)", ylabel="moment coefficient Cm")
for a_ in ax.flat:
    a_.axhline(0, color=AXIS, lw=1, zorder=0)
ax[0, 0].legend(loc="lower right", title="Reynolds number", title_fontsize=9)
fig.suptitle("NACA 2412 airfoil polars (XFLR5 / XFoil, Ncrit 9, free transition)", x=0.01, ha="left", fontweight="bold", color=INK)
fig.text(0.01, 0.005, "Re 100k–500k covers this wing between roughly 6 and 25 m/s. Points past the stall (above ~14–16°) are not shown.", color=INK2, fontsize=8.5)
fig.tight_layout(rect=(0, 0.02, 1, 0.97))
fig.savefig(os.path.join(OUT, "airfoil-polars.png")); plt.close(fig)

# Figure 2: wing lift and drag (wing on its own)
fig, ax = plt.subplots(1, 2, figsize=(10, 4.2))
ax[0].plot(wing["alpha"], wing["CL"], color=BLUE)
ax[0].axhline(0, color=AXIS, lw=1, zorder=0)
w = res["wing"]
ax[0].plot([w["a_last"]], [w["CL_last"]], "o", ms=8, color=BLUE, mec="white", mew=2)
ax[0].annotate("first section reaches its\nmaximum lift: CL ≈ %.2f at %.1f°" % (w["CL_last"], w["a_last"]),
               (w["a_last"], w["CL_last"]), xytext=(0.3, 1.12), color=INK, fontsize=9,
               arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
ax[0].annotate("zero lift at %.1f°" % w["a0"], (w["a0"], 0), xytext=(-5.5, 0.45), color=INK, fontsize=9,
               arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
ax[0].set(title="Wing lift curve", xlabel="wing angle of attack α (°)", ylabel="wing lift coefficient CL")
ax[1].plot(wing["CD"], wing["CL"], color=BLUE, label="total drag")
ax[1].plot(wing["CDi"], wing["CL"], color=ORANGE, label="induced drag (from making lift)")
ax[1].plot(wing["CDv"], wing["CL"], color=AQUA, label="profile drag (skin friction + pressure)")
ax[1].plot([wing["CD"][np.argmax(ldw)]], [w["CL_LD"]], "o", ms=8, color=BLUE, mec="white", mew=2)
ax[1].annotate("best L/D ≈ %.0f at CL %.2f" % (w["LD"], w["CL_LD"]), (wing["CD"][np.argmax(ldw)], w["CL_LD"]),
               xytext=(0.045, 0.25), color=INK, fontsize=9, arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
ax[1].set(title="Wing drag polar", xlabel="drag coefficient", ylabel="wing lift coefficient CL", xlim=(0, 0.08))
ax[1].legend(loc="lower right", fontsize=8.5)
fig.suptitle("NACA 2412 wing on its own: XFLR5 VLM2 with viscous drag, 12 m/s", x=0.01, ha="left", fontweight="bold", color=INK)
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig(os.path.join(OUT, "wing-lift-drag.png")); plt.close(fig)

# Figure 3: span loading and stall onset
fig, ax = plt.subplots(figsize=(10, 4.4))
ax.axvspan(0.040, RIB7, color="#f3f3f3", zorder=0); ax.axvspan(RIB7, 0.98, color="#e9e9e9", zorder=0)
ax.text((0.04 + RIB7) / 2, 0.08, "flap", ha="center", color=INK2, fontsize=9)
ax.text((RIB7 + 0.98) / 2, 0.08, "aileron", ha="center", color=INK2, fontsize=9)
mh, ml = op_hi["y"] > 0, op_lo["y"] > 0
ax.plot(op_hi["y"][mh], local_clmax(op_hi["chord"][mh]), color=INK2, lw=1.5, ls=(0, (4, 3)), label="airfoil's maximum Cl at the local Re")
ax.plot(op_hi["y"][mh], op_hi["cl"][mh], color=BLUE, label="wing at α = 13.5° (near stall)")
ax.plot(op_lo["y"][ml], op_lo["cl"][ml], color=ORANGE, label="wing at α = 4.5° (cruise)")
yf = res["span"]["y_first"]
ax.plot([yf], [np.interp(yf, op_hi["y"][mh], op_hi["cl"][mh])], "o", ms=8, color=BLUE, mec="white", mew=2)
ax.annotate("reaches max lift first: %.0f mm from the centreline" % (yf * 1000), (yf, 1.313), xytext=(0.10, 0.93),
            color=INK, fontsize=9, arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
ax.set(xlim=(0, 1.0), ylim=(0, 1.5), xlabel="distance from the centreline (m)", ylabel="local lift coefficient Cl",
       title="Where the wing stalls first (half-span, 12 m/s)")
ax.legend(loc="lower left", fontsize=8.5, bbox_to_anchor=(0.0, 0.12))
fig.tight_layout(); fig.savefig(os.path.join(OUT, "span-loading.png")); plt.close(fig)

import json
json.dump({k: {kk: float(vv) for kk, vv in v.items()} for k, v in res.items()}, open(os.path.join(HERE, "results-summary.json"), "w"), indent=1)
print("\nplots written to", OUT)
