# project-plan-blueprint

Feed in a task list (YAML). Get back a Gantt chart, the critical path, and a ranked list of predicted failure points with likelihood and recommended actions.

All sample data is **synthetic**. No employer, client or system data is included.

## Problem

- Plans are usually single-date forecasts built from most-likely durations. That is the optimistic case by construction.
- Critical paths are drawn once and then forgotten, even though near-critical paths often become critical.
- Risk registers list risks but do not say which ones can actually move the finish date.

## Approach

```
plan.yaml ──► CPM (forward/backward pass) ──► critical path, slack, dates
          └─► Monte Carlo (10,000 runs)   ──► P50/P80/P90, criticality index per task
                                          └─► failure points = likelihood × criticality × expected overrun
                                          └─► structural rules (merge points, resource overlap, single owner, ...)
                                          └─► rule-based recommendations by risk category
```

- Pure Python (numpy, matplotlib, PyYAML). No LLM, no network. Same input and seed give the same output.
- Failure-point ranking is deterministic, so you can audit every number.

## Quick start

```bash
pip install -e .
python -m plan_blueprint plans/pharma_validation.yaml --out out/pharma
python -m plan_blueprint plans/it_rollout.yaml --out out/rollout
```

Output per run: `project_plan.md` (Gantt, critical path, risk tables, recommendations), `gantt.png`, `critical_path.png`, `mc_histogram.png`, `results.json`.

Input format: see the two files in `plans/`. Minimum per task is `id`, `name`, `duration` (working days). Optional: `owner`, `phase`, `category`, `optimistic`, `pessimistic`, `depends_on`, `risks`.

## Use case 1: Pharma validation program

[Full output](examples/pharma_validation/project_plan.md)

- **Problem:** A GAMP 5 computerized-system validation (24 tasks, QA review gates, deviation handling) is quoted as one finish date.
- **Approach:** Model the program as a dependency network with three-point estimates and named risks (audit findings, protocol rework, OQ deviations).
- **Measured result (synthetic plan, seed 42):**
  - Deterministic plan: **85 working days** (finish 2026-05-29). Critical path hand-verified in a test.
  - Monte Carlo: **P50 105 days, P80 110 days**. Probability of hitting the 85-day plan: **<1%**.
  - Top failure points: OQ execution (81% likelihood of >10% overrun, expected delay 4.7 days), QA protocol review (83%, 2.7 days).
  - Flags raised: merge point at QA review, same-owner parallel tasks (resource overlap), plan date below P50.

## Use case 2: IT rollout

[Full output](examples/it_rollout/project_plan.md)

- **Problem:** A three-wave platform rollout is committed to the date the critical path implies, ignoring that other paths can take over.
- **Approach:** Same engine on a 22-task rollout plan with vendor, security, identity and migration risks.
- **Measured result (synthetic plan, seed 42):**
  - Deterministic plan: **108 working days** (finish 2026-07-29), hand-verified.
  - Monte Carlo: **P50 134 days, P80 141 days**. Probability of hitting plan: **<1%**.
  - Vendor contract is **not** on the deterministic critical path, yet is on the longest path in **71%** of simulations. This is the case the single-path view misses.

## Engine verification

| Check | Result |
|---|---|
| Unit tests (CPM vs hand calculation, cycle/duplicate/unknown-dependency rejection, weekend calendar, Monte Carlo mean vs closed-form triangular mean within 1%, seed reproducibility) | 11 / 11 pass |
| Runtime, 10,000 simulations + 3 charts + report, 22-24 tasks | under 1 second |
| Seeded-failure benchmark (`benchmarks/seeded_failure_recall.py`): 300 random plans, one injected risk in a critical task, is it in the top 3? | tool 100%, baseline "longest tasks" 21.3% |

## What this does not claim

- The recall benchmark is synthetic and the tool sees the injected risk in its input. It shows the ranking responds correctly to known inputs. It does **not** show the tool predicts real-world failures.
- "<1% chance of hitting plan" is largely produced by the default estimate assumption below. Replace the defaults with your own optimistic/pessimistic values before drawing conclusions.
- Missing estimates default to 0.9x (optimistic) and 1.5x (pessimistic) of the most-likely duration. This is an assumption, not data.
- Finish-to-start dependencies only. Mon-Fri calendar, no holidays. Resources are treated as unlimited; overlaps are flagged, not levelled.
- Likelihoods are only as good as the input estimates. No historical calibration.
- No claim is made about time saved versus manual planning. That requires a real baseline.

## Layout

```
plan_blueprint/   plan.py (schema) · cpm.py · montecarlo.py · risk.py · render.py · report.py
plans/            two synthetic example plans
examples/         committed outputs so the charts render on GitHub
tests/            pytest suite
benchmarks/       seeded-failure recall
```

## License

MIT

Created by Avash Mohanty, 2026
