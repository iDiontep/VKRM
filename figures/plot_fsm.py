import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib import rcParams

rcParams["font.family"] = "Times New Roman"

fig, ax = plt.subplots(figsize=(7.8, 5.2))
ax.set_xlim(0, 16)
ax.set_ylim(0, 10)
ax.axis("off")

# x, y, w, h, label
nodes = {
    0: (0.3, 7.6, 2.6, 1.15, "0\nWAIT_FOR_EXTEND"),
    1: (3.4, 7.6, 2.6, 1.15, "1\nEXTEND_WAIT"),
    2: (6.5, 7.6, 2.6, 1.15, "2\nHEEL_LOAD"),
    3: (9.6, 7.6, 2.6, 1.15, "3\nWAIT_FOR_T1"),
    4: (12.7, 7.6, 2.8, 1.15, "4\nWAIT_FOR_PEAK"),
    5: (12.7, 5.2, 2.8, 1.15, "5\nWAIT_FOR_T2"),
    6: (0.3, 2.4, 3.0, 1.15, "6\nSETUP_TERMINAL"),
    7: (0.3, 0.5, 3.0, 1.15, "7\nSETUP_SWING"),
    8: (4.6, 2.4, 2.6, 1.15, "8\nMIN_SWING_TIME"),
    9: (7.6, 2.4, 2.7, 1.15, "9\nSWING_TERMINAL"),
    10: (10.7, 2.4, 2.6, 1.15, "10\nWEIGHTED_FLEX"),
    11: (13.6, 0.5, 2.2, 1.15, "11\nSWING_FLEXION"),
}

def box(n):
    x, y, w, h, text = nodes[n]
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        linewidth=0.8, edgecolor="black", facecolor="white",
    ))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=7.5)

for n in nodes:
    box(n)

def side(n, which):
    x, y, w, h, _ = nodes[n]
    if which == "right":
        return x + w, y + h / 2
    if which == "left":
        return x, y + h / 2
    if which == "bottom":
        return x + w / 2, y
    if which == "top":
        return x + w / 2, y + h
    return x + w / 2, y + h / 2

def link(a, sa, b, sb, rad=0.0):
    ax.add_patch(FancyArrowPatch(
        side(a, sa), side(b, sb),
        arrowstyle="-|>", mutation_scale=8,
        linewidth=0.7, color="black",
        connectionstyle=f"arc3,rad={rad}",
    ))

link(0, "right", 1, "left")
link(1, "right", 2, "left")
link(2, "right", 3, "left")
link(3, "right", 4, "left")
link(4, "bottom", 5, "top")
link(5, "left", 6, "top", rad=0.08)
link(6, "bottom", 7, "top")
link(5, "bottom", 8, "top", rad=0.0)
link(8, "right", 9, "left")
link(9, "right", 10, "left")
link(10, "bottom", 11, "top", rad=0.15)

ax.text(0.3, 9.2, "Общая часть, состояния 0-5", fontsize=9)
ax.text(0.3, 3.8, "Setup Mode", fontsize=9)
ax.text(7.6, 4.15, "Regular Mode", fontsize=9)

fig.savefig("figures/fig_fsm.pdf", bbox_inches="tight")
fig.savefig("figures/fig_fsm.png", dpi=160, bbox_inches="tight")
