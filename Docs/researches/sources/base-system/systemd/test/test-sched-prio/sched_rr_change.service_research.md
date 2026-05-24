# Research: sources/base-system/systemd/test/test-sched-prio/sched_rr_change.service

Source group: `group-009165-1b9a4edc5ed5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-sched-prio/sched_ext_ok.service`
- **Purpose:** Positive test fixture for `CPUSchedulingPolicy=ext` with required neutral priority.
- **Important symbols/config:**
  - `CPUSchedulingPolicy=ext`
  - `CPUSchedulingPriority=0`
  - `ExecStart=true` keeps runtime side effects minimal.
- **Dependencies:** systemd unit parser/executor; Linux scheduler support for `SCHED_EXT` (or at least parser recognition).
- **Integration role:** Confirms that `ext` + priority `0` is accepted in the scheduling-priority validation test set.
- **Risks:** On kernels/userspaces lacking `ext` support, runtime behavior may vary; parser-level vs runtime-level expectations should stay separated.
- **Study notes:** Useful baseline for “non-RT policy must use priority 0” style checks.

### `sources/base-system/systemd/test/test-sched-prio/sched_idle_bad.service`
- **Purpose:** Negative fixture for invalid nonzero scheduling priority in an idle/default-policy context.
- **Important symbols/config:**
  - `CPUSchedulingPriority=1` (intentionally invalid for non-RT policies).
  - No explicit `CPUSchedulingPolicy`, so behavior relies on default policy handling in tests.
- **Dependencies:** systemd directive validation logic for scheduling priority/policy combinations.
- **Integration role:** Ensures bad priority values are rejected when policy does not permit RT-style priorities.
- **Risks:** Because policy is implicit, test meaning depends on default-policy semantics in the harness/systemd version.
- **Study notes:** Pair with `sched_idle_ok.service` to understand accept/reject boundary at priority `0`.

### `sources/base-system/systemd/test/test-sched-prio/sched_idle_ok.service`
- **Purpose:** Positive fixture for valid zero priority in idle/default-policy path.
- **Important symbols/config:**
  - `CPUSchedulingPriority=0`
  - No explicit `CPUSchedulingPolicy`.
- **Dependencies:** Same validation path as `sched_idle_bad.service`.
- **Integration role:** Acts as control case proving the zero-priority configuration is accepted.
- **Risks:** Implicit policy may reduce clarity if defaults change.
- **Study notes:** Minimal unit useful for isolating priority validation independent of explicit policy lines.

### `sources/base-system/systemd/test/test-sched-prio/sched_rr_bad.service`
- **Purpose:** Negative fixture for out-of-range RT priority under round-robin policy.
- **Important symbols/config:**
  - `CPUSchedulingPolicy=rr`
  - Repeated `CPUSchedulingPriority` with invalid values: `-1`, `100`.
- **Dependencies:** systemd parser handling of repeated directives and bounds checks for RR priority range.
- **Integration role:** Exercises invalid-lower and invalid-upper bounds in one unit, while also touching override semantics for repeated keys.
- **Risks:** If only final assignment is asserted, earlier invalid line coverage might be partial unless logs/errors are explicitly checked.
- **Study notes:** RR priority valid range is typically `1..99`; this fixture targets both sides of that boundary.

### `sources/base-system/systemd/test/test-sched-prio/sched_rr_change.service`
- **Purpose:** Positive fixture showing repeated priority assignments converging to a valid final RR value.
- **Important symbols/config:**
  - `CPUSchedulingPolicy=rr`
  - `CPUSchedulingPriority=1`, then `2`, then `99` (final effective value expected to be `99`).
- **Dependencies:** systemd repeated-directive resolution (`last one wins`) plus RR bounds acceptance.
- **Integration role:** Verifies that changing a setting multiple times in-unit yields correct final configuration.
- **Risks:** Test can mask earlier-value handling if only final state is asserted.
- **Study notes:** Good reference for parser precedence behavior with multiple identical directives.

### `sources/base-system/systemd/test/test-sched-prio/sched_rr_ok.service`
- **Purpose:** Positive fixture for RR policy with no explicit priority, relying on default priority behavior.
- **Important symbols/config:**
  - `CPUSchedulingPolicy=rr`
  - No `CPUSchedulingPriority`.
- **Dependencies:** systemd defaulting logic for RR scheduling parameters.
- **Integration role:** Confirms omission of priority is valid and systemd applies an acceptable default.
- **Risks:** Default-priority behavior can be subtle across versions/platforms if not asserted explicitly.
- **Study notes:** Compare with `sched_rr_change.service` to distinguish explicit override behavior vs implicit defaults.

