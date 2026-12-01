"""Failure-point ranking + rule-based recommendations.

Likelihood and exposure come from the Monte Carlo run; structural flags are deterministic rules.
Nothing here is learned from historical data - it is only as good as the estimates you feed in.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from collections import Counter, defaultdict
from .plan import Plan
from .cpm import CPMResult
from .montecarlo import MCResult

RECS = {
    "regulatory": ["Book QA/regulatory reviewers before the task starts and agree a turnaround SLA in writing.",
                   "Submit a draft for early informal review so formal review is a confirmation, not a first read."],
    "vendor": ["Put a dated deliverable and an escalation contact in the vendor contract or SOW.",
               "Start the vendor-facing work early on a parallel track; do not leave it as a late serial dependency."],
    "integration": ["Prove the interface with a thin end-to-end spike before committing the full build.",
                    "Freeze interface contracts early and assign one named integration owner."],
    "testing": ["Shift test-script authoring left and run a dry-run to remove script defects before formal execution.",
                "Reserve defect-fix capacity explicitly; formal execution with zero rework allowance is not a plan."],
    "resource": ["Confirm named people and allocation percentages in writing; add a backup for the critical-path owner.",
                 "Level the workload or stagger the overlapping tasks."],
    "data": ["Run a trial migration/profile on production-like data early and set an acceptance threshold.",
             "Plan at least two rehearsal cycles before the cut-over."],
    "change": ["Start stakeholder engagement and training scheduling well before go-live.",
               "Track readiness (not just attendance) with a go/no-go checklist."],
    "scope": ["Baseline scope with a change-control gate; every addition must name what it displaces.",
              "Split the task into deliverables with their own acceptance criteria."],
    "infra": ["Order environments and access first; they have the longest and least controllable lead times.",
              "Create a fallback environment option."],
    "general": ["Break the task into sub-deliverables with owners and daily visibility.",
                "Add an explicit contingency buffer for this task instead of padding the whole plan."],
}


@dataclass
class FailurePoint:
    task_id: str
    name: str
    owner: str
    category: str
    likelihood: float
    criticality: float
    expected_delay_days: float
    severity: str
    drivers: list[str] = field(default_factory=list)
    recommendations: list[str] = field(default_factory=list)


@dataclass
class StructuralFlag:
    kind: str
    tasks: list[str]
    detail: str
    recommendation: str


def _severity(exposure: float) -> str:
    return "High" if exposure >= 2.0 else "Medium" if exposure >= 0.75 else "Low"


def failure_points(plan: Plan, cpm: CPMResult, mc: MCResult, top_n: int = 8) -> list[FailurePoint]:
    out = []
    for t in plan.tasks:
        crit, lik, mo = mc.criticality[t.id], mc.p_overrun[t.id], mc.mean_overrun[t.id]
        exposure = crit * mo                      # expected project days lost via this task (first-order)
        if exposure < 0.2 or lik < 0.25:
            continue
        drivers = [f"On the longest path in {crit:.0%} of simulations",
                   f"{lik:.0%} chance of running >10% over its {t.duration:g}-day plan",
                   f"Expected overrun {mo:.1f} days"]
        recs = list(RECS.get(t.category, RECS["general"]))
        for r in t.risks:
            drivers.append(f"Named risk: {r.name} ({r.probability:.0%}, +{r.impact_days:g}d)")
            recs.insert(0, f"Mitigate '{r.name}': assign an owner and trigger date; hold ~{r.impact_days * r.probability:.1f}d expected contingency.")
        out.append(FailurePoint(t.id, t.name, t.owner, t.category, lik, crit, exposure, _severity(exposure), drivers, recs[:4]))
    out.sort(key=lambda f: f.expected_delay_days, reverse=True)
    return out[:top_n]


def structural_flags(plan: Plan, cpm: CPMResult, mc: MCResult) -> list[StructuralFlag]:
    flags: list[StructuralFlag] = []
    tasks = plan.by_id()

    merges = [t.id for t in plan.tasks if len(t.depends_on) >= 3]
    if merges:
        flags.append(StructuralFlag("Merge points", merges,
            "Tasks waiting on 3+ predecessors finish only when the latest input lands (merge bias).",
            "Track every feeder task weekly and integrate partial outputs early."))

    by_owner = defaultdict(list)
    for t in plan.tasks:
        if t.owner != "Unassigned" and t.duration > 0:
            by_owner[t.owner].append(t.id)
    clashes = []
    for owner, ids in by_owner.items():
        for a in range(len(ids)):
            for b in range(a + 1, len(ids)):
                x, y = ids[a], ids[b]
                if cpm.es[x] < cpm.ef[y] - 1e-9 and cpm.es[y] < cpm.ef[x] - 1e-9:
                    clashes.append(f"{owner}: {x} || {y}")
    if clashes:
        flags.append(StructuralFlag("Resource overlap", clashes[:6],
            f"{len(clashes)} case(s) where one owner has two tasks scheduled in parallel; the Gantt assumes unlimited capacity.",
            "Level the schedule or confirm real capacity; re-run after levelling."))

    crit_tasks = [tasks[i] for i in cpm.critical if tasks[i].duration > 0]
    if crit_tasks:
        top_owner, n = Counter(t.owner for t in crit_tasks).most_common(1)[0]
        if len(crit_tasks) >= 4 and n / len(crit_tasks) >= 0.6 and top_owner != "Unassigned":
            flags.append(StructuralFlag("Single point of failure", [t.id for t in crit_tasks if t.owner == top_owner],
                f"{top_owner} owns {n} of {len(crit_tasks)} critical tasks.",
                "Name a deputy and cross-train; escalate any slip by this owner on day one."))
        long = [t.id for t in crit_tasks if t.duration > 0.2 * cpm.duration]
        if long:
            flags.append(StructuralFlag("Long critical task", long,
                "A single critical task spans >20% of the project, so slippage is invisible until late.",
                "Split into milestones with weekly evidence of progress."))

    near = [t.id for t in plan.tasks if t.duration > 0 and 0 < cpm.slack[t.id] <= 0.05 * cpm.duration]
    if len(near) >= 0.3 * len(plan.tasks):
        flags.append(StructuralFlag("Near-critical density", near,
            f"{len(near)} tasks have <5% of project duration as slack; a second path can become critical quickly.",
            "Manage near-critical tasks like critical ones; do not rely on the single reported path."))

    meet = "<1%" if mc.prob_meet_plan < 0.005 else format(mc.prob_meet_plan, ".0%")
    if mc.prob_meet_plan < 0.5:
        flags.append(StructuralFlag("Plan date is below P50", [],
            f"Only {meet} of simulations finish within the deterministic plan of {mc.planned:g} working days; "
            f"P80 is {mc.p80:.0f}.",
            f"Commit externally to the P80 date (~{mc.p80:.0f} working days) and hold the difference as explicit contingency."))
    return flags

# Created by Avash Mohanty, 2026
