import argparse
import sys
from . import analyze, PlanError
from .report import pct


def main() -> int:
    ap = argparse.ArgumentParser(prog="plan-blueprint", description="Plan YAML in; Gantt, critical path and risk report out.")
    ap.add_argument("plan", help="path to plan YAML")
    ap.add_argument("--out", default="out", help="output directory (default: out)")
    ap.add_argument("--iterations", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    try:
        _, cpm, mc, fps, _ = analyze(a.plan, a.out, a.iterations, a.seed)
    except PlanError as e:
        print(f"Plan error: {e}", file=sys.stderr)
        return 2
    print(f"Plan {cpm.duration:g}d | P50 {mc.p50:.0f}d | P80 {mc.p80:.0f}d | P(on plan) {pct(mc.prob_meet_plan)} | "
          f"{len(fps)} failure points -> {a.out}/project_plan.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Created by Avash Mohanty, 2026
