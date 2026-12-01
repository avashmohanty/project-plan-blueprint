import datetime as dt
import numpy as np
import pytest
from plan_blueprint import load_plan, PlanError
from plan_blueprint.cpm import compute_cpm, workday_date
from plan_blueprint.montecarlo import simulate
from plan_blueprint.risk import failure_points, structural_flags

HAND = {  # A(3) -> B(2) -> D(1); A -> C(4) -> D(1). Hand calc: critical A-C-D = 8d, slack(B) = 2.
    "project": {"name": "hand", "start": "2026-01-05"},
    "tasks": [
        {"id": "A", "name": "A", "duration": 3},
        {"id": "B", "name": "B", "duration": 2, "depends_on": ["A"]},
        {"id": "C", "name": "C", "duration": 4, "depends_on": ["A"]},
        {"id": "D", "name": "D", "duration": 1, "depends_on": ["B", "C"]},
    ],
}


def test_cpm_matches_hand_calculation():
    r = compute_cpm(load_plan(HAND))
    assert r.duration == 8
    assert r.path == ["A", "C", "D"]
    assert r.slack["B"] == 2 and r.critical == {"A", "C", "D"}
    assert (r.es["D"], r.ef["D"]) == (7, 8)


def test_cycle_unknown_dep_duplicate_rejected():
    cyc = {"tasks": [{"id": "A", "name": "A", "duration": 1, "depends_on": ["B"]},
                     {"id": "B", "name": "B", "duration": 1, "depends_on": ["A"]}]}
    with pytest.raises(PlanError, match="cycle"):
        compute_cpm(load_plan(cyc))
    with pytest.raises(PlanError, match="unknown"):
        load_plan({"tasks": [{"id": "A", "name": "A", "duration": 1, "depends_on": ["Z"]}]})
    with pytest.raises(PlanError, match="Duplicate"):
        load_plan({"tasks": [{"id": "A", "name": "A", "duration": 1}, {"id": "A", "name": "A", "duration": 1}]})


def test_workday_calendar_skips_weekends():
    fri = dt.date(2026, 1, 9)
    assert workday_date(fri, 1) == dt.date(2026, 1, 12)          # Fri + 1 working day = Mon
    assert workday_date(dt.date(2026, 1, 10), 0) == dt.date(2026, 1, 12)  # Sat start rolls to Mon


def test_montecarlo_single_task_mean_matches_theory():
    plan = load_plan({"tasks": [{"id": "A", "name": "A", "duration": 4, "optimistic": 2, "pessimistic": 10}]})
    mc = simulate(plan, 4, iterations=50000, seed=1)
    assert abs(mc.mean - (2 + 4 + 10) / 3) / ((2 + 4 + 10) / 3) < 0.01   # triangular mean = (a+m+b)/3


def test_montecarlo_deterministic_when_no_uncertainty():
    t = [{"id": "A", "name": "A", "duration": 3, "optimistic": 3, "pessimistic": 3},
         {"id": "B", "name": "B", "duration": 2, "optimistic": 2, "pessimistic": 2, "depends_on": ["A"]}]
    mc = simulate(load_plan({"tasks": t}), 5, iterations=500, seed=1)
    assert mc.p50 == mc.p80 == 5 and mc.prob_meet_plan == 1.0


def test_montecarlo_seed_reproducible_and_ordered():
    plan = load_plan(HAND)
    a, b = simulate(plan, 8, 3000, seed=7), simulate(plan, 8, 3000, seed=7)
    assert np.array_equal(a.project, b.project)
    assert a.p50 <= a.p80 <= a.p90


def test_criticality_tracks_longest_path():
    mc = simulate(load_plan(HAND), 8, 5000, seed=3)
    assert mc.criticality["A"] == 1.0 and mc.criticality["D"] == 1.0
    assert mc.criticality["C"] > mc.criticality["B"]


def test_injected_risk_surfaces_as_failure_point():
    d = {"tasks": [dict(x) for x in HAND["tasks"]]}
    d["tasks"][2]["risks"] = [{"name": "Vendor slips", "probability": 0.8, "impact_days": 8}]
    plan = load_plan(d)
    cpm = compute_cpm(plan)
    fps = failure_points(plan, cpm, simulate(plan, cpm.duration, 5000, seed=2))
    assert fps and fps[0].task_id == "C" and any("Vendor slips" in x for x in fps[0].recommendations)


@pytest.mark.parametrize("path,expected", [("plans/pharma_validation.yaml", 85), ("plans/it_rollout.yaml", 108)])
def test_sample_plans_critical_path_hand_verified(path, expected):
    assert compute_cpm(load_plan(path)).duration == expected


def test_structural_flags_run_on_samples():
    plan = load_plan("plans/pharma_validation.yaml")
    cpm = compute_cpm(plan)
    flags = structural_flags(plan, cpm, simulate(plan, cpm.duration, 2000, seed=1))
    kinds = {f.kind for f in flags}
    assert "Resource overlap" in kinds and "Merge points" in kinds

# Created by Avash Mohanty, 2026
