# Research: sources/base-system/e2fsprogs/tests/f_convert_bmap/expect.2

Source group: `group-001638-e58ad310e7be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/e2fsprogs/tests/f_convert_bmap/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_convert_bmap/expect.1)
- **Purpose:** Golden output for the first fsck pass after enabling extents and running `e2fsck -E bmap2extent`; captures pre-conversion inode layout and conversion activity.
- **Important symbols/configuration:** Shows `debugfs stat /a` with mixed block mapping (`IND`, `DIND`) before conversion, then fsck phases including `Pass 1E: Optimizing extent trees`, plus `FILE SYSTEM WAS MODIFIED`.
- **Dependencies:** Output format depends on `debugfs`, `tune2fs`, `e2fsck`, and the test harness filter (`filter.sed`) normalizing volatile fields.
- **Integration role:** Compared against `$OUT1` by the script to validate that conversion was actually performed and reported as a modification.
- **Risks:** Sensitive to output format drift across e2fsprogs versions; if filter rules miss changing text, test can fail spuriously.
- **Study notes:** Key assertion is behavioral: first run must detect/perform conversion, not just exit 0.

## [sources/base-system/e2fsprogs/tests/f_convert_bmap/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_convert_bmap/expect.2)
- **Purpose:** Golden output for the second fsck pass, verifying post-conversion filesystem is clean and file `/a` is extent-based.
- **Important symbols/configuration:** No `Pass 1E`/modification message; `debugfs ex /a` shows one contiguous extent `0-511 -> 1025-1536`.
- **Dependencies:** Same tools as pass 1; relies on `debugfs ex` command output stability.
- **Integration role:** Compared against `$OUT2` to confirm idempotence and successful final layout.
- **Risks:** Extent display formatting/version changes can break comparison despite correct behavior.
- **Study notes:** This file is the “steady-state” proof: second fsck should be non-modifying and extent map should collapse to one range.

## [sources/base-system/e2fsprogs/tests/f_convert_bmap/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_convert_bmap/image.gz)
- **Purpose:** Compressed filesystem fixture used as test input image.
- **Important symbols/configuration:** Consumed via `gunzip < $IMAGE > $TMPFILE` unless `SKIP_GUNZIP=true`.
- **Dependencies:** Requires `gunzip`; content is opaque in this view, but script behavior implies an ext filesystem image containing `/a`.
- **Integration role:** Provides deterministic starting state for conversion test.
- **Risks:** Binary fixture can become incompatible with changed test assumptions or newer tooling; hard to diff/review.
- **Study notes:** If test semantics change, regenerate fixture and both expect files together to keep contract aligned.

## [sources/base-system/e2fsprogs/tests/f_convert_bmap/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_convert_bmap/name)
- **Purpose:** Human-readable test label: “convert blockmap file to extents file”.
- **Important symbols/configuration:** Single-line metadata consumed by the broader test framework.
- **Dependencies:** None beyond harness conventions.
- **Integration role:** Documents intent in listings/reports.
- **Risks:** Minimal; stale wording can mislead if test behavior evolves.
- **Study notes:** Keep this synchronized with actual assertions (`bmap2extent` conversion + post-check).

## [sources/base-system/e2fsprogs/tests/f_convert_bmap/script](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_convert_bmap/script)
- **Purpose:** End-to-end harness: prepare image, run conversion workflow, capture/normalize logs, compare with expected outputs, emit pass/fail artifacts.
- **Important symbols/configuration:** Environment-driven knobs: `IMAGE`, `FSCK_OPT`, `SECOND_FSCK_OPT`, `OUT1/OUT2`, `EXP1/EXP2`, `SKIP_GUNZIP`, `SKIP_VERIFY`, `ONE_PASS_ONLY`, `PASS_ZERO`, `PREP_CMD`, `AFTER_CMD`, `SKIP_CLEANUP`.
- **Dependencies:** `gunzip`, `debugfs`, `tune2fs`, `e2fsck` (`$FSCK`), `sed`, `cmp`, `diff`, and framework vars like `test_dir`, `cmd_dir`, `TMPFILE`.
- **Integration role:** Core executor for this case within e2fsprogs tests; enforces two-phase contract (conversion run + clean verification run).
- **Risks:** Heavy use of unquoted variables and `eval` (`PREP_CMD`/`AFTER_CMD`) can cause shell-splitting/injection issues; brittle strict text diffs; cleanup/unset logic can hide debugging context.
- **Study notes:** The test’s real assertions are structural, not just exit codes: first pass must modify (`bmap2extent` path), second pass must be clean and show extent mapping for `/a`.

