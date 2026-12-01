# Project plan: Pharma CSV - Cloud eQMS Validation (synthetic)

## Summary

- Deterministic plan: **85 working days**, finish **2026-05-29**
- Monte Carlo (10,000 runs): P50 **105d**, P80 **110d**, P90 **113d**
- Probability of finishing within the deterministic plan: **0%**
- Critical path (14 critical tasks): `P1 -> P2 -> P4 -> P5 -> P9 -> P11 -> P12 -> P13 -> P16 -> P17 -> P21 -> P22 -> P23 -> P24`

## Gantt chart

![Gantt](gantt.png)

```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  title Pharma CSV - Cloud eQMS Validation (synthetic)
  section Planning
  Kick-off and Validation Plan :crit, P1, 2026-02-02, 2026-02-06
  User Requirements Spec (URS) :crit, P2, 2026-02-09, 2026-02-18
  Supplier audit (vendor QMS) :P3, 2026-02-09, 2026-02-20
  GxP risk assessment (GAMP 5) :crit, P4, 2026-02-19, 2026-02-25
  section Build
  Provision VAL and PROD environments :P6, 2026-02-09, 2026-02-17
  Data migration plan and mapping :P14, 2026-02-19, 2026-02-26
  Configuration specification :crit, P5, 2026-02-26, 2026-03-11
  System configuration build :P7, 2026-03-12, 2026-04-01
  Migration trial and verification :P15, 2026-04-02, 2026-04-13
  section Verify
  PQ protocol and scripts authoring :P10, 2026-02-26, 2026-03-09
  IQ protocol authoring :P8, 2026-03-12, 2026-03-18
  OQ protocol and scripts authoring :crit, P9, 2026-03-12, 2026-03-27
  QA review and approval of protocols :crit, P11, 2026-03-30, 2026-04-06
  IQ execution :crit, P12, 2026-04-07, 2026-04-09
  OQ execution :crit, P13, 2026-04-10, 2026-04-23
  Deviation and CAPA resolution :crit, P16, 2026-04-24, 2026-05-01
  PQ execution (UAT) :crit, P17, 2026-05-04, 2026-05-13
  Traceability matrix :crit, P21, 2026-05-14, 2026-05-19
  section Transition
  SOP drafting :P18, 2026-02-26, 2026-03-11
  SOP review and approval :P19, 2026-03-12, 2026-03-18
  User training :P20, 2026-04-02, 2026-04-09
  section Release
  Validation Summary Report (VSR) :crit, P22, 2026-05-20, 2026-05-26
  QA approval and release decision :crit, P23, 2026-05-27, 2026-05-29
  Go-live :milestone, crit, P24, 2026-06-01, 0d
```

## Critical path

![Critical path network](critical_path.png)

| Task | Name | Owner | Dur (d) | Start | End | Slack |
|---|---|---|---|---|---|---|
| **P1** | Kick-off and Validation Plan | Validation Lead | 5 | 2026-02-02 | 2026-02-06 | 0 |
| **P2** | User Requirements Spec (URS) | Business Analyst | 8 | 2026-02-09 | 2026-02-18 | 0 |
| P3 | Supplier audit (vendor QMS) | Quality Auditor | 10 | 2026-02-09 | 2026-02-20 | 62 |
| P6 | Provision VAL and PROD environments | IT Infrastructure | 7 | 2026-02-09 | 2026-02-17 | 19 |
| **P4** | GxP risk assessment (GAMP 5) | Validation Lead | 5 | 2026-02-19 | 2026-02-25 | 0 |
| P14 | Data migration plan and mapping | Data Lead | 6 | 2026-02-19 | 2026-02-26 | 38 |
| **P5** | Configuration specification | System Admin | 10 | 2026-02-26 | 2026-03-11 | 0 |
| P10 | PQ protocol and scripts authoring | Validation Eng B | 8 | 2026-02-26 | 2026-03-09 | 14 |
| P18 | SOP drafting | QA Documentation | 10 | 2026-02-26 | 2026-03-11 | 38 |
| P7 | System configuration build | System Admin | 15 | 2026-03-12 | 2026-04-01 | 3 |
| P8 | IQ protocol authoring | Validation Eng A | 5 | 2026-03-12 | 2026-03-18 | 7 |
| **P9** | OQ protocol and scripts authoring | Validation Eng A | 12 | 2026-03-12 | 2026-03-27 | 0 |
| P19 | SOP review and approval | QA Reviewer | 5 | 2026-03-12 | 2026-03-18 | 38 |
| P15 | Migration trial and verification | Data Lead | 8 | 2026-04-02 | 2026-04-13 | 14 |
| **P11** | QA review and approval of protocols | QA Reviewer | 6 | 2026-03-30 | 2026-04-06 | 0 |
| P20 | User training | Training Lead | 6 | 2026-04-02 | 2026-04-09 | 28 |
| **P12** | IQ execution | Validation Eng A | 3 | 2026-04-07 | 2026-04-09 | 0 |
| **P13** | OQ execution | Validation Eng A | 10 | 2026-04-10 | 2026-04-23 | 0 |
| **P16** | Deviation and CAPA resolution | QA Reviewer | 6 | 2026-04-24 | 2026-05-01 | 0 |
| **P17** | PQ execution (UAT) | Business SME Lead | 8 | 2026-05-04 | 2026-05-13 | 0 |
| **P21** | Traceability matrix | Validation Lead | 4 | 2026-05-14 | 2026-05-19 | 0 |
| **P22** | Validation Summary Report (VSR) | Validation Lead | 5 | 2026-05-20 | 2026-05-26 | 0 |
| **P23** | QA approval and release decision | QA Head | 3 | 2026-05-27 | 2026-05-29 | 0 |
| **P24** | Go-live | Validation Lead | 0 | 2026-06-01 | 2026-06-01 | 0 |

