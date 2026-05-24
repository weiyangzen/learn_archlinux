# Research: sources/base-system/coreutils/tests/nproc/nproc-quota-systemd.sh

Source group: `group-001206-3ff27d1bff08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/nproc/nproc-avail.sh`
- **Purpose:** Verifies baseline invariant: `nproc` (available processing units) must be `<= nproc --all` (installed/total units).
- **Important symbols/config:** `all=$(nproc --all)`, `available=$(OMP_NUM_THREADS= nproc)`, `test $available -le $all`.
- **Dependencies:** Coreutils test harness (`tests/init.sh`, `path_prepend_`, `print_ver_`), `nproc` binary under `./src`.
- **Integration role:** Fast sanity guard for `nproc` availability vs total-count logic.
- **Risks:** Assumes numeric output and stable shell arithmetic comparison; if environment/localization changed output format, this would fail.
- **Study notes:** Explicitly clears `OMP_NUM_THREADS` via empty assignment to avoid OpenMP override interference.

### `sources/base-system/coreutils/tests/nproc/nproc-override.sh`
- **Purpose:** Exercises OpenMP-related overrides to ensure `nproc` resolves thread limits correctly across valid/invalid env values.
- **Important symbols/config:** Table-driven loop over `OMP_THREAD_LIMIT`, `OMP_NUM_THREADS`, expected `NPROC`; logs mismatches to `failed`.
- **Dependencies:** Test harness helpers; shell arithmetic expansion with runtime-derived `avail`; exported env vars for each case.
- **Integration role:** Behavioral contract test for env parsing/precedence in `nproc`.
- **Risks:** Uses `unset OMP_THREADS_LIMIT` (plural) but tests `OMP_THREAD_LIMIT` (singular); likely harmless typo but can hide stale env issues in some setups.
- **Study notes:** Includes malformed values (`2bad`, `1bad`, negatives) to confirm fallback behavior rather than hard failures.

### `sources/base-system/coreutils/tests/nproc/nproc-positive.sh`
- **Purpose:** Ensures `nproc` always reports a positive integer in normal/edge inputs, and rejects invalid `--ignore` values.
- **Important symbols/config:** Loops over `--all`, default mode, multiple `OMP_NUM_THREADS` values, and `--ignore` variants; `returns_ 1` for invalid ignore inputs.
- **Dependencies:** Test harness (`returns_`, `fail`, `Exit`), `nproc` option parsing.
- **Integration role:** Input-validation and nonzero-floor regression coverage for user-facing CLI behavior.
- **Risks:** Relies on shell numeric test compatibility; if `nproc` ever emitted non-integer diagnostics to stdout, assertions would break.
- **Study notes:** Final targeted assertion (`OMP_NUM_THREADS=42 nproc --ignore=40 == 2`) checks interaction between OpenMP cap and ignore subtraction.

### `sources/base-system/coreutils/tests/nproc/nproc-quota-systemd.sh`
- **Purpose:** Validates `nproc` behavior under real systemd CPU quota + scheduler policy combinations.
- **Important symbols/config:** `require_root_`; `check_sched_quota(cpu, pct, chrt args)`; `systemd-run --scope -p CPUQuota=... chrt ... nproc`.
- **Dependencies:** Root privileges, `systemd-run`, `chrt`, Linux scheduler policies (`other`, `idle`, `batch`, `fifo`, `rr`, `deadline`).
- **Integration role:** End-to-end integration test for runtime quota detection path with actual service-manager constraints.
- **Risks:** Environment-sensitive and potentially flaky across distros/kernels/systemd versions; skips when prerequisites absent.
- **Study notes:** Encodes policy-dependent expectation: quota applies for normal classes, but RT/deadline classes should report full CPU count.

### `sources/base-system/coreutils/tests/nproc/nproc-quota.sh`
- **Purpose:** Tests cgroup quota handling in `nproc` via controlled simulation, including scheduler-policy gating and edge quota values.
- **Important symbols/config:**  
  - Builds `k.so` overriding `sched_getscheduler` and marking preload via `preloaded` file.  
  - Constructs chrooted fake cgroup/proc tree (`ROOT=cgroup`, fake `/proc/self/cgroup`, `/sys/fs/cgroup/.../cpu.max`, `/proc/self/sched`).  
  - Wrapper `NPROC() { LD_PRELOAD=... chroot $ROOT /nproc "$@"; }`.
- **Dependencies:** `require_root_`, `require_gcc_shared_`, working shared-library toolchain, `ldd`, `chroot`, Linux cgroup v2-style files, dynamically linked `nproc`.
- **Integration role:** High-value regression suite for quota parsing math, rounding/ceil behavior, divide-by-zero safety, and scheduler exceptions without mutating host cgroups.
- **Risks:**  
  - `ldd | grep -o '/[^ ]*'` library copy heuristic can be brittle on nonstandard `ldd` output.  
  - Strong Linux/ELF assumptions; static or unusual runtime link setups may skip/fail.  
  - Test semantics depend on preload interception actually being used (`preloaded` marker).
- **Study notes:** Covers both impossible-but-defensive inputs (`100000 0`) and practical thresholds (`140000/100000 => 1`, `150000/100000 => 2` when CPUs > 1), showing expected ceiling-and-floor logic with minimum 1.

