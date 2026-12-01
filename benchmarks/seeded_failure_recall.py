"""Synthetic benchmark: does the ranking surface a risk we deliberately inject?

For each trial: generate a random DAG plan, inject one discrete risk (p=0.5, +6d) into a random CRITICAL task,
then check whether that task lands in the tool's top-3 failure points. Baseline = top-3 tasks by planned duration.

LIMITS (read before quoting the number): the plan and the injected risk are synthetic and the tool sees the risk
in its input, so this validates that the ranking logic responds correctly to known inputs. It does NOT show the
tool predicts real-world failures.
"""
import random, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from plan_blueprint.plan import load_plan
from plan_blueprint.cpm import compute_cpm
from plan_blueprint.montecarlo import simulate
from plan_blueprint.risk import failure_points

TRIALS, N_TASKS, ITER, TOPK = 300, 20, 2000, 3
CATS = ["vendor", "regulatory", "testing", "integration", "data", "change", "infra"]


def random_plan(rng):
    tasks = []
    for i in range(N_TASKS):
        deps = rng.sample([f"T{j}" for j in range(i)], k=min(i, rng.choice([0, 1, 1, 2, 3]))) if i else []
        d = rng.randint(3, 15)
        tasks.append({"id": f"T{i}", "name": f"Task {i}", "duration": d, "owner": f"O{rng.randint(1, 6)}",
                      "category": rng.choice(CATS), "depends_on": deps})
    return {"project": {"name": "synthetic", "start": "2026-01-05"}, "tasks": tasks}


def main():
    rng = random.Random(2026)
    hits = base_hits = used = 0
    t0 = time.perf_counter()
    for _ in range(TRIALS):
        raw = random_plan(rng)
        crit = list(compute_cpm(load_plan(raw)).critical)
        target = rng.choice(sorted(crit))
        for t in raw["tasks"]:
            if t["id"] == target:
                t["risks"] = [{"name": "Injected", "probability": 0.5, "impact_days": 6}]
        plan = load_plan(raw)
        cpm = compute_cpm(plan)
        mc = simulate(plan, cpm.duration, ITER, seed=rng.randint(1, 10**6))
        top = [f.task_id for f in failure_points(plan, cpm, mc, top_n=TOPK)]
        base = [t.id for t in sorted(plan.tasks, key=lambda t: -t.duration)[:TOPK]]
        used += 1
        hits += target in top
        base_hits += target in base
    print(f"trials={used} tasks/plan={N_TASKS} iterations={ITER} top-k={TOPK}")
    print(f"recall@{TOPK} tool     : {hits / used:.1%}")
    print(f"recall@{TOPK} baseline : {base_hits / used:.1%}  (top-{TOPK} by planned duration)")
    print(f"runtime: {time.perf_counter() - t0:.1f}s")


if __name__ == "__main__":
    main()

# Created by Avash Mohanty, 2026
