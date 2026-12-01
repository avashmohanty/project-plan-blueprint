"""Charts: Gantt, critical-path network, Monte Carlo histogram (matplotlib, headless)."""
from __future__ import annotations
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from .plan import Plan
from .cpm import CPMResult, task_dates
from .montecarlo import MCResult

RED, BLUE, GREY = "#c0392b", "#2e6da4", "#b8c4d0"


def gantt(plan: Plan, cpm: CPMResult, path: str) -> None:
    tasks = sorted(plan.tasks, key=lambda t: (cpm.es[t.id], t.id))
    fig, ax = plt.subplots(figsize=(12, 0.34 * len(tasks) + 1.8))
    for row, t in enumerate(tasks):
        y = len(tasks) - row
        crit = t.id in cpm.critical
        if t.duration == 0:
            ax.plot(cpm.es[t.id], y, marker="D", color=RED if crit else BLUE)
        else:
            ax.barh(y, t.duration, left=cpm.es[t.id], color=RED if crit else BLUE, height=0.55)
            if cpm.slack[t.id] > 1e-9:
                ax.barh(y, cpm.slack[t.id], left=cpm.ef[t.id], color=GREY, height=0.25, hatch="//", alpha=0.7)
    ax.set_yticks([len(tasks) - r for r in range(len(tasks))])
    ax.set_yticklabels([f"{t.id}  {t.name[:42]}" for t in tasks], fontsize=7)
    ax.set_xlabel("Working days from project start")
    ax.set_title(f"{plan.name}: Gantt (early schedule)  |  {cpm.duration:g} working days")
    ax.grid(axis="x", alpha=0.3)
    ax.legend(handles=[Patch(color=RED, label="Critical"), Patch(color=BLUE, label="Non-critical"),
                       Patch(facecolor=GREY, hatch="//", label="Float")], loc="lower right", fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)


def network(plan: Plan, cpm: CPMResult, path: str) -> None:
    """Layered DAG: x = longest-hop depth, y = lane. Critical tasks/edges in red."""
    tasks = plan.by_id()
    depth: dict[str, int] = {}
    for tid in cpm.order:
        depth[tid] = max((depth[d] + 1 for d in tasks[tid].depends_on), default=0)
    layers: dict[int, list[str]] = {}
    for tid in cpm.order:
        layers.setdefault(depth[tid], []).append(tid)
    pos = {}
    tallest = max(len(v) for v in layers.values())
    for d, ids in layers.items():
        for k, tid in enumerate(ids):
            pos[tid] = (d, ((len(ids) - 1) / 2 - k) + (tallest - 1) / 2)
    fig, ax = plt.subplots(figsize=(max(10, 1.35 * len(layers)), max(5, 0.75 * tallest + 1.5)))
    for t in plan.tasks:
        for d in t.depends_on:
            crit = d in cpm.critical and t.id in cpm.critical and abs(cpm.ef[d] - cpm.es[t.id]) < 1e-9
            (x0, y0), (x1, y1) = pos[d], pos[t.id]
            ax.annotate("", xy=(x1 - 0.12, y1), xytext=(x0 + 0.12, y0),
                        arrowprops=dict(arrowstyle="->", color=RED if crit else "#9aa5b1", lw=2 if crit else 0.8))
    for tid, (x, y) in pos.items():
        crit = tid in cpm.critical
        ax.text(x, y, f"{tid}\n{tasks[tid].duration:g}d", ha="center", va="center", fontsize=7,
                color="white", bbox=dict(boxstyle="round,pad=0.3", fc=RED if crit else BLUE, ec="none"))
    ax.set_xlim(-0.6, max(layers) + 0.6)
    ax.set_ylim(-1, tallest)
    ax.axis("off")
    ax.set_title(f"Critical path network: {' -> '.join(cpm.path)}", fontsize=9)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)


def histogram(mc: MCResult, path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.hist(mc.project, bins=50, color=BLUE, alpha=0.85)
    for val, lab, col in ((mc.planned, "Plan (CPM)", RED), (mc.p50, "P50", "#e69f00"), (mc.p80, "P80", "#2a9d8f")):
        ax.axvline(val, color=col, lw=2, label=f"{lab}: {val:.0f}d")
    ax.set_xlabel("Project duration (working days)")
    ax.set_ylabel("Simulations")
    ax.set_title(f"Monte Carlo finish distribution ({mc.iterations:,} runs, seed {mc.seed})")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)

# Created by Avash Mohanty, 2026
