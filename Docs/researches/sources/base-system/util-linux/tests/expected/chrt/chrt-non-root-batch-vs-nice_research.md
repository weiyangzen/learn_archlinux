# Research: sources/base-system/util-linux/tests/expected/chrt/chrt-non-root-batch-vs-nice

Source group: `group-009308-d690084d9b7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/chrt/all-tasks-get-attributes`
- **Purpose**: Golden output for a `chrt` test that queries RT scheduling attributes across all tasks.
- **Important symbols/config**: Phrase `retrieved real-time scheduling attributes for all tasks` is the sole pass indicator.
- **Dependencies**: `chrt` implementation, kernel scheduler APIs, and test harness output matching.
- **Integration role**: Verifies multi-task enumeration path emits success text.
- **Risks**: Output wording changes can break test without behavior change.
- **Study notes**: This is a message-only assertion (no per-task fields validated here).

### `sources/base-system/util-linux/tests/expected/chrt/all-tasks-set-attributes`
- **Purpose**: Expected output when setting RT attributes for all tasks.
- **Important symbols/config**: Repeated `SCHED_FIFO` and priority `33`; final summary `set real-time scheduling attributes for all tasks`; `<removed>` masks PIDs.
- **Dependencies**: Privileged scheduler changes, kernel RT policy support, deterministic ordering/count in test fixture.
- **Integration role**: Confirms bulk-set path applies FIFO+priority and reports per-task state.
- **Risks**: Task count/order sensitivity; privilege/environment differences may alter behavior.
- **Study notes**: Redaction indicates unstable runtime identifiers are intentionally normalized.

### `sources/base-system/util-linux/tests/expected/chrt/chrt`
- **Purpose**: Empty expected output baseline.
- **Important symbols/config**: No stdout content.
- **Dependencies**: Test likely checks successful silent execution path.
- **Integration role**: Guards against unintended output regressions.
- **Risks**: Any new informational print will fail this test.
- **Study notes**: Distinguish from failure cases where stderr may be checked elsewhere.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-batch`
- **Purpose**: Validate `SCHED_BATCH` selection/reporting.
- **Important symbols/config**: Policy `SCHED_BATCH`, priority `0`.
- **Dependencies**: Kernel policy availability and `chrt` policy mapping.
- **Integration role**: Confirms non-RT batch policy output contract.
- **Risks**: Kernel/userland policy naming or formatting changes.
- **Study notes**: Priority `0` matches non-RT conventions.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-batch-custom-slice`
- **Purpose**: Validate batch policy plus custom runtime slice reporting.
- **Important symbols/config**: `SCHED_BATCH`, priority `0`, runtime parameter `100000`.
- **Dependencies**: Kernel support for runtime/slice parameter interfaces.
- **Integration role**: Tests extended scheduling parameter readback.
- **Risks**: Unit/format drift for runtime value; feature gating by kernel version.
- **Study notes**: `<removed>` redacts task identity while preserving parameter assertion.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-deadline`
- **Purpose**: Validate `SCHED_DEADLINE` reporting for multiple runtime/deadline/period tuples.
- **Important symbols/config**: `SCHED_DEADLINE`, priority `0`, tuples `130000/130000/130000`, `120000/120000/130000`, `100000/120000/130000`.
- **Dependencies**: Kernel DEADLINE scheduler support and privilege requirements.
- **Integration role**: Exercises deadline parameter parsing/printing across scenarios.
- **Risks**: Strong kernel/config dependency; failures likely on unsupported environments.
- **Study notes**: Multiple blocks imply sequential parameter update/verification steps.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-ext`
- **Purpose**: Validate handling of `SCHED_EXT`.
- **Important symbols/config**: Two repeated `SCHED_EXT` + priority `0` outputs.
- **Dependencies**: Kernel exposing EXT scheduling policy.
- **Integration role**: Coverage for newer/non-classic policy path.
- **Risks**: High portability risk across kernels lacking `SCHED_EXT`.
- **Study notes**: Repetition suggests set then get (or two invocations).

### `sources/base-system/util-linux/tests/expected/chrt/chrt-fifo`
- **Purpose**: Validate FIFO RT policy at low/high priority bounds used by test.
- **Important symbols/config**: `SCHED_FIFO` with priorities `1` and `99`.
- **Dependencies**: RT policy support and privileges.
- **Integration role**: Confirms RT priority boundary handling and formatting.
- **Risks**: Permission failures in unprivileged CI.
- **Study notes**: Values align with common Linux RT priority range endpoints.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-idle`
- **Purpose**: Validate idle scheduling policy reporting.
- **Important symbols/config**: `SCHED_IDLE`, priority `0`.
- **Dependencies**: Kernel idle policy support.
- **Integration role**: Non-RT low-priority policy coverage.
- **Risks**: Minor formatting drift risk.
- **Study notes**: Useful contrast with `SCHED_OTHER`/`SCHED_BATCH` expectations.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-non-root-batch-vs-nice`
- **Purpose**: Validate non-root behavior interaction between nice value and batch scheduling.
- **Important symbols/config**: Nice change message `old priority 0, new priority 5`; resulting `SCHED_BATCH` and priority `0`.
- **Dependencies**: User privilege model, `nice` integration, scheduler policy semantics.
- **Integration role**: Ensures userland priority adjustment messaging coexists with batch policy reporting.
- **Risks**: Locale/message-text sensitivity; platform differences in nice output.
- **Study notes**: Demonstrates split concepts: Unix nice vs scheduler class priority field.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-other`
- **Purpose**: Validate default/normal scheduler policy output.
- **Important symbols/config**: `SCHED_OTHER`, priority `0`.
- **Dependencies**: Baseline kernel scheduler behavior.
- **Integration role**: Control case for standard policy reporting.
- **Risks**: Low; mostly output-format stability.
- **Study notes**: Serves as baseline against specialized policies.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-other-custom-slice`
- **Purpose**: Validate `SCHED_OTHER` with custom runtime slice readback.
- **Important symbols/config**: `SCHED_OTHER`, priority `0`, runtime parameter `100000`.
- **Dependencies**: Kernel support for custom slice/runtime under OTHER.
- **Integration role**: Extended parameter coverage for default scheduler class.
- **Risks**: Kernel-version variability for runtime parameter support.
- **Study notes**: Mirrors batch custom-slice case for cross-policy consistency.

### `sources/base-system/util-linux/tests/expected/chrt/chrt-rr`
- **Purpose**: Validate round-robin RT policy and tested priority limits.
- **Important symbols/config**: `SCHED_RR` with priorities `1` and `99`.
- **Dependencies**: Kernel RR support and privilege for RT priorities.
- **Integration role**: RT class parity check alongside FIFO.
- **Risks**: Privilege/environment constraints in automated runs.
- **Study notes**: Boundary-style assertions similar to FIFO test structure.

### `sources/base-system/util-linux/tests/expected/chrt/reset-on-fork`
- **Purpose**: Validate `SCHED_RESET_ON_FORK` semantics.
- **Important symbols/config**: Parent policy `SCHED_FIFO|SCHED_RESET_ON_FORK` priority `33`; child resets to `SCHED_OTHER` priority `0`.
- **Dependencies**: Kernel support for reset-on-fork flag and fork behavior.
- **Integration role**: Critical safety semantics test: privileged RT scheduling must not leak to child by default when flag set.
- **Risks**: Timing/process-ID handling and environment privilege differences.
- **Study notes**: `<parent>`/`<child>` placeholders indicate deterministic semantic checks over dynamic PIDs.

