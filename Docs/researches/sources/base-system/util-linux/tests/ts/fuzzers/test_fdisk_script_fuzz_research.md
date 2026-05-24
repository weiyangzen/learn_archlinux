# Research: sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz

Source group: `group-009427-5f6b44b03bbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz`

- **Purpose**: Wrapper test that runs the `blkid` fuzzer helper under util-linux test harness conventions, captures output/error logs, and limits runtime (`-max_total_time=10`).
- **Important symbols/configuration**:
  - `TS_TOPDIR`, `TS_DESC`: test metadata and harness root discovery.
  - `. "$TS_TOPDIR"/functions.sh`, `ts_init`, `ts_finalize`: common test lifecycle.
  - `TS_HELPER_BLKID_FUZZ`: required helper binary path/name.
  - `ts_get_asan_rt_path` + `LD_PRELOAD`: inject ASan runtime when needed.
  - Working dirs: creates both `${TS_OUTPUT}_workdir` and `${TS_SCRIPT}_files`.
- **Dependencies**:
  - util-linux `tests/ts/functions.sh`.
  - Fuzzer helper binary exposed via `TS_HELPER_BLKID_FUZZ`.
  - Optional ASan runtime resolution support in harness.
- **Integration role**: Bridges generic TS framework and libFuzzer-style helper execution; standardizes logging to `$TS_OUTPUT`/`$TS_ERRLOG` so CI/test runners can evaluate results uniformly.
- **Risks**:
  - Unquoted path expansions in `mkdir -p`/`ts_run` arguments could misbehave if vars contain spaces.
  - Fixed 10s budget may miss deeper fuzz paths.
  - `LD_PRELOAD` prepends ASan runtime globally for this process; can alter behavior if existing preload chain is sensitive.
- **Study notes**:
  - This variant explicitly creates `${TS_SCRIPT}_files`, unlike some sibling scripts.
  - The script itself does not validate fuzzer findings; pass/fail semantics are delegated to helper exit status + harness.

---

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz`

- **Purpose**: Runs the libfdisk script parser fuzzer helper in TS harness with bounded runtime.
- **Important symbols/configuration**:
  - `TS_HELPER_LIBFDISK_SCRIPT_FUZZ` checked via `ts_check_test_command`.
  - ASan preload flow identical to other fuzz tests.
  - Creates `${TS_OUTPUT}_workdir`; passes `${TS_SCRIPT}_files` to helper.
  - `-max_total_time=10`, stdout to `$TS_OUTPUT`, stderr to `$TS_ERRLOG`.
- **Dependencies**:
  - Shared `functions.sh` API.
  - External helper binary/environment variable (`TS_HELPER_LIBFDISK_SCRIPT_FUZZ`).
- **Integration role**: Provides CI-friendly execution wrapper for fuzzing libfdisk script input handling without embedding fuzz logic in shell test itself.
- **Risks**:
  - `${TS_SCRIPT}_files` is passed but not created here; relies on helper/harness behavior.
  - Same quoting/runtime-budget limitations as above.
- **Study notes**:
  - Structural template is near-identical across fuzz scripts, suggesting generated or convention-driven maintenance.

---

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_last_fuzz`

- **Purpose**: Harness wrapper for `last`-related fuzz helper execution.
- **Important symbols/configuration**:
  - `TS_HELPER_LAST_FUZZ` is mandatory.
  - Optional ASan runtime preload through `ts_get_asan_rt_path`.
  - Creates `${TS_OUTPUT}_workdir`; passes `${TS_SCRIPT}_files`.
  - Uses `ts_run ... -max_total_time=10`.
- **Dependencies**:
  - util-linux TS framework functions.
  - Fuzzer helper binary configured in environment/build outputs.
- **Integration role**: Keeps fuzz-helper invocation consistent with other TS tests (init/check/run/finalize, standardized logs).
- **Risks**:
  - Potential missing `${TS_SCRIPT}_files` directory creation in this script.
  - Short execution time can under-sample corpus evolution.
- **Study notes**:
  - Minimal wrapper logic means most behavioral insight must be gathered from helper source and `functions.sh`.

---

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_mount_fuzz`

- **Purpose**: Executes libmount fuzz helper under test-suite controls.
- **Important symbols/configuration**:
  - `TS_HELPER_LIBMOUNT_FUZZ` command gate.
  - ASan runtime discovery/preload pattern reused.
  - Creates `${TS_OUTPUT}_workdir`; passes `${TS_SCRIPT}_files`.
  - Runtime cap: `-max_total_time=10`.
- **Dependencies**:
  - Shared test harness (`functions.sh`).
  - libmount fuzzer helper artifact (`TS_HELPER_LIBMOUNT_FUZZ`).
- **Integration role**: Normalizes libmount fuzz invocation into util-linux TS pipeline and common output channels for automation.
- **Risks**:
  - Same directory/quoting assumptions as sibling scripts.
  - Preload-based sanitizer wiring may hide issues if runtime path lookup fails silently (`[ -n "$ASAN_RT_PATH" ]` only).
- **Study notes**:
  - Strong repetition across these files indicates a reusable fuzz-test contract: helper env var + workdir + corpus/files dir + fixed libFuzzer timebox.

