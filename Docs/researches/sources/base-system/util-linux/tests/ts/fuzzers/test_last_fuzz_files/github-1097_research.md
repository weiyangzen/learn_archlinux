# Research: sources/base-system/util-linux/tests/ts/fuzzers/test_last_fuzz_files/github-1097

Source group: `group-009432-d3b67646e92b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_last_fuzz_files/github-1097`

**Purpose**  
Seed corpus input for the `last` fuzzer test path. The filename suggests it is tied to a historical GitHub bug/regression (`1097`), but the file itself is raw binary data, not source code.

**Important symbols/configuration**  
- Embedded printable fragments include `systemd-timesync` and `reboot`; most bytes are non-printable/corrupted-looking.
- It is consumed via the test harness directory argument `${TS_SCRIPT}_files` in `tests/ts/fuzzers/test_last_fuzz`.
- Fuzzer runtime in that script is bounded with `-max_total_time=10`.

**Dependencies**  
- Test wiring: `TS_HELPER_LAST_FUZZ` in `tests/commands.sh`.
- Helper binary build: `test_last_fuzz` is compiled from `login-utils/last.c` with `-DFUZZ_TARGET` and linked to `$(LIB_FUZZING_ENGINE)` in `login-utils/Makemodule.am`.
- Execution path: `LLVMFuzzerTestOneInput` (in `last.c`) writes input bytes to a temp file and calls `process_wtmp_file(...)`.

**Integration role**  
- This file is part of the on-disk fuzz corpus used by the repository test suite (`tests/ts/fuzzers/test_last_fuzz`), helping exercise `last`’s utmp/wtmp parsing on malformed or adversarial records.

**Risks**  
- Corpus effectiveness is architecture/ABI sensitive because parsing depends on `sizeof(struct utmpx)`.
- Binary-only fixture has low readability/maintainability; intent must be inferred from filename/history.
- Time-limited fuzz run (`10s`) may miss deep paths unless corpus quality remains high.

**Study notes**  
- Treat as fixture, not editable logic.
- For analysis, use byte/strings inspection (`xxd`, `strings`) and correlate with `FUZZ_TARGET` code in `login-utils/last.c`.
- If future regressions appear, add minimized reproducer files alongside this one using the same naming convention.

