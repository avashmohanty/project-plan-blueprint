"""Deterministic Critical Path Method (finish-to-start, working-day durations)."""
from __future__ import annotations
import datetime as dt
import math
from dataclasses import dataclass
from .plan import Plan, PlanError

EPS = 1e-9


def topo_order(plan: Plan) -> list[str]:
    """Kahn's algorithm; raises PlanError naming the tasks stuck in a cycle."""
    indeg = {t.id: len(t.depends_on) for t in plan.tasks}
    succ: dict[str, list[str]] = {t.id: [] for t in plan.tasks}
    for t in plan.tasks:
        for d in t.depends_on:
            succ[d].append(t.id)
    ready = [t.id for t in plan.tasks if indeg[t.id] == 0]
    order = []
    while ready:
        n = ready.pop(0)
        order.append(n)
        for s in succ[n]:
            indeg[s] -= 1
            if indeg[s] == 0:
                ready.append(s)
    if len(order) != len(plan.tasks):
        stuck = sorted(set(indeg) - set(order))
        raise PlanError(f"Dependency cycle involving: {', '.join(stuck)}")
    return order


@dataclass
class CPMResult:
    es: dict[str, float]
    ef: dict[str, float]
    ls: dict[str, float]
    lf: dict[str, float]
    slack: dict[str, float]
    critical: set[str]
    path: list[str]          # one ordered critical chain
    parallel_critical: int   # critical tasks NOT on the reported chain
    duration: float
    order: list[str]


def compute_cpm(plan: Plan) -> CPMResult:
    tasks = plan.by_id()
    order = topo_order(plan)
    succ: dict[str, list[str]] = {i: [] for i in tasks}
    for t in plan.tasks:
        for d in t.depends_on:
            succ[d].append(t.id)

    es, ef = {}, {}
    for i in order:
        es[i] = max((ef[d] for d in tasks[i].depends_on), default=0.0)
        ef[i] = es[i] + tasks[i].duration
    duration = max(ef.values(), default=0.0)

    ls, lf = {}, {}
    for i in reversed(order):
        lf[i] = min((ls[s] for s in succ[i]), default=duration)
        ls[i] = lf[i] - tasks[i].duration
    slack = {i: ls[i] - es[i] for i in tasks}
    critical = {i for i in tasks if abs(slack[i]) < EPS}

    # Walk one chain: start at a critical task with ES=0, follow zero-slack successors that start when it ends.
    path: list[str] = []
    cur = next((i for i in order if i in critical and es[i] < EPS), None)
    while cur is not None:
        path.append(cur)
        cur = next((s for s in succ[cur] if s in critical and abs(es[s] - ef[cur]) < EPS), None)
    return CPMResult(es, ef, ls, lf, slack, critical, path, len(critical - set(path)), duration, order)


# ---- calendar helpers (Mon-Fri, no holidays: documented limitation) ----
def workday_date(start: dt.date, n: int) -> dt.date:
    """Date of the n-th working day (0 = first working day on/after start)."""
    d = start
    while d.weekday() >= 5:
        d += dt.timedelta(days=1)
    left = int(n)
    while left > 0:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            left -= 1
    return d


def task_dates(plan: Plan, res: CPMResult, tid: str) -> tuple[dt.date, dt.date]:
    s = workday_date(plan.start, math.floor(res.es[tid] + EPS))
    last = max(math.ceil(res.ef[tid] - EPS) - 1, math.floor(res.es[tid] + EPS))
    return s, workday_date(plan.start, last)

# Created by Avash Mohanty, 2026
