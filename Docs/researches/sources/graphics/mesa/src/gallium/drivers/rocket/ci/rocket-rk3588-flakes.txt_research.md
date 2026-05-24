# Research: sources/graphics/mesa/src/gallium/drivers/rocket/ci/rocket-rk3588-flakes.txt

Source group: `group-021136-8f5097102995`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [rocket-rk3588-fails.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/rocket/ci/rocket-rk3588-fails.txt)
- **Purpose**: Declares tests expected to fail on Rocket driver CI for RK3588, so CI can distinguish known failures from regressions.
- **Important symbols/config**:
  - CSV-like lines: `<test-name>,Fail`.
  - All entries are `Models.Op/*` cases; failures are concentrated in `yolox_*` plus some `inception`, `mobilenetv2`, `mobiledet`, `movenet*`, and `ssdmobilenetv2`.
- **Dependencies**:
  - Depends on a test harness/parser that consumes this exact `name,status` format.
  - Coupled to model/op naming from the upstream test suite (likely TFLite/teflon-based model-op corpus).
- **Integration role**:
  - Acts as RK3588-specific expectation data for CI gating in `gallium/drivers/rocket/ci`.
  - Works alongside `*-skips.txt` and `*-flakes.txt` to classify non-pass outcomes.
- **Risks**:
  - Large static list can go stale and hide fixed issues if not pruned.
  - Some entries overlap with skips in `rocket-rk3588-skips.txt` (e.g., `movenet*_{112,141,152}`), which can create ambiguous ownership of expected behavior.
  - Heavy `yolox` concentration suggests a class-level backend limitation; if root cause changes, many lines may need synchronized updates.
- **Study notes**:
  - Treat this as “known-bad baseline,” not root-cause documentation.
  - Cross-check with skip comments to separate “unsupported by design” vs “should pass but currently failing.”

## [rocket-rk3588-flakes.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/rocket/ci/rocket-rk3588-flakes.txt)
- **Purpose**: Placeholder for nondeterministic/flake expectations on RK3588 CI.
- **Important symbols/config**:
  - File is currently empty (no declared flakes).
- **Dependencies**:
  - Consumed by the same CI expectation loader as fails/skips (inferred from naming convention).
- **Integration role**:
  - Signals that no known flaky tests are currently tracked for this target.
- **Risks**:
  - Empty file may mean “none known” or “not maintained”; CI instability could be misclassified as hard failures.
- **Study notes**:
  - If intermittent failures are observed, this is the expected location to document them.

## [rocket-rk3588-skips.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/rocket/ci/rocket-rk3588-skips.txt)
- **Purpose**: Defines tests to skip on RK3588 Rocket CI, mostly for unsupported op patterns or model paths known to require unavailable fusion/ops.
- **Important symbols/config**:
  - Regex-style global skip patterns:
    - `Add.Op/.*`
    - `AddQuant.Op/.*`
    - `Conv2D.Op/.*`
    - `DepthwiseConv2D.Op/.*`
    - `FullyConnected.Op/.*`
  - Long explicit `Models.Op/*` allowlist of skipped model cases.
  - Embedded rationale comments:
    - Some additions only supported when fused to convolution.
    - `GatherNd` unsupported; related failures are attributed to a “teflon test runner” bug.
- **Dependencies**:
  - Requires parser support for regex-like patterns and comments.
  - Tied to Rocket feature support boundaries and teflon test-runner behavior.
- **Integration role**:
  - Prevents unsupported/invalid tests from affecting pass-rate signals.
  - Encodes capability constraints for this specific SoC/driver combination.
- **Risks**:
  - Broad regex skips (`Conv2D`, `FullyConnected`) can mask regressions in newly-supported paths.
  - Commented “runner bug” rationale can become obsolete if runner is fixed, leaving stale skips.
  - Duplication with fails list increases maintenance burden and can cause inconsistent expectations.
- **Study notes**:
  - This file is effectively a capability map plus temporary infrastructure workarounds.
  - Highest-value cleanup is narrowing broad patterns into precise skip cases as support improves.

