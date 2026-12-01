"""project-plan-blueprint: plan in, Gantt + critical path + risk analysis out."""
from __future__ import annotations
from pathlib import Path
from .plan import load_plan, PlanError
from .cpm import compute_cpm
from .montecarlo import simulate
from .risk import failure_points, structural_flags
from . import render, report

__all__ = ["analyze", "load_plan", "PlanError"]


def analyze(plan_path, out_dir="out", iterations: int = 10000, seed: int = 42):
    plan = load_plan(plan_path)
    cpm = compute_cpm(plan)
    mc = simulate(plan, cpm.duration, iterations, seed)
    fps = failure_points(plan, cpm, mc)
    flags = structural_flags(plan, cpm, mc)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    render.gantt(plan, cpm, str(out / "gantt.png"))
    render.network(plan, cpm, str(out / "critical_path.png"))
    render.histogram(mc, str(out / "mc_histogram.png"))
    report.write_all(plan, cpm, mc, fps, flags, out)
    return plan, cpm, mc, fps, flags

# Created by Avash Mohanty, 2026
