# Research: sources/base-system/util-linux/tests/ts/liblastlog2/pam_lastlog2_output

Source group: `group-009449-938b61c42b51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/liblastlog2/dlopen`
- **Purpose:** Wrapper test that verifies `liblastlog2.so` is runtime-loadable via helper `test_lastlog2_dlopen` (`dlopen()` smoke test).
- **Important symbols/config:** Uses `TS_DESC="dlopen"`, `ts_init`, `ts_check_test_command`, `ts_failed`, `ts_finalize`. Relies on harness-provided `top_builddir` (SC2154 suppressed intentionally).
- **Dependencies:** `tests/functions.sh` + `tests/commands.sh` (`TS_HELPER_LIBLASTLOG2_DLOPEN`), built `liblastlog2.so`, helper binary.
- **Integration role:** Bridges build-system layout differences:
  - Meson path: `${top_builddir}/liblastlog2/liblastlog2.so`
  - Autotools path: `${top_builddir}/.libs/liblastlog2.so`
- **Risks:** Path heuristic is brittle if Meson output layout changes; script hardcodes `.so` name (Linux-centric); no local cleanup needed but failure depends on dynamic linker environment.
- **Study notes:** Helper C test tries direct path then `./path` fallback; this script suppresses helper output and only checks exit status.

### FILE: `sources/base-system/util-linux/tests/ts/liblastlog2/pam_lastlog2_output`
- **Purpose:** Validates PAM-style “Last login …” formatting behavior through helper `test_lastlog2_pam_lastlog2_output`.
- **Important symbols/config:** Exports `TZ=UTC` for deterministic time-string comparison; deletes `pam_lastlog2-output.db` after run.
- **Dependencies:** Harness lifecycle functions, helper mapping `TS_HELPER_LIBLASTLOG2_PAM_LASTLOG2_OUTPUT`, SQLite-backed liblastlog2 behavior.
- **Integration role:** Regression guard for string formatting semantics used by `pam_lastlog2` flow, not just raw DB I/O.
- **Risks:** Cleanup uses plain `rm` (no `-f`), so unexpected missing file can itself fail the shell step; test determinism depends on timezone override being respected.
- **Study notes:** Underlying helper writes fixed timestamp and expects exact UTC sentence; strong behavior lock for user-visible output.

### FILE: `sources/base-system/util-linux/tests/ts/liblastlog2/remove_entry`
- **Purpose:** Exercises delete semantics (`ll2_remove_entry`) and verifies deleted user cannot be read.
- **Important symbols/config:** Calls `TS_HELPER_LIBLASTLOG2_REMOVE_ENTRY`; removes `tst-delete-user.db`.
- **Dependencies:** Test harness + helper binary + liblastlog2 DB operations.
- **Integration role:** Guards correctness of entry lifecycle (write -> delete -> read fail), important for account cleanup paths.
- **Risks:** `rm tst-delete-user.db` is unconditional/non-`-f`; this shell test only checks helper exit code, so fine-grained diagnostics stay in helper stderr.
- **Study notes:** Helper expects read-after-delete failure as success condition (negative-path correctness).

### FILE: `sources/base-system/util-linux/tests/ts/liblastlog2/rename_user`
- **Purpose:** Verifies `ll2_rename_user` behavior: old username should disappear, new username should preserve prior data.
- **Important symbols/config:** Uses `TS_HELPER_LIBLASTLOG2_RENAME_USER`; cleans `tst-rename-user.db`.
- **Dependencies:** Harness command discovery, helper binary, liblastlog2 rename/read APIs.
- **Integration role:** Protects migration scenarios where account names change without losing lastlog metadata.
- **Risks:** Similar cleanup fragility (`rm` without `-f`); shell wrapper does not assert stdout/stderr content, only return code.
- **Study notes:** Helper checks both negative read (old user) and positive read (new user with same tty/rhost/service), giving decent semantic coverage.

### FILE: `sources/base-system/util-linux/tests/ts/liblastlog2/sqlite3_time`
- **Purpose:** Y2038-adjacent persistence test for very large `int64_t` timestamps through SQLite storage.
- **Important symbols/config:** Uses `TS_HELPER_LIBLASTLOG2_Y2038_SQLITE2_TIME` (name has `SQLITE2` typo, maps to `test_lastlog2_y2038_sqlite3_time`), removes `y2038-sqlite3-time.db`.
- **Dependencies:** Harness + helper + liblastlog2/SQLite integer time handling.
- **Integration role:** Ensures write/read round-trip of near-`INT64_MAX` time values remains exact.
- **Risks:** Variable naming inconsistency (`SQLITE2` vs sqlite3) can confuse maintenance/grepping; output discarded so only exit-code signal is retained.
- **Study notes:** Helper writes `INT64_MAX - 1000`, reads back, and hard-fails on mismatch.

### FILE: `sources/base-system/util-linux/tests/ts/liblastlog2/write_read_user`
- **Purpose:** Broad write/read matrix test for multiple nullable field combinations and missing-DB `errno` behavior.
- **Important symbols/config:** Uses `TS_HELPER_LIBLASTLOG2_WRITE_READ_USER`; redirects stdout to `TS_OUTPUT`, stderr to `TS_ERRLOG`; removes `tst-write-read-user.db`.
- **Dependencies:** Harness diff machinery (`ts_finalize` compares captured logs), helper binary, liblastlog2 API contract.
- **Integration role:** Core functional coverage for normal and edge argument combinations (`tty/rhost/service` nullability, time values, ENOENT handling).
- **Risks:** Cleanup still unconditional `rm`; because this one captures outputs, changes in helper messaging can cause diff failures even with correct behavior.
- **Study notes:** Stronger than other wrappers because it preserves command output for harness comparison rather than discarding it.

### FILE: `sources/base-system/util-linux/tests/ts/liblastlog2/y2038_ll2_read_all`
- **Purpose:** Validates `ll2_read_all` callback path with large timestamp (`3*INT32_MAX`) and missing-file `errno` handling.
- **Important symbols/config:** Uses `TS_HELPER_LIBLASTLOG2_Y2038_LL2_READ_ALL`; redirects stdout to `/dev/null`, appends stderr to `TS_OUTPUT`; cleanup via `rm -f y2038-ll2_read_all.db`.
- **Dependencies:** Harness + helper + liblastlog2 iteration callback semantics.
- **Integration role:** Covers bulk-read interface (not just single-entry reads) under Y2038-style large-time inputs.
- **Risks:** Mixing stderr into `TS_OUTPUT` is unusual and can obscure stream intent; callback-based helper exits directly on mismatch, so diagnosis is helper-driven.
- **Study notes:** This is the only wrapper here using `rm -f`, making cleanup more resilient than neighboring scripts.

