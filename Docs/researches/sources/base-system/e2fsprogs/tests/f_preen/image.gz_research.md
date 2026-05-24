# Research: sources/base-system/e2fsprogs/tests/f_preen/image.gz

Source group: `group-001770-a725e6a4be98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_preen/expect.1`

- **Purpose:** Golden output for the first `e2fsck` run in preen mode.
- **Important symbols/config:** Encodes expected diagnostic text about trying `-b 8193` and the fatal preen stop: `UNEXPECTED INCONSISTENCY; RUN fsck MANUALLY.` with **exit status 4**.
- **Dependencies:** Compared by `tests/run_e2fsck` (`cmp/diff`) against `OUT1` after `filter.sed` normalization.
- **Integration role:** Verifies that `-p` does **not** auto-repair this corruption and instead fails safely.
- **Risks:** Very output-string-sensitive; upstream message wording/format changes can fail test despite correct behavior.
- **Study notes:** Captures the intended safety behavior of preen mode on structural metadata corruption.

## FILE: `sources/base-system/e2fsprogs/tests/f_preen/expect.2`

- **Purpose:** Golden output for the second recovery run.
- **Important symbols/config:** Expects full 5-pass check, many `Fix? yes` repairs, filesystem-modified banner, and **exit status 1**.
- **Dependencies:** Driven by `SECOND_FSCK_OPT` in script; validated as `OUT2` by `run_e2fsck`.
- **Integration role:** Confirms recovery succeeds when forcing fixes and using backup superblock path (`-b 8193`).
- **Risks:** Also brittle to textual/stat formatting changes (counts, percentages, prompt text).
- **Study notes:** Complements `expect.1`: first pass must refuse risky auto-fix; second pass must repair and converge.

## FILE: `sources/base-system/e2fsprogs/tests/f_preen/image.gz`

- **Purpose:** Corrupted filesystem fixture used by the test.
- **Important symbols/config:** Binary gzip payload (`image.gz`), compressed size ~155,743 bytes, uncompressed size 8,704,000 bytes (per `gzip -l`).
- **Dependencies:** Decompressed by `run_e2fsck` into `$TMPFILE` unless `SKIP_GUNZIP=true`; consumed by `e2fsck`.
- **Integration role:** Provides the specific corruption scenario that should trigger preen abort then backup-superblock-based repair.
- **Risks:** Opaque binary fixture; hard to review semantically, easy to accidentally replace/corrupt. Portability can depend on exact image bytes.
- **Study notes:** Treat as immutable test vector; if behavior changes, inspect via `debugfs/dumpe2fs` rather than editing blindly.

## FILE: `sources/base-system/e2fsprogs/tests/f_preen/name`

- **Purpose:** Human-readable test description.
- **Important symbols/config:** Text: `preen shouldn't destroy backup superblocks`.
- **Dependencies:** Used by test harness/reporting tooling for readable status output.
- **Integration role:** Documents the regression intent at a glance.
- **Risks:** If stale, can mislead maintainers about actual assertions.
- **Study notes:** Matches the two-phase flow: preen abort + backup-superblock-preserving repair.

## FILE: `sources/base-system/e2fsprogs/tests/f_preen/script`

- **Purpose:** Test driver configuration for this case.
- **Important symbols/config:**
  - `FSCK_OPT=-pf` (first pass: preen, force)
  - `SECOND_FSCK_OPT=-yfb8193` (second pass: answer yes, force, use backup superblock at block 8193)
  - `. $cmd_dir/run_e2fsck` to execute common harness logic.
- **Dependencies:** `run_e2fsck`, `e2fsck` binary (`$FSCK`), fixture image, `expect.1/expect.2`, `filter.sed`.
- **Integration role:** Binds fixture + expected logs into the standard e2fsprogs test framework.
- **Risks:** Option semantics are subtle; changing order/flags can alter exit codes and expected messages.
- **Study notes:** This is a canonical “unsafe in preen, recover in manual/forced mode” regression pattern.

