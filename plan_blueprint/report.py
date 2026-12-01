"""Assemble results.json + project_plan.md (with Mermaid Gantt and embedded charts)."""
from __future__ import annotations
import json
from pathlib import Path
from .plan import Plan
from .cpm import CPMResult, task_dates
from .montecarlo import MCResult
from .risk import FailurePoint, StructuralFlag


def pct(x: float) -> str:
    return "<1%" if 0 < x < 0.005 else f"{x:.0%}"


def mermaid_gantt(plan: Plan, cpm: CPMResult) -> str:
    lines = ["gantt", "  dateFormat YYYY-MM-DD", "  axisFormat %d %b", f"  title {plan.name}"]
    for phase in dict.fromkeys(t.phase for t in plan.tasks):
        lines.append(f"  section {phase}")
        for t in sorted((x for x in plan.tasks if x.phase == phase), key=lambda x: cpm.es[x.id]):
            s, e = task_dates(plan, cpm, t.id)
            tag = "crit, " if t.id in cpm.critical else ""
            name = t.name.replace(":", " -").replace("#", "")
            if t.duration == 0:
                lines.append(f"  {name} :milestone, {tag}{t.id}, {s}, 0d")
            else:
                lines.append(f"  {name} :{tag}{t.id}, {s}, {e}")
    return "\n".join(lines)


def write_all(plan: Plan, cpm: CPMResult, mc: MCResult, fps: list[FailurePoint],
              flags: list[StructuralFlag], out: Path) -> None:
    tasks = plan.by_id()
    _, end = task_dates(plan, cpm, max(cpm.order, key=lambda i: cpm.ef[i]))
    data = {
        "project": plan.name,
        "planned_working_days": cpm.duration,
        "planned_finish": str(end),
        "critical_path": cpm.path,
        "parallel_critical_tasks": cpm.parallel_critical,
        "monte_carlo": {"iterations": mc.iterations, "seed": mc.seed, "p50": mc.p50, "p80": mc.p80,
                        "p90": mc.p90, "mean": mc.mean, "prob_meet_plan": mc.prob_meet_plan},
        "failure_points": [fp.__dict__ for fp in fps],
        "structural_flags": [f.__dict__ for f in flags],
    }
    (out / "results.json").write_text(json.dumps(data, indent=2), encoding="utf-8")

    L = [f"# Project plan: {plan.name}", "",
         "## Summary", "",
         f"- Deterministic plan: **{cpm.duration:g} working days**, finish **{end}**",
         f"- Monte Carlo ({mc.iterations:,} runs): P50 **{mc.p50:.0f}d**, P80 **{mc.p80:.0f}d**, P90 **{mc.p90:.0f}d**",
         f"- Probability of finishing within the deterministic plan: **{pct(mc.prob_meet_plan)}**",
         f"- Critical path ({len(cpm.critical)} critical tasks): `{' -> '.join(cpm.path)}`"
         + (f" (+{cpm.parallel_critical} parallel critical task(s))" if cpm.parallel_critical else ""), "",
         "## Gantt chart", "", "![Gantt](gantt.png)", "",
         "```mermaid", mermaid_gantt(plan, cpm), "```", "",
         "## Critical path", "", "![Critical path network](critical_path.png)", "",
         "| Task | Name | Owner | Dur (d) | Start | End | Slack |", "|---|---|---|---|---|---|---|"]
    for i in cpm.order:
        t = tasks[i]
        s, e = task_dates(plan, cpm, i)
        mark = "**" if i in cpm.critical else ""
        L.append(f"| {mark}{i}{mark} | {t.name} | {t.owner} | {t.duration:g} | {s} | {e} | {cpm.slack[i]:g} |")
    L += ["", "## Schedule risk (Monte Carlo)", "", "![Finish distribution](mc_histogram.png)", "",
          "## Predicted failure points", "",
          "| Rank | Task | Severity | Likelihood of >10% overrun | Critical in | Expected delay (d) |",
          "|---|---|---|---|---|---|"]
    for k, fp in enumerate(fps, 1):
        L.append(f"| {k} | {fp.task_id} {fp.name} | {fp.severity} | {fp.likelihood:.0%} | {fp.criticality:.0%} | {fp.expected_delay_days:.1f} |")
    for fp in fps:
        L += ["", f"### {fp.task_id}: {fp.name} ({fp.severity})", ""]
        L += [f"- Why: {d}" for d in fp.drivers]
        L += ["- Recommendations:"] + [f"  - {r}" for r in fp.recommendations]
    L += ["", "## Structural warnings", ""]
    if flags:
        for f in flags:
            L += [f"- **{f.kind}**: {f.detail}", f"  - Tasks: {', '.join(f.tasks) if f.tasks else 'n/a'}", f"  - Action: {f.recommendation}"]
    else:
        L.append("- None triggered.")
    L += ["", "## Method and limits", "",
          "- CPM: finish-to-start dependencies, working-day durations, Mon-Fri calendar, no holidays, unlimited resources.",
          "- Monte Carlo: triangular distribution per task from optimistic/most-likely/pessimistic; discrete risks as Bernoulli events. "
          "Missing estimates default to 0.9x / 1.5x of the most-likely duration (an assumption, not data).",
          "- Likelihood and expected delay are only as accurate as your estimates; no historical calibration is applied.",
          "", "Created by Avash Mohanty, 2026"]
    (out / "project_plan.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# Created by Avash Mohanty, 2026
