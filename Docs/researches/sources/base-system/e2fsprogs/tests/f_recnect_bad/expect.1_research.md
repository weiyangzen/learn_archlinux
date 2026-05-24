# Research: sources/base-system/e2fsprogs/tests/f_recnect_bad/expect.1

Source group: `group-001779-e55da5f6d2a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_recnect_bad/expect.1`
- **Purpose:** Golden output for the **first** `e2fsck` pass on the corrupted fixture, where repairs are expected.
- **Important symbols/configuration:** Captures pass-by-pass diagnostics (`Pass 1..5`), specific inode/path repairs, and ends with `FILE SYSTEM WAS MODIFIED` plus `Exit status is 1`.
- **Dependencies:** Used by `tests/run_e2fsck` as `EXP1` (or `expect.1.gz` equivalent) and compared against filtered runtime output.
- **Integration role:** Verifies this scenario actually exercises reconnect-and-repair behavior (bad inode metadata, directory reconnect to `/lost+found`, refcount/group summary fixes).
- **Risks:** Highly brittle to message wording/order/inode numbering changes across `e2fsck` versions; any output-format drift can fail test even if behavior is still correct.
- **Study notes:** Good map of what this regression is asserting: repair path must be taken on pass 1 and return nonzero status because mutations occurred.

### FILE: `sources/base-system/e2fsprogs/tests/f_recnect_bad/expect.2`
- **Purpose:** Golden output for the **second** `e2fsck` pass after repair, where no further fixes should be needed.
- **Important symbols/configuration:** Only pass headers + filesystem summary; ends with `Exit status is 0`.
- **Dependencies:** Used by `tests/run_e2fsck` as `EXP2`; compared to second run output unless one-pass mode is enabled.
- **Integration role:** Enforces idempotence/cleanliness after first repair pass.
- **Risks:** Also output-fragile; summary counts must remain exactly aligned with fixture layout.
- **Study notes:** Pairing `expect.1` + `expect.2` encodes the full repair lifecycle: “dirty and fixed” then “clean and stable”.

### FILE: `sources/base-system/e2fsprogs/tests/f_recnect_bad/image.gz`
- **Purpose:** Compressed filesystem image fixture that reproduces this corruption case.
- **Important symbols/configuration:** `file` reports gzip-compressed data, original name `image`, original size `102400` bytes (100 KiB), matching the `...26/100 blocks` scale in expected logs.
- **Dependencies:** Default `f_` test flow uses `tests/defaults/f_script` -> `tests/run_e2fsck`, which gunzips this into `$TMPFILE` before running `e2fsck`.
- **Integration role:** Source of truth for the on-disk corruption pattern that should trigger reconnect/bad-inode repair behavior.
- **Risks:** Binary fixture is opaque in code review; behavior can be tightly coupled to specific checker semantics, so regenerating it can unintentionally change test meaning.
- **Study notes:** Deep inspection requires ext tooling (`e2fsck -fn`, `debugfs`, `dumpe2fs`) rather than text diff.

### FILE: `sources/base-system/e2fsprogs/tests/f_recnect_bad/name`
- **Purpose:** Human-readable test description string: `reconnecting bad inode`.
- **Important symbols/configuration:** Single-line metadata consumed by test harness as `test_description`.
- **Dependencies:** `tests/test_one.in` reads `$test_dir/name` and includes it in `ok/failed/skipped` status lines.
- **Integration role:** Improves report readability; does not affect fsck mechanics or pass/fail logic beyond displayed labeling.
- **Risks:** Minimal functional risk; wording drift can impact grepability and triage clarity.
- **Study notes:** Directory name uses `recnect` spelling while description uses “reconnecting”; worth remembering when searching history/logs.

