# Project plan: IT Rollout - Collaboration Platform, 3 Waves (synthetic)

## Summary

- Deterministic plan: **108 working days**, finish **2026-07-29**
- Monte Carlo (10,000 runs): P50 **134d**, P80 **141d**, P90 **145d**
- Probability of finishing within the deterministic plan: **0%**
- Critical path (15 critical tasks): `I1 -> I2 -> I4 -> I6 -> I7 -> I11 -> I12 -> I13 -> I16 -> I17 -> I18 -> I19 -> I20 -> I21 -> I22`

## Gantt chart

![Gantt](gantt.png)

```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  title IT Rollout - Collaboration Platform, 3 Waves (synthetic)
  section Initiate
  Charter and governance :crit, I1, 2026-03-02, 2026-03-06
  Requirements and success criteria :crit, I2, 2026-03-09, 2026-03-18
  Vendor contract and licensing :I3, 2026-03-09, 2026-03-27
  section Design
  Solution architecture :crit, I4, 2026-03-19, 2026-03-30
  Security and privacy review :I5, 2026-03-31, 2026-04-13
  section Build
  Tenant and environment setup :crit, I6, 2026-03-31, 2026-04-07
  Network and endpoint readiness :I8, 2026-03-31, 2026-04-13
  Data migration design :I9, 2026-03-31, 2026-04-09
  SSO and identity integration :crit, I7, 2026-04-08, 2026-04-23
  Migration tooling build and trial :I10, 2026-04-10, 2026-04-27
  section Pilot
  Pilot configuration :crit, I11, 2026-04-24, 2026-05-01
  Pilot (200 users) :crit, I12, 2026-05-04, 2026-05-15
  Pilot feedback and go/no-go :crit, I13, 2026-05-18, 2026-05-21
  section Change
  Training content :I14, 2026-03-19, 2026-04-01
  Comms plan and champions network :I15, 2026-03-19, 2026-03-30
  section Rollout
  Wave 1 rollout (Region A) :crit, I16, 2026-05-22, 2026-06-02
  Wave 2 rollout (Region B) :crit, I17, 2026-06-03, 2026-06-12
  Wave 3 rollout (Region C) :crit, I18, 2026-06-15, 2026-06-24
  section Close
  Hypercare :crit, I19, 2026-06-25, 2026-07-15
  Legacy decommission :crit, I20, 2026-07-16, 2026-07-23
  Closure and benefits review :crit, I21, 2026-07-24, 2026-07-29
  Project closed :milestone, crit, I22, 2026-07-30, 0d
```

## Critical path

![Critical path network](critical_path.png)

| Task | Name | Owner | Dur (d) | Start | End | Slack |
|---|---|---|---|---|---|---|
| **I1** | Charter and governance | PMO | 5 | 2026-03-02 | 2026-03-06 | 0 |
| **I2** | Requirements and success criteria | Business Analyst | 8 | 2026-03-09 | 2026-03-18 | 0 |
| I3 | Vendor contract and licensing | Procurement | 15 | 2026-03-09 | 2026-03-27 | 1 |
| **I4** | Solution architecture | Architect | 8 | 2026-03-19 | 2026-03-30 | 0 |
| I14 | Training content | Training Lead | 10 | 2026-03-19 | 2026-04-01 | 36 |
| I15 | Comms plan and champions network | Change Lead | 8 | 2026-03-19 | 2026-03-30 | 38 |
| I5 | Security and privacy review | Security Lead | 10 | 2026-03-31 | 2026-04-13 | 8 |
| **I6** | Tenant and environment setup | Platform Eng | 6 | 2026-03-31 | 2026-04-07 | 0 |
| I8 | Network and endpoint readiness | Network Eng | 10 | 2026-03-31 | 2026-04-13 | 14 |
| I9 | Data migration design | Data Lead | 8 | 2026-03-31 | 2026-04-09 | 14 |
| **I7** | SSO and identity integration | Identity Eng | 12 | 2026-04-08 | 2026-04-23 | 0 |
| I10 | Migration tooling build and trial | Data Lead | 12 | 2026-04-10 | 2026-04-27 | 14 |
| **I11** | Pilot configuration | Platform Eng | 6 | 2026-04-24 | 2026-05-01 | 0 |
| **I12** | Pilot (200 users) | Change Lead | 10 | 2026-05-04 | 2026-05-15 | 0 |
| **I13** | Pilot feedback and go/no-go | PMO | 4 | 2026-05-18 | 2026-05-21 | 0 |
| **I16** | Wave 1 rollout (Region A) | Rollout Manager | 8 | 2026-05-22 | 2026-06-02 | 0 |
| **I17** | Wave 2 rollout (Region B) | Rollout Manager | 8 | 2026-06-03 | 2026-06-12 | 0 |
| **I18** | Wave 3 rollout (Region C) | Rollout Manager | 8 | 2026-06-15 | 2026-06-24 | 0 |
| **I19** | Hypercare | Support Lead | 15 | 2026-06-25 | 2026-07-15 | 0 |
| **I20** | Legacy decommission | Platform Eng | 6 | 2026-07-16 | 2026-07-23 | 0 |
| **I21** | Closure and benefits review | PMO | 4 | 2026-07-24 | 2026-07-29 | 0 |
| **I22** | Project closed | PMO | 0 | 2026-07-30 | 2026-07-30 | 0 |

