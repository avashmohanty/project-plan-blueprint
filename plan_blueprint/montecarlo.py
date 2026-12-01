"""Monte Carlo schedule-risk simulation (triangular durations + discrete risk events)."""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from .plan import Plan
from .cpm import topo_order

OVERRUN_THRESHOLD = 1.10   # a task "overruns" when simulated duration > 110% of plan


@dataclass
class MCResult:
    iterations: int
    seed: int
    project: np.ndarray                 # simulated project durations (working days)
    planned: float                      # deterministic CPM duration
    p50: float
    p80: float
    p90: float
    mean: float
    prob_meet_plan: float
    criticality: dict[str, float]       # share of runs the task sits on the longest path
    p_overrun: dict[str, float]         # P(duration > 110% of plan), incl. risk events
    mean_overrun: dict[str, float]      # E[max(0, duration - plan)] in days
    sensitivity: dict[str, float]       # corr(task duration, project duration)


def simulate(plan: Plan, planned: float, iterations: int = 10000, seed: int = 42) -> MCResult:
    rng = np.random.default_rng(seed)
    order = topo_order(plan)
    tasks = plan.by_id()
    idx = {tid: k for k, tid in enumerate(order)}
    n = len(order)

    dur = np.zeros((iterations, n))
    for tid in order:
        t = tasks[tid]
        lo, ml, hi = t.three_point()
        col = idx[tid]
        if hi - lo < 1e-12:
            dur[:, col] = ml
        else:
            dur[:, col] = rng.triangular(lo, ml, hi, size=iterations)
        for r in t.risks:
            dur[:, col] += (rng.random(iterations) < r.probability) * r.impact_days

    finish = np.zeros((iterations, n))
    best_pred = np.full((iterations, n), -1, dtype=int)
    for tid in order:
        i = idx[tid]
        preds = [idx[d] for d in tasks[tid].depends_on]
        if preds:
            stack = finish[:, preds]
            arg = stack.argmax(axis=1)
            finish[:, i] = stack.max(axis=1) + dur[:, i]
            best_pred[:, i] = np.array(preds)[arg]
        else:
            finish[:, i] = dur[:, i]

    sinks = [idx[tid] for tid in order if not any(tid in tasks[o].depends_on for o in order)]
    sink_stack = finish[:, sinks]
    project = sink_stack.max(axis=1)
    end_node = np.array(sinks)[sink_stack.argmax(axis=1)]

    counts = np.zeros(n)
    for it in range(iterations):
        node = end_node[it]
        while node != -1:
            counts[node] += 1
            node = best_pred[it, node]

    planned_dur = np.array([tasks[tid].duration for tid in order])
    over = np.maximum(0.0, dur - planned_dur)
    crit = {tid: counts[idx[tid]] / iterations for tid in order}
    p_over = {tid: float((dur[:, idx[tid]] > planned_dur[idx[tid]] * OVERRUN_THRESHOLD + 1e-9).mean()) for tid in order}
    m_over = {tid: float(over[:, idx[tid]].mean()) for tid in order}
    sens = {}
    for tid in order:
        col = dur[:, idx[tid]]
        sens[tid] = 0.0 if col.std() < 1e-12 or project.std() < 1e-12 else float(np.corrcoef(col, project)[0, 1])

    return MCResult(iterations, seed, project, planned,
                    float(np.percentile(project, 50)), float(np.percentile(project, 80)),
                    float(np.percentile(project, 90)), float(project.mean()),
                    float((project <= planned + 1e-9).mean()), crit, p_over, m_over, sens)

# Created by Avash Mohanty, 2026
