"""Plan model + YAML loader with strict validation."""
from __future__ import annotations
import datetime as dt
from dataclasses import dataclass, field
from pathlib import Path
import yaml


class PlanError(ValueError):
    """Raised for any invalid plan input (bad schema, missing dep, cycle)."""


@dataclass
class Risk:
    name: str
    probability: float
    impact_days: float
    category: str = "general"


@dataclass
class Task:
    id: str
    name: str
    duration: float                      # most-likely, working days
    owner: str = "Unassigned"
    phase: str = "Plan"
    category: str = "general"
    optimistic: float | None = None
    pessimistic: float | None = None
    depends_on: list[str] = field(default_factory=list)
    risks: list[Risk] = field(default_factory=list)

    def three_point(self, default_low=0.9, default_high=1.5):
        """(optimistic, most-likely, pessimistic). Defaults are an ASSUMPTION, documented in README."""
        lo = self.optimistic if self.optimistic is not None else self.duration * default_low
        hi = self.pessimistic if self.pessimistic is not None else self.duration * default_high
        return lo, self.duration, hi


@dataclass
class Plan:
    name: str
    start: dt.date
    tasks: list[Task]

    def by_id(self) -> dict[str, Task]:
        return {t.id: t for t in self.tasks}


def load_plan(source) -> Plan:
    """Load from a YAML path or an already-parsed dict."""
    if isinstance(source, (str, Path)):
        with open(source, encoding="utf-8") as fh:
            data = yaml.safe_load(fh)
    else:
        data = source
    if not isinstance(data, dict) or "tasks" not in data:
        raise PlanError("Plan must be a mapping with a 'tasks' list.")

    proj = data.get("project", {}) or {}
    start = proj.get("start", dt.date.today())
    if isinstance(start, str):
        start = dt.date.fromisoformat(start)

    tasks, seen = [], set()
    for raw in data["tasks"]:
        for req in ("id", "name", "duration"):
            if req not in raw:
                raise PlanError(f"Task missing required field '{req}': {raw}")
        tid = str(raw["id"])
        if tid in seen:
            raise PlanError(f"Duplicate task id: {tid}")
        seen.add(tid)
        dur = float(raw["duration"])
        if dur < 0:
            raise PlanError(f"{tid}: duration must be >= 0")
        lo, hi = raw.get("optimistic"), raw.get("pessimistic")
        lo = None if lo is None else float(lo)
        hi = None if hi is None else float(hi)
        if (lo is not None and lo > dur) or (hi is not None and hi < dur):
            raise PlanError(f"{tid}: need optimistic <= duration <= pessimistic")
        risks = []
        for r in raw.get("risks", []) or []:
            p = float(r["probability"])
            if not 0 <= p <= 1:
                raise PlanError(f"{tid}: risk probability must be within [0,1]")
            risks.append(Risk(str(r["name"]), p, float(r["impact_days"]), str(r.get("category", raw.get("category", "general")))))
        tasks.append(Task(
            id=tid, name=str(raw["name"]), duration=dur,
            owner=str(raw.get("owner", "Unassigned")), phase=str(raw.get("phase", "Plan")),
            category=str(raw.get("category", "general")), optimistic=lo, pessimistic=hi,
            depends_on=[str(d) for d in (raw.get("depends_on") or [])], risks=risks))

    for t in tasks:
        for d in t.depends_on:
            if d not in seen:
                raise PlanError(f"{t.id} depends on unknown task '{d}'")
            if d == t.id:
                raise PlanError(f"{t.id} depends on itself")
    return Plan(str(proj.get("name", "Untitled project")), start, tasks)

# Created by Avash Mohanty, 2026
