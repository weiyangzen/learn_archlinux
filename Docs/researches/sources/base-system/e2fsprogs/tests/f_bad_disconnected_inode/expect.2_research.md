# Research: sources/base-system/e2fsprogs/tests/f_bad_disconnected_inode/expect.2

Source group: `group-001602-e9458de18a58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_bad_disconnected_inode/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run against a deliberately corrupted filesystem image.
- **Important symbols/configuration:** Exercises inode flag/mode validation and repair prompts for `ea_inode`, `EXTENTS_FL`, `casefold`, `INLINE_DATA_FL`, invalid `i_file_acl`, invalid mode, missing `/lost+found`, refcount mismatch, and group/block bitmap/count fixes. Ends with `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies:** Depends on `e2fsck` pass flow/output format (`Pass 1..5`) and test harness string matching.
- **Integration role:** Verifies corruption is detected and corrected on first pass, including expected non-zero exit status when modifications occur.
- **Risks:** Output is brittle to wording/order/version/localization changes in `e2fsck`; numeric values are fixture-specific and tightly coupled to the image.
- **Study notes:** This file encodes the “repair-needed” phase of a two-step regression test.

### `sources/base-system/e2fsprogs/tests/f_bad_disconnected_inode/expect.2`
- **Purpose:** Golden output for a second `e2fsck` run after repairs.
- **Important symbols/configuration:** Same `Pass 1..5` structure, no repair prompts, `Exit status is 0`.
- **Dependencies:** Same parser/matcher dependency on stable `e2fsck` output.
- **Integration role:** Confirms idempotence/clean state after first-run fixes.
- **Risks:** Same brittleness to message-format drift; failure can indicate either real regression or harmless text changes.
- **Study notes:** Represents the “post-repair clean check” phase.

### `sources/base-system/e2fsprogs/tests/f_bad_disconnected_inode/image.gz`
- **Purpose:** Compressed filesystem fixture containing the crafted corruption scenario.
- **Important symbols/configuration:** Binary gzip payload; internal structure is not visible from this text view.
- **Dependencies:** Consumed by the test harness and `e2fsck`; expected outputs in `expect.1`/`expect.2` are coupled to its exact contents.
- **Integration role:** Source of deterministic on-disk metadata errors used to validate checker/repair logic.
- **Risks:** Opaque binary fixture is hard to review/diff; accidental regeneration can invalidate expected outputs broadly.
- **Study notes:** To inspect details, decompress and analyze with filesystem tools (`debugfs`, `dumpe2fs`, `e2fsck -n`), then reconcile with expected transcripts.

### `sources/base-system/e2fsprogs/tests/f_bad_disconnected_inode/name`
- **Purpose:** Human-readable test label: “disconnected inode with bad fields”.
- **Important symbols/configuration:** Encodes scenario intent in one line; likely used by the harness for reporting.
- **Dependencies:** Minimal; depends on harness convention for `name` metadata files.
- **Integration role:** Improves diagnostics/readability in test listings and failure output.
- **Risks:** Low technical risk; wording drift can reduce searchability/consistency.
- **Study notes:** Matches the behavior covered by the expect files (connectivity + invalid inode fields).