## Schedule risk (Monte Carlo)

![Finish distribution](mc_histogram.png)

## Predicted failure points

| Rank | Task | Severity | Likelihood of >10% overrun | Critical in | Expected delay (d) |
|---|---|---|---|---|---|
| 1 | P13 OQ execution | High | 81% | 100% | 4.7 |
| 2 | P11 QA review and approval of protocols | High | 83% | 77% | 2.7 |
| 3 | P17 PQ execution (UAT) | Medium | 64% | 100% | 1.7 |
| 4 | P2 User Requirements Spec (URS) | Medium | 56% | 100% | 1.5 |
| 5 | P16 Deviation and CAPA resolution | Medium | 60% | 100% | 1.5 |
| 6 | P5 Configuration specification | Medium | 52% | 100% | 1.5 |
| 7 | P23 QA approval and release decision | Medium | 73% | 100% | 1.4 |
| 8 | P9 OQ protocol and scripts authoring | Medium | 47% | 77% | 1.2 |

### P13: OQ execution (High)

- Why: On the longest path in 100% of simulations
- Why: 81% chance of running >10% over its 10-day plan
- Why: Expected overrun 4.7 days
- Why: Named risk: Critical deviation raised during OQ (40%, +6d)
- Recommendations:
  - Mitigate 'Critical deviation raised during OQ': assign an owner and trigger date; hold ~2.4d expected contingency.
  - Shift test-script authoring left and run a dry-run to remove script defects before formal execution.
  - Reserve defect-fix capacity explicitly; formal execution with zero rework allowance is not a plan.

### P11: QA review and approval of protocols (High)

- Why: On the longest path in 77% of simulations
- Why: 83% chance of running >10% over its 6-day plan
- Why: Expected overrun 3.5 days
- Why: Named risk: Protocol rework cycle after QA comments (45%, +4d)
- Recommendations:
  - Mitigate 'Protocol rework cycle after QA comments': assign an owner and trigger date; hold ~1.8d expected contingency.
  - Book QA/regulatory reviewers before the task starts and agree a turnaround SLA in writing.
  - Submit a draft for early informal review so formal review is a confirmation, not a first read.

### P17: PQ execution (UAT) (Medium)

- Why: On the longest path in 100% of simulations
- Why: 64% chance of running >10% over its 8-day plan
- Why: Expected overrun 1.7 days
- Recommendations:
  - Shift test-script authoring left and run a dry-run to remove script defects before formal execution.
  - Reserve defect-fix capacity explicitly; formal execution with zero rework allowance is not a plan.

### P2: User Requirements Spec (URS) (Medium)

- Why: On the longest path in 100% of simulations
- Why: 56% chance of running >10% over its 8-day plan
- Why: Expected overrun 1.5 days
- Recommendations:
  - Baseline scope with a change-control gate; every addition must name what it displaces.
  - Split the task into deliverables with their own acceptance criteria.

### P16: Deviation and CAPA resolution (Medium)

- Why: On the longest path in 100% of simulations
- Why: 60% chance of running >10% over its 6-day plan
- Why: Expected overrun 1.5 days
- Recommendations:
  - Book QA/regulatory reviewers before the task starts and agree a turnaround SLA in writing.
  - Submit a draft for early informal review so formal review is a confirmation, not a first read.

### P5: Configuration specification (Medium)

- Why: On the longest path in 100% of simulations
- Why: 52% chance of running >10% over its 10-day plan
- Why: Expected overrun 1.5 days
- Recommendations:
  - Prove the interface with a thin end-to-end spike before committing the full build.
  - Freeze interface contracts early and assign one named integration owner.

### P23: QA approval and release decision (Medium)

- Why: On the longest path in 100% of simulations
- Why: 73% chance of running >10% over its 3-day plan
- Why: Expected overrun 1.4 days
- Recommendations:
  - Book QA/regulatory reviewers before the task starts and agree a turnaround SLA in writing.
  - Submit a draft for early informal review so formal review is a confirmation, not a first read.

### P9: OQ protocol and scripts authoring (Medium)

- Why: On the longest path in 77% of simulations
- Why: 47% chance of running >10% over its 12-day plan
- Why: Expected overrun 1.5 days
- Recommendations:
  - Shift test-script authoring left and run a dry-run to remove script defects before formal execution.
  - Reserve defect-fix capacity explicitly; formal execution with zero rework allowance is not a plan.

## Structural warnings

- **Merge points**: Tasks waiting on 3+ predecessors finish only when the latest input lands (merge bias).
  - Tasks: P11, P22
  - Action: Track every feeder task weekly and integrate partial outputs early.
- **Resource overlap**: 1 case(s) where one owner has two tasks scheduled in parallel; the Gantt assumes unlimited capacity.
  - Tasks: Validation Eng A: P8 || P9
  - Action: Level the schedule or confirm real capacity; re-run after levelling.
- **Plan date is below P50**: Only <1% of simulations finish within the deterministic plan of 85 working days; P80 is 110.
  - Tasks: n/a
  - Action: Commit externally to the P80 date (~110 working days) and hold the difference as explicit contingency.

## Method and limits

- CPM: finish-to-start dependencies, working-day durations, Mon-Fri calendar, no holidays, unlimited resources.
- Monte Carlo: triangular distribution per task from optimistic/most-likely/pessimistic; discrete risks as Bernoulli events. Missing estimates default to 0.9x / 1.5x of the most-likely duration (an assumption, not data).
- Likelihood and expected delay are only as accurate as your estimates; no historical calibration is applied.

Created by Avash Mohanty, 2026
