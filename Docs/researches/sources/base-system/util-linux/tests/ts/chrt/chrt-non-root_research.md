# Research: sources/base-system/util-linux/tests/ts/chrt/chrt-non-root

Source group: `group-009405-dcd92e14ba66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/chrt/all-tasks`
- **Purpose:** Validates `chrt --all-tasks` behavior for a multithreaded process in two modes: reading per-task attributes and setting per-task RT attributes.
- **Important symbols/config:**
  - `start_threads_create(sleep_time, nthreads)`: launches `TS_HELPER_THREADS_CREATE`, waits for `/proc/$pid/task/*` count to match `nthreads + 1`.
  - `search_tids(helper_output, chrt_output)`: checks that all helper-reported TIDs appear in `chrt` output.
  - Subtests: `get-attributes`, `set-attributes`; `PRIORITY=33` for FIFO set path.
  - Environment gates: `ts_skip_nonroot`, `ts_skip_docker`, `ts_skip_qemu_user`.
- **Dependencies:** test harness (`functions.sh`, `ts_*` APIs), `TS_CMD_CHRT`, `TS_HELPER_THREADS_CREATE`, `/proc` task listing, `find/sed/sort/uniq/grep/tr/wc`.
- **Integration role:** Coverage for newer `--all-tasks` semantics, including cross-check against helper-emitted thread IDs and mutation across all tasks in a thread group.
- **Risks/fragility:**
  - Timing/race sensitivity while waiting for helper threads and collecting output.
  - Parses formatted output with regex/sed; output format drift in helper or `chrt` can break assertions.
  - `search_tids` exit code is count-based; large mismatch could exceed shell status range (unlikely here).
- **Study notes:** Good reference for thread-level validation strategy via `/proc/$pid/task` and for comparing “ground truth helper output” vs CLI-enumerated tasks.

### `sources/base-system/util-linux/tests/ts/chrt/chrt`
- **Purpose:** Root-mode matrix test for `chrt` policy operations and option combinations across supported scheduler classes.
- **Important symbols/config:**
  - `do_chrt`: applies args to current process (`--pid 0`) and normalizes output.
  - `skip_policy`: probes support via `chrt --max`.
  - `skip_kernel_lt` / `skip_kernel_ge`: kernel-version gates for behavior changes (notably around 6.12 for `--sched-runtime` with OTHER/BATCH).
  - Subtests: `fifo`, `batch`, `batch-custom-slice`, `other`, `other-custom-slice`, `rr`, `idle`, `deadline`, `ext`.
  - `cleanup_output`: masks PID for stable expected output.
- **Dependencies:** `TS_CMD_CHRT`, root privileges, harness helpers for kernel checks and subtest control.
- **Integration role:** Broad regression coverage for policy selection and scheduling parameter compatibility across kernels/features.
- **Risks/fragility:**
  - Heavily dependent on kernel capabilities/config and runtime permissions.
  - String matching of `--max` output is format-sensitive.
  - Behavior can diverge in containers/virtualized environments (mitigated by skip guards in root tests).
- **Study notes:** Encodes util-linux compatibility policy with kernel evolution; useful map of expected per-policy CLI invocations.

### `sources/base-system/util-linux/tests/ts/chrt/chrt-non-root`
- **Purpose:** Non-root behavior check, mainly `SCHED_BATCH` interaction with `nice` level.
- **Important symbols/config:**
  - `TS_KNOWN_FAIL="yes"` marks expected instability in some CI/container setups.
  - Reuses `do_chrt`, `skip_policy`, `cleanup_output`.
  - Subtest `batch-vs-nice`: `renice -n 5 -p $$` then `chrt --batch 0`.
- **Dependencies:** `TS_CMD_CHRT`, `renice`, harness; no root skip here.
- **Integration role:** Ensures non-privileged scheduling path remains functional and documents known environment-specific failures.
- **Risks/fragility:**
  - Explicitly known flaky/unsupported behavior in constrained runtimes.
  - Output cleanup relies on formatting patterns.
- **Study notes:** This is a targeted smoke test, not full non-root policy coverage; known-fail flag is intentional signal for CI interpretation.

### `sources/base-system/util-linux/tests/ts/chrt/pidino`
- **Purpose:** Tests PID:inode addressing support in `chrt --pid` using pidfs-style identifier.
- **Important symbols/config:**
  - Kernel gate: skip if `< 6.9`.
  - Uses `TS_CMD_GETINO -p $$` to generate `PID:inode` token passed to `chrt --pid`.
- **Dependencies:** `TS_CMD_CHRT`, `TS_CMD_GETINO`, kernel support for pidfs-related behavior.
- **Integration role:** Regression test for newer process addressing mode, ensuring CLI accepts and resolves inode-based PID references.
- **Risks/fragility:**
  - Strong kernel-version dependency.
  - Assumes helper command returns compatible format for `chrt`.
- **Study notes:** Minimal but important feature probe for modern process handle semantics.

### `sources/base-system/util-linux/tests/ts/chrt/reset-on-fork`
- **Purpose:** Verifies `chrt --reset-on-fork` effect by setting parent to RT/FIFO and checking parent/child post-fork attributes.
- **Important symbols/config:**
  - Launches `TS_HELPER_CHILD_CREATE`, captures `PARENT_PID`.
  - Applies `chrt --reset-on-fork --fifo --pid 33 $PARENT_PID`.
  - Polls `TS_OUTPUT` for `Child PID:` line; queries both PIDs with `chrt --pid`.
  - `trap 'kill $PARENT_PID' EXIT` and explicit cleanup.
  - Root/container/user-emulation skips enabled.
- **Dependencies:** `TS_CMD_CHRT`, `TS_HELPER_CHILD_CREATE`, harness, `awk/sed`.
- **Integration role:** Covers inheritance/reset semantics across fork, a key correctness area for RT scheduling behavior.
- **Risks/fragility:**
  - Timing-dependent child PID discovery (`sleep` + polling).
  - Parsing helper text output is brittle to format changes.
  - Potential cleanup race if helper exits early (mostly handled by trap/wait).
- **Study notes:** Demonstrates practical harness pattern for fork-semantics tests: helper emits child PID, test compares policy snapshots before teardown.

