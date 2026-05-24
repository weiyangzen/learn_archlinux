# Research: sources/base-system/e2fsprogs/tests/f_holedir3/image.gz

Source group: `group-001713-ae6d7eff1fb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_holedir3/expect.1`

- **Purpose:** Golden output for the first `e2fsck` run on a deliberately corrupted ext filesystem image.
- **Important symbols/configuration:** Encodes two required repairs in Pass 1:
  - `Directory inode 12 block 5 should be at block 2. Fix? yes`
  - `Inode 12, i_size is 6144, should be 3072. Fix? yes`
  It also requires `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies:** Compared by `tests/run_e2fsck` via `cmp/diff` after output filtering (`filter.sed`); test uses default `f_script` path.
- **Integration role:** Verifies repair behavior for “directory holes + zero/incorrect size” corruption class; confirms first pass performs mutation.
- **Risks:** Very exact text match can be brittle if `e2fsck` wording/order changes; localization must stay `LC_ALL=C` (handled by harness).
- **Study notes:** Focus on inode `12` semantics and why logical dir size should be `3072` while on-disk reported `6144`; this is the core regression signal.

## FILE: `sources/base-system/e2fsprogs/tests/f_holedir3/expect.2`

- **Purpose:** Golden output for the second `e2fsck` run after repairs.
- **Important symbols/configuration:** Same 5-pass structure, no fix prompts, no “modified” banner, and `Exit status is 0`.
- **Dependencies:** Consumed by `run_e2fsck` as `EXP2`; compared against second pass log (`OUT2`).
- **Integration role:** Idempotence check: once repaired, filesystem must be clean on re-check.
- **Risks:** If first-pass repair behavior changes, this file can fail indirectly even if second-pass logic is correct.
- **Study notes:** Treat `expect.1` + `expect.2` as a pair validating “repair then clean” lifecycle, not standalone outputs.

## FILE: `sources/base-system/e2fsprogs/tests/f_holedir3/image.gz`

- **Purpose:** Compressed test fixture containing the corrupted filesystem image under test.
- **Important symbols/configuration:** Gzip artifact, compressed size `3700` bytes, uncompressed size `2097152` bytes (2 MiB).
- **Dependencies:** Decompressed by `run_e2fsck` into temporary file before invoking `$FSCK` (`-yf` by default).
- **Integration role:** Provides reproducible on-disk state that triggers the exact directory/inode inconsistencies validated by `expect.*`.
- **Risks:** Binary fixture is opaque in review; corruption details are implicit, so maintainers rely heavily on expected logs for intent.
- **Study notes:** If deeper analysis is needed, unpack and inspect with `debugfs`/`dumpe2fs` to map inode 12 layout to expected fixes.

## FILE: `sources/base-system/e2fsprogs/tests/f_holedir3/name`

- **Purpose:** Human-readable test description used by test runner output.
- **Important symbols/configuration:** Text: `real directories with holes and zero i_size`.
- **Dependencies:** Loaded by `test_one.in` as `test_description`.
- **Integration role:** Documents scenario intent for this fixture-only test directory.
- **Risks:** Slight mismatch with `expect.1` wording (shows wrong/nonzero `i_size` being corrected) can cause interpretation ambiguity.
- **Study notes:** Keep this string aligned with actual corruption pattern shown in `expect.1` to reduce future confusion.

