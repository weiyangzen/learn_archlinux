# Research: sources/base-system/e2fsprogs/tests/f_pre_1970_date_encoding/script

Source group: `group-001769-7b1b9ad5dd76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/e2fsprogs/tests/f_pre_1970_date_encoding/expect](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_pre_1970_date_encoding/expect)
- Purpose: Golden output for timestamp encoding/repair behavior, used by `cmp` against runtime-collected `stat` data.
- Important symbols/configuration: Verifies four inode times (`ctime`, `atime`, `mtime`, `crtime`) in `hex_seconds:extra_bits` form for files named by target year.
- Dependencies: Coupled to `debugfs stat` output format after `sed 's/ --.*//'` normalization.
- Integration role: Encodes expected pre-fsck, post-fsck, and post-cutoff behavior so regressions in e2fsck timestamp handling are caught.
- Risks: Brittle to formatting changes in `debugfs`; any output prefix/spacing changes can fail test despite correct semantics.
- Study notes: Repeated `year-1909` blocks correspond to different phases and platform branches (`SIZEOF_TIME_T` path), not duplicate mistakes.

## [sources/base-system/e2fsprogs/tests/f_pre_1970_date_encoding/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_pre_1970_date_encoding/name)
- Purpose: Human-readable test description string.
- Important symbols/configuration: `correct mis-encoded pre-1970 dates`.
- Dependencies: Read by the test harness as `test_description`.
- Integration role: Appears in pass/fail/skipped messages for this case.
- Risks: Minimal; only affects reporting clarity.
- Study notes: Confirms test intent is targeted repair of legacy pre-1970 xtime encoding.

## [sources/base-system/e2fsprogs/tests/f_pre_1970_date_encoding/script](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_pre_1970_date_encoding/script)
- Purpose: End-to-end regression test that crafts specific inode timestamp encodings, runs `e2fsck`, and checks whether only intended repairs happen.
- Important symbols/configuration: `create_file_with_xtime_and_extra`, `get_file_xtime_and_extra`, `FSCK_OPT=-yf`, `E2FSCK_TIME` overrides (`1386393539`, `9270393539`), `SIZEOF_TIME_T` gate for 32/64-bit behavior.
- Dependencies: Harness vars (`DEBUGFS_EXE`, `DEBUGFS`, `MKE2FS`, `FSCK`, `TMPFILE`, `EGREP`, `DIFF_OPTS`, etc.), external tools (`debugfs`, `mke2fs`, `e2fsck`, `sed`, `cmp`, `diff`).
- Integration role: Validates compatibility logic for old pre-1970 mis-encoding (`extra=3`), correctness for already-valid encodings (`1979/2039/2139`), and “do not repair” behavior past the documented cutoff era on 64-bit `time_t`.
- Risks: High sensitivity to tool output format and time-handling assumptions; branch behavior differs by platform word size. Minor script issue: `rm -f TMPFILE.sav` likely intended `rm -f $TMPFILE.sav`.
- Study notes: The test intentionally creates an invalid pre-1970 encoding that maps to a far-future timestamp, then verifies e2fsck canonicalizes it only when policy says it should.

