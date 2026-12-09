import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams["font.family"] = "Times New Roman"
rcParams["axes.unicode_minus"] = False
rcParams["mathtext.fontset"] = "stix"

F = np.linspace(0, 120, 1201)


def k_fg(f):
    return np.where(f <= 40, 1.0, np.where(f < 80, (80 - f) / 40, 0.0))


def k_eg(f):
    return np.where(f <= 50, 0.0, np.where(f < 100, (f - 50) / 50, 1.0))


fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.2), constrained_layout=True)

ax = axes[0]
ax.axvspan(50, 80, color="0.85", zorder=0)
ax.plot(F, k_fg(F), color="black", lw=1.4, label=r"$k_{FG}$")
ax.plot(F, k_eg(F), color="black", lw=1.4, ls="--", label=r"$k_{EG}$")
ax.plot([65], [0.375], "o", color="black", ms=4)
ax.annotate(
    "65 Н",
    xy=(65, 0.375),
    xytext=(88, 0.72),
    arrowprops=dict(arrowstyle="-", color="black", lw=0.6),
    fontsize=9,
)
ax.set_xlim(0, 120)
ax.set_ylim(-0.05, 1.18)
ax.set_xlabel("Сила F, Н")
ax.set_ylabel("Коэффициент допуска")
ax.legend(frameon=False, loc="upper right")
ax.set_title("Оба коэффициента в полосе 50-80 Н", fontsize=10)

ax = axes[1]
ax.axvspan(50, 80, color="0.85", zorder=0)
ax.axhline(0, color="0.45", lw=0.6)
for r, ls in ((0.5, ":"), (1.0, "-"), (2.0, "--")):
    label = r"$r=0{,}5$" if r == 0.5 else (r"$r=1$" if r == 1 else r"$r=2$")
    ax.plot(F, k_fg(F) - r * k_eg(F), color="black", lw=1.2, ls=ls, label=label)
ax.set_xlim(0, 120)
ax.set_ylim(-1.25, 1.25)
ax.set_xlabel("Сила F, Н")
ax.set_ylabel(r"$k_{FG}-r\,k_{EG}$")
ax.legend(frameon=False, title=r"$r=k_{EK}/k_{FT}$", fontsize=8, title_fontsize=8, loc="lower left")
ax.set_title(r"Знак мышечной части при $k_{FT}>0$", fontsize=10)

fig.savefig("figures/fig_kforce.pdf")
fig.savefig("figures/fig_kforce.png", dpi=160)
