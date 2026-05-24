# Research: sources/base-system/systemd/test/fuzz/fuzz-ndisc-rs/infinite-loop-timeout

Source group: `group-008928-12a592f6ac07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-ndisc-rs/encrypted-dns`

- **Purpose**: Binary fuzz seed/crash input for the `fuzz-ndisc-rs` target, apparently focused on encrypted DNS-related NDP/DNS payload parsing.
- **Important symbols/config hints (from visible bytes)**:
  - Domain labels: `xyz.abc`, `abc.xyz`
  - Service-like labels/params: `dot`, `h2`, `/dohpath{?dns}`
  - Multiple IPv6-looking 16-byte fields and length/type-like fields (`0x0010`, `0x0020`, `0x001d` patterns visible)
- **Dependencies**:
  - Consumed by systemd fuzz infrastructure (`test/fuzz`) and the `fuzz-ndisc-rs` harness.
  - Effectiveness depends on current parser behavior in the Rust NDISC path.
- **Integration role**:
  - Corpus artifact to keep coverage around encrypted DNS discovery/option parsing regressions.
  - Likely used in CI/local fuzz replay to ensure previously problematic structures remain handled.
- **Risks**:
  - Format is opaque binary; intent can be lost without companion parser docs/tests.
  - If parser structs change, this seed may become low-value noise unless periodically minimized/refreshed.
- **Study notes**:
  - Treat as a regression fixture, not hand-authored protocol documentation.
  - Best next study step is mapping these bytes to exact option structs in `fuzz-ndisc-rs` parser code.

### `sources/base-system/systemd/test/fuzz/fuzz-ndisc-rs/infinite-loop-recv`

- **Purpose**: Reproducer seed for a historical or suspected **infinite-loop during receive-path processing** in the same fuzz target.
- **Important symbols/config hints (from visible bytes)**:
  - Highly non-printable payload with repeated sentinel-like bytes and short structured segments.
  - Filename suggests loop trigger is tied to “recv” state/path rather than timeout handling.
- **Dependencies**:
  - Fuzz harness input contract (`&[u8]` style raw ingestion).
  - Any recv-side state machine or iterator logic in the ndisc-rs parser/runtime.
- **Integration role**:
  - Guards against non-termination regressions in receive handling.
  - Useful for CI time-budget protection (hang prevention).
- **Risks**:
  - If no explicit iteration/time guards exist, similar inputs may still create near-hangs.
  - Binary-only seed gives limited semantic clarity for maintainers.
- **Study notes**:
  - Prioritize checking loop exit conditions and length/bounds progression in recv parsing paths.
  - Keep this seed in hang-reproducer set with timeout-based fuzz execution.

### `sources/base-system/systemd/test/fuzz/fuzz-ndisc-rs/infinite-loop-timeout`

- **Purpose**: Reproducer seed for **infinite-loop tied to timeout-related logic** in `fuzz-ndisc-rs`.
- **Important symbols/config hints (from visible bytes)**:
  - Repeated block patterns (`0x1a` runs and repeated structured chunks), which often stress retry/timeout/state-reset logic.
  - Contains multiple similar segments, consistent with triggering repeated timeout transitions.
- **Dependencies**:
  - Timeout/state handling code reachable from fuzz entrypoint.
  - Fuzz runner timeout configuration (to detect hangs deterministically).
- **Integration role**:
  - Regression lock for hang-class bugs in timeout handling.
  - Complements `infinite-loop-recv` by covering a separate control-flow class.
- **Risks**:
  - Timeout loops can evade detection if fuzz execution timeout is too generous or inconsistent across environments.
  - Seed may become stale if code path is refactored and no longer reached.
- **Study notes**:
  - Verify monotonic progress/state transitions under malformed repeated inputs.
  - Pair with sanitizer + strict per-input timeout to preserve hang detection sensitivity.