## Schedule risk (Monte Carlo)

![Finish distribution](mc_histogram.png)

## Predicted failure points

| Rank | Task | Severity | Likelihood of >10% overrun | Critical in | Expected delay (d) |
|---|---|---|---|---|---|
| 1 | I3 Vendor contract and licensing | High | 80% | 71% | 5.1 |
| 2 | I7 SSO and identity integration | High | 79% | 99% | 5.1 |
| 3 | I18 Wave 3 rollout (Region C) | High | 75% | 100% | 3.2 |
| 4 | I19 Hypercare | High | 54% | 100% | 2.1 |
| 5 | I17 Wave 2 rollout (Region B) | Medium | 64% | 100% | 1.7 |
| 6 | I16 Wave 1 rollout (Region A) | Medium | 64% | 100% | 1.7 |
| 7 | I12 Pilot (200 users) | Medium | 63% | 100% | 1.7 |
| 8 | I11 Pilot configuration | Medium | 53% | 100% | 0.8 |

### I3: Vendor contract and licensing (High)

- Why: On the longest path in 71% of simulations
- Why: 80% chance of running >10% over its 15-day plan
- Why: Expected overrun 7.3 days
- Why: Named risk: Legal redlines extend negotiation (40%, +8d)
- Recommendations:
  - Mitigate 'Legal redlines extend negotiation': assign an owner and trigger date; hold ~3.2d expected contingency.
  - Put a dated deliverable and an escalation contact in the vendor contract or SOW.
  - Start the vendor-facing work early on a parallel track; do not leave it as a late serial dependency.

### I7: SSO and identity integration (High)

- Why: On the longest path in 99% of simulations
- Why: 79% chance of running >10% over its 12-day plan
- Why: Expected overrun 5.1 days
- Why: Named risk: Directory data inconsistencies break provisioning (40%, +6d)
- Recommendations:
  - Mitigate 'Directory data inconsistencies break provisioning': assign an owner and trigger date; hold ~2.4d expected contingency.
  - Prove the interface with a thin end-to-end spike before committing the full build.
  - Freeze interface contracts early and assign one named integration owner.

### I18: Wave 3 rollout (Region C) (High)

- Why: On the longest path in 100% of simulations
- Why: 75% chance of running >10% over its 8-day plan
- Why: Expected overrun 3.2 days
- Why: Named risk: Regional works-council or local compliance hold (30%, +5d)
- Recommendations:
  - Mitigate 'Regional works-council or local compliance hold': assign an owner and trigger date; hold ~1.5d expected contingency.
  - Start stakeholder engagement and training scheduling well before go-live.
  - Track readiness (not just attendance) with a go/no-go checklist.

### I19: Hypercare (High)

- Why: On the longest path in 100% of simulations
- Why: 54% chance of running >10% over its 15-day plan
- Why: Expected overrun 2.1 days
- Recommendations:
  - Confirm named people and allocation percentages in writing; add a backup for the critical-path owner.
  - Level the workload or stagger the overlapping tasks.

### I17: Wave 2 rollout (Region B) (Medium)

- Why: On the longest path in 100% of simulations
- Why: 64% chance of running >10% over its 8-day plan
- Why: Expected overrun 1.7 days
- Recommendations:
  - Start stakeholder engagement and training scheduling well before go-live.
  - Track readiness (not just attendance) with a go/no-go checklist.

### I16: Wave 1 rollout (Region A) (Medium)

- Why: On the longest path in 100% of simulations
- Why: 64% chance of running >10% over its 8-day plan
- Why: Expected overrun 1.7 days
- Recommendations:
  - Start stakeholder engagement and training scheduling well before go-live.
  - Track readiness (not just attendance) with a go/no-go checklist.

### I12: Pilot (200 users) (Medium)

- Why: On the longest path in 100% of simulations
- Why: 63% chance of running >10% over its 10-day plan
- Why: Expected overrun 1.7 days
- Recommendations:
  - Start stakeholder engagement and training scheduling well before go-live.
  - Track readiness (not just attendance) with a go/no-go checklist.

### I11: Pilot configuration (Medium)

- Why: On the longest path in 100% of simulations
- Why: 53% chance of running >10% over its 6-day plan
- Why: Expected overrun 0.8 days
- Recommendations:
  - Prove the interface with a thin end-to-end spike before committing the full build.
  - Freeze interface contracts early and assign one named integration owner.

## Structural warnings

- **Merge points**: Tasks waiting on 3+ predecessors finish only when the latest input lands (merge bias).
  - Tasks: I11, I16
  - Action: Track every feeder task weekly and integrate partial outputs early.
- **Plan date is below P50**: Only <1% of simulations finish within the deterministic plan of 108 working days; P80 is 141.
  - Tasks: n/a
  - Action: Commit externally to the P80 date (~141 working days) and hold the difference as explicit contingency.

## Method and limits

- CPM: finish-to-start dependencies, working-day durations, Mon-Fri calendar, no holidays, unlimited resources.
- Monte Carlo: triangular distribution per task from optimistic/most-likely/pessimistic; discrete risks as Bernoulli events. Missing estimates default to 0.9x / 1.5x of the most-likely duration (an assumption, not data).
- Likelihood and expected delay are only as accurate as your estimates; no historical calibration is applied.

Created by Avash Mohanty, 2026
