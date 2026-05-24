# Research: sources/base-system/util-linux/liblastlog2/src/tests/tst_pam_lastlog2_output.c

Source group: `group-009258-50b068d3d524`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/liblastlog2/src/tests/tst_dlopen.c`
- **Purpose:** Smoke test utility to verify whether shared objects can be loaded with `dlopen()` (direct path first, then `./` fallback).
- **Important symbols/config:** `main()`, `dlopen(..., RTLD_NOW)`, `dlerror()`, `stat()`, `PATH_MAX` buffer for `"./%s"` fallback.
- **Dependencies:** libc (`stdio`, `limits.h`, `sys/stat.h`) and dynamic loader API (`dlfcn.h`); includes project header `c.h`.
- **Integration role:** Build/test helper for runtime linkability checks, likely used in test harnesses where module loading must succeed before deeper tests.
- **Risks:** No `dlclose()` calls (acceptable for short-lived test process); fallback only checks current directory form; error reporting is first-failure exit.
- **Study notes:** Confirms environment/linker readiness rather than library logic correctness.

### `sources/base-system/util-linux/liblastlog2/src/tests/tst_pam_lastlog2_output.c`
- **Purpose:** Validates that stored lastlog2 data formats into the same user-facing string shape as `pam_lastlog2`.
- **Important symbols/config:** `expected` fixed output string, `login_time=1678691621`, DB file `pam_lastlog2-output.db`, `ll2_write_entry`, `ll2_read_entry`, `localtime_r`, `strftime(" %a %b %e %H:%M:%S %Z %Y")`, `asprintf`.
- **Dependencies:** Internal API via `lastlog2P.h`, libc time/string/memory routines.
- **Integration role:** Regression test for presentation-level compatibility of PAM last-login message composition.
- **Risks:** Timezone/locale sensitivity (`localtime_r` + `%a/%b/%Z`) can make exact-string compare flaky unless test environment is pinned (expected string is UTC/English).
- **Study notes:** Good example of end-to-end write/read/format path; also demonstrates 32-bit `time_t` conversion note (`int64_t` -> `time_t`).

### `sources/base-system/util-linux/liblastlog2/src/tests/tst_remove_entry.c`
- **Purpose:** Verifies delete semantics: write entry, remove it, ensure subsequent read fails.
- **Important symbols/config:** DB file `tst-delete-user.db`; APIs `ll2_write_entry`, `ll2_remove_entry`, `ll2_read_entry`; user key `"user"`.
- **Dependencies:** Public header `lastlog2.h` (not private `lastlog2P.h`), libc time/stdio/stdlib/string.
- **Integration role:** Confirms basic lifecycle behavior of public API, especially negative read after deletion.
- **Risks:** Does not assert specific error code/message for “not found”; only checks read failure boolean path.
- **Study notes:** Useful baseline for API consumers expecting hard delete behavior.

### `sources/base-system/util-linux/liblastlog2/src/tests/tst_rename_user.c`
- **Purpose:** Verifies rename/move of user key preserves payload and invalidates old key.
- **Important symbols/config:** DB file `tst-rename-user.db`; `ll2_rename_user(context, "user", "new", ...)`; post-rename checks on `tty/rhost/service`.
- **Dependencies:** Private header `lastlog2P.h`; libc time/string/memory.
- **Integration role:** Tests data migration semantics for account rename workflows.
- **Risks:** If payload mismatch is detected, code prints error but does not fail (`return 1` missing after mismatch message).
- **Study notes:** Good for verifying key-rename behavior, but assertion strength is weaker than other tests.

### `sources/base-system/util-linux/liblastlog2/src/tests/tst_write_read_user.c`
- **Purpose:** Matrix-style read/write validation across combinations of nullable fields and one missing-file errno check.
- **Important symbols/config:** Helper `test_args(...)`; DB `tst-write-read-user.db`; users `user1`..`user5`; checks `errno == ENOENT` using context `"no_file"`.
- **Dependencies:** Private API `lastlog2P.h`; libc (`errno.h`, time/string/stdio/stdlib).
- **Integration role:** Core coverage of serialization/deserialization behavior for optional columns (`tty`, `rhost`, `service`) and absent DB handling.
- **Risks:** Diagnostic messages for tty/rhost/service appear argument-swapped (`got`/`expect` labels reversed), which can confuse debugging; comments mention rename though file is write/read focused.
- **Study notes:** Strongest functional coverage among listed tests; helper pattern is reusable for adding new field combinations.

### `sources/base-system/util-linux/liblastlog2/src/tests/tst_y2038_ll2_read_all.c`
- **Purpose:** Validates large timestamp handling (`3*INT32_MAX`) through callback-based `ll2_read_all`, plus missing-file `ENOENT` path.
- **Important symbols/config:** `BIG_TIME_VALUE ((int64_t)3*INT32_MAX)`; callback `check_y2038`; DB `y2038-ll2_read_all.db`; explicit `remove(context->lastlog2_path)` before/after.
- **Dependencies:** Private API `lastlog2P.h`; libc time/stdint/errno/string.
- **Integration role:** Exercises iterator/callback path (not just direct read) for post-2038 safety.
- **Risks:** Callback rhost check appears incorrect: it checks global `rhost != NULL` instead of validating `res_rhost`, so null-rhost assertion is effectively skipped.
- **Study notes:** Important for ABI/data-model confidence on 32-bit-adjacent boundaries and callback traversal behavior.

### `sources/base-system/util-linux/liblastlog2/src/tests/tst_y2038_sqlite3_time.c`
- **Purpose:** Stress-tests max-range timestamp storage/readback near `INT64_MAX`.
- **Important symbols/config:** `BIG_TIME_VALUE (INT64_MAX - 1000)`; DB `y2038-sqlite3-time.db`; APIs `ll2_write_entry` and `ll2_read_entry`.
- **Dependencies:** Private API `lastlog2P.h`; libc time/stdint/stdio/stdlib.
- **Integration role:** Verifies backend (notably sqlite-backed storage implied by filename) preserves 64-bit time values without truncation.
- **Risks:** Single-record happy path only; does not probe overflow boundaries beyond chosen value or multi-record interactions.
- **Study notes:** Complements `tst_y2038_ll2_read_all.c` by validating direct read path at extreme high timestamp range.

