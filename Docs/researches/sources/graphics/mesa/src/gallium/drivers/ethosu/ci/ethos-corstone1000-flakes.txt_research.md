# Research: sources/graphics/mesa/src/gallium/drivers/ethosu/ci/ethos-corstone1000-flakes.txt

Source group: `group-021027-8b51ce1d00a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/ethosu/ci/ethos-corstone1000-fails.txt`

- **Purpose**: CI allowlist/denylist artifact recording tests that are expected to fail on the Ethos-U Corstone-1000 target.
- **Important entries**:  
  - `Models.Op/efficientdet_efficientdet_tflite_lite0_int8_v1,Fail`
- **Dependencies**: Consumed by the Ethos-U CI test harness (likely pattern-matching test IDs and comparing outcomes).
- **Integration role**: Prevents known model failure from failing the full pipeline; documents current unsupported/buggy coverage.
- **Risks**:
  - Single hardcoded failure can mask regressions if the underlying issue gets fixed but file is not updated.
  - Naming coupling to test IDs; upstream rename breaks matching.
- **Study notes**:
  - Track root cause of EfficientDet failure and tie this line to an issue ID/bug reference for lifecycle management.

## `sources/graphics/mesa/src/gallium/drivers/ethosu/ci/ethos-corstone1000-flakes.txt`

- **Purpose**: Registry for flaky tests on Corstone-1000.
- **Important entries**: None (file currently empty).
- **Dependencies**: Parsed by CI flake-handling logic if present.
- **Integration role**: Placeholder signaling no acknowledged flakes at this time.
- **Risks**:
  - Empty file can mean true stability or missing triage discipline.
- **Study notes**:
  - Confirm whether intermittent failures are being tracked elsewhere; if so, consolidate here for consistency.

## `sources/graphics/mesa/src/gallium/drivers/ethosu/ci/ethos-corstone1000-skips.txt`

- **Purpose**: Pattern-based skip list for unsupported ops/models on Corstone-1000.
- **Important symbols/configuration**:
  - Broad op-family skips:
    - `Add.Op/.*`
    - `AddQuant.Op/.*`
    - `Conv2D.Op/.*`
    - `DepthwiseConv2D.Op/.*`
    - `FullyConnected.Op/.*`
  - Specific model-case skips for **unfused Pad unsupported** (`yolox_*` cases).
  - Specific model-case skips for **unsupported GatherNd** (`movenet*` cases), with note about teflon runner bug semantics.
- **Dependencies**:
  - Regex/pattern matching behavior in CI runner.
  - Test naming conventions (`Models.Op/...`, `*.Op/...`).
- **Integration role**:
  - Explicitly scopes current backend capability and avoids noisy known-fail paths in gating CI.
- **Risks**:
  - Very broad skips for core ops can hide large portions of functional regressions.
  - Inline comment indicates runner bug interaction, so skip reasons may mix backend limitations and infrastructure defects.
- **Study notes**:
  - Prioritize decomposing broad op skips into narrower feature/shape constraints.
  - Separate “backend unsupported” vs “test-runner bug” into different files/categories if CI supports it.

## `sources/graphics/mesa/src/gallium/drivers/ethosu/ci/ethos-imx93-fails.txt`

- **Purpose**: Expected-failure registry for Ethos-U i.MX93 CI target.
- **Important entries**:
  - `Models.Op/efficientdet_efficientdet_tflite_lite0_int8_v1,Fail`
- **Dependencies**: Same CI parser/runner conventions as Corstone-1000 target.
- **Integration role**: Mirrors known fail behavior for i.MX93 target; keeps CI signal actionable.
- **Risks**:
  - Identical fail item across targets may indicate common driver/runtime issue; could persist unnoticed without issue linkage.
- **Study notes**:
  - Compare failure logs between i.MX93 and Corstone-1000 to confirm shared root cause vs coincidental same testcase.

## `sources/graphics/mesa/src/gallium/drivers/ethosu/ci/ethos-imx93-flakes.txt`

- **Purpose**: Flaky-test list for i.MX93.
- **Important entries**: None (empty file).
- **Dependencies**: CI flake suppression/reporting logic.
- **Integration role**: Placeholder indicating no declared flakes.
- **Risks**:
  - Potential under-reporting if flaky failures are tolerated but not codified.
- **Study notes**:
  - Validate CI history for rerun-only passes that should be captured here.

## `sources/graphics/mesa/src/gallium/drivers/ethosu/ci/ethos-imx93-skips.txt`

- **Purpose**: Skip definitions for unsupported tests on i.MX93.
- **Important symbols/configuration**:
  - Same broad op skips as Corstone-1000 (`Add`, `AddQuant`, `Conv2D`, `DepthwiseConv2D`, `FullyConnected`).
  - Same explicit `yolox_*` skips (unfused Pad unsupported).
  - Same explicit `movenet*` skips (GatherNd unsupported + teflon runner bug note).
- **Dependencies**:
  - CI regex matching and consistent test naming.
- **Integration role**:
  - Synchronizes capability gating across hardware targets, suggesting shared Ethos-U backend limitation profile.
- **Risks**:
  - Duplicated skip logic across two files increases drift risk over time.
  - Broad skip coverage may materially reduce CI’s regression-detection power.
- **Study notes**:
  - Consider centralizing shared skip patterns and layering per-target deltas only.
  - Add timestamps or issue references for each skip block to support retirement tracking.

