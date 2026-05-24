# Research: sources/base-system/util-linux/tests/ts/ipcs/functions.sh

Source group: `group-009441-5ec69f05f870`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/ipcs/functions.sh`
- **Purpose:** Shared helper layer for IPCS-related tests, especially kernel-limit comparison and stable handling of `ipcmk` output containing dynamic IDs.
- **Important symbols/config:**
  - `PAGE_SIZE` from `"$TS_HELPER_SYSINFO pagesize"`.
  - `IPCS_PROCFILES`: `/proc/sys/kernel/{shmmni,shmall,shmmax}`.
  - `IPCS_KERNEL_CMD`: normalizes kernel raw values into KBytes-like numbers.
  - `IPCS_CMD`: extracts comparable limit fields from `ipcs -m -l` via `awk`.
  - `IPCS_LIMITS`: uses 32-bit max values intentionally to avoid 64-bit overflow behavior in `ipcs`.
  - `ipcs_limits_check()`: core comparator with overflow clamping logic (`UINT64_MAX` + page rounding).
  - `ipcmk_output_handler()`: redacts trailing numeric ID in text output and stores raw ID separately.
- **Dependencies:** `bash`, `/proc`, `bc`, `sed`, `awk`, util-linux test harness vars/functions (`TS_*`), `TS_HELPER_SYSINFO`, `TS_CMD_IPCS`.
- **Integration role:** Sourced by multiple test scripts (`limits*`, `mk-rm-*`) to avoid repeating fragile parsing/comparison logic.
- **Risks:** Heavy reliance on exact `ipcs` human-readable output text/field positions; numeric handling uses shell+`bc` pipelines and can be locale/format sensitive.
- **Study notes:** This file encodes expected kernel-vs-`ipcs` conversion semantics and overflow policy; it is the key oracle for limit correctness in this test set.

### `sources/base-system/util-linux/tests/ts/ipcs/headers`
- **Purpose:** Verifies header-line layouts across IPC object types and option combinations.
- **Important symbols/config:**
  - `TS_DESC="headers"`.
  - Subtests: `shm-headers`, `mesg-headers`, `sem-headers`, `all-headers`.
  - Pattern checks via `grep "^---"` or `grep -A1 "^---"` after invoking `ipcs` with `--time/--pid/--creator/--limits/--summary`.
- **Dependencies:** test harness (`ts_init`, `ts_init_subtest`, `ts_finalize_subtest`, `ts_finalize`), `TS_CMD_IPCS`, `grep`.
- **Integration role:** Format/regression guard for CLI table headers across modes.
- **Risks:** Output-format tests are brittle to wording/spacing changes and localization; validates presence of separator/header patterns rather than full semantic content.
- **Study notes:** There is an apparent comment typo (`util--limitsinux`) in file header text, likely non-functional but notable for provenance cleanliness.

### `sources/base-system/util-linux/tests/ts/ipcs/limits`
- **Purpose:** Stress-checks limit reporting near high values by temporarily writing max-like kernel IPC SHM tunables and comparing against `ipcs`.
- **Important symbols/config:**
  - `TS_DESC="limits overflow"`.
  - Requires root (`ts_skip_nonroot`) and writable `/proc/sys/kernel/shmall`.
  - Uses `ts_lock "ipcslimits"` to serialize kernel-tunable mutation.
  - Saves original values (`SHM_ORG`), writes `IPCS_LIMITS`, runs `ipcs_limits_check`, restores originals.
- **Dependencies:** harness + `functions.sh`, `bc`, `TS_HELPER_SYSINFO`, `/proc/sys/kernel/*`.
- **Integration role:** High-risk integration/regression test for overflow and unit conversion correctness in `ipcs -m -l`.
- **Risks:** Mutates global kernel settings; interruption before restore could leave altered system state. Lock reduces concurrency risk but not crash risk.
- **Study notes:** Restoration path is explicit and should be preserved in any refactor; this is the most system-invasive test in the group.

### `sources/base-system/util-linux/tests/ts/ipcs/limits2`
- **Purpose:** Baseline (non-mutating) kernel-vs-`ipcs` limit consistency check.
- **Important symbols/config:**
  - `TS_DESC="basic limits"`.
  - Loads shared `functions.sh`, acquires `ts_lock "ipcslimits"`, runs `ipcs_limits_check`.
- **Dependencies:** harness, `bc`, `TS_CMD_IPCS`, `TS_HELPER_SYSINFO`, readable `/proc`.
- **Integration role:** Lightweight counterpart to `limits`; validates normal-state correctness without rewriting kernel tunables.
- **Risks:** Still dependent on current host kernel config and exact `ipcs` output parsing.
- **Study notes:** Good candidate for routine environments where root/system mutation is disallowed.

### `sources/base-system/util-linux/tests/ts/ipcs/mk-rm-msg`
- **Purpose:** End-to-end create/list/remove checks for System V message queues via both ID-based and key-based deletion paths.
- **Important symbols/config:**
  - Uses `ipcmk_output_handler` to normalize dynamic queue IDs.
  - First flow: `ipcmk --queue` -> verify with `ipcs --queues --id` -> remove with `ipcrm -q`.
  - Second flow: `ipcmk -Q` -> derive key from `ipcs -q`+`awk` -> remove with `ipcrm -Q`.
- **Dependencies:** `TS_CMD_IPCMK`, `TS_CMD_IPCS`, `TS_CMD_IPCRM`, `awk`, `grep`, harness functions.
- **Integration role:** Cross-tool integration test confirming object lifecycle compatibility among `ipcmk`, `ipcs`, and `ipcrm`.
- **Risks:** Parsing assumes stable column positions in `ipcs -q`; temporary ID file handling is simple but race-prone if reused outside harness isolation.
- **Study notes:** Demonstrates both identifier types (numeric id vs key) expected by `ipcrm` for queues.

### `sources/base-system/util-linux/tests/ts/ipcs/mk-rm-sem`
- **Purpose:** End-to-end lifecycle checks for semaphore sets, including deletion by id and by key.
- **Important symbols/config:**
  - Creates semaphores with `ipcmk --semaphore <n>`.
  - Verifies existence by checking `ipcs --semaphores --id <id>` output contains `^nsems`.
  - Removes via `ipcrm -s <id>` and `ipcrm --semaphore-key <key>` (key derived from `ipcs --semaphores`).
- **Dependencies:** same core trio (`ipcmk/ipcs/ipcrm`), plus `awk`, `grep`, shared helper.
- **Integration role:** Confirms consistent semaphore metadata/addressing across util-linux IPC tools.
- **Risks:** Header/column assumptions in `awk` extraction; weak semantic assertion (presence of `nsems` line only).
- **Study notes:** Useful as compatibility smoke test; not a deep behavioral validator for semaphore operations.

### `sources/base-system/util-linux/tests/ts/ipcs/mk-rm-shm`
- **Purpose:** End-to-end lifecycle checks for shared memory segments, including ID and key deletion paths.
- **Important symbols/config:**
  - Creates segments with `ipcmk -M <size>`.
  - Verifies via `ipcs -m -i <id>` and extracts `bytes` label using `sed`.
  - Deletes by id (`ipcrm -m`) and by key (`ipcrm -M <key>` with key from `ipcs -m` + `awk`).
- **Dependencies:** `ipcmk/ipcs/ipcrm`, `sed`, `awk`, harness, shared helper.
- **Integration role:** Validates shared-memory object discoverability and removability across utilities.
- **Risks:** Output parsing tied to current `ipcs` formatting/tab structure; checks are shallow (label presence, not full value assertions).
- **Study notes:** Completes the triad with `mk-rm-msg` and `mk-rm-sem`, collectively covering SysV IPC object-type CRUD smoke coverage.

