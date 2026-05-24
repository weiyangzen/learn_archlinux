# Research: sources/base-system/e2fsprogs/tests/f_fast_symlink_extents/expect.1

Source group: `group-001701-b2c3eb82a5b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_fast_symlink_extents/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run on this corrupted fixture.
- **Important symbols/config:** Contains `Fast symlink 13 has EXTENT_FL set.  Clear? yes`, then `***** FILE SYSTEM WAS MODIFIED *****`, and `Exit status is 1`.
- **Dependencies:** Coupled to `e2fsck` diagnostic text, pass ordering (`Pass 1..5`), and the test harness behavior described in `tests/README`/`test_one`.
- **Integration role:** Proves `e2fsck` detects and repairs the invalid fast-symlink + extent-flag state on first pass.
- **Risks:** Very output-fragile; minor wording/format/localization changes in `e2fsck` can fail the test even if behavior is correct.
- **Study notes:** Inode `13` is the targeted object; this file documents expected remediation prompt/decision (`Clear? yes`) and repaired-on-first-run semantics.

### `sources/base-system/e2fsprogs/tests/f_fast_symlink_extents/expect.2`
- **Purpose:** Golden output for the second `e2fsck` run after repair.
- **Important symbols/config:** No corruption message, no “modified” banner, and `Exit status is 0`.
- **Dependencies:** Same harness/text matching constraints as `expect.1`.
- **Integration role:** Verifies idempotence/clean-state after first repair (regression guard against incomplete fixes).
- **Risks:** Also text-fragile; block/file summary numbers must remain stable for this fixture.
- **Study notes:** The pair `expect.1` + `expect.2` encodes the core invariant: first run fixes (`1`), second run clean (`0`).

### `sources/base-system/e2fsprogs/tests/f_fast_symlink_extents/image.gz`
- **Purpose:** Compressed filesystem fixture that reproduces the bug condition under test.
- **Important symbols/config:** Binary asset (`gzip`), original filename `image`, uncompressed size `102400` bytes (100 KiB).
- **Dependencies:** Consumed by `test_one`/`test_script` pipeline which runs `e2fsck` twice and compares against `expect.*`.
- **Integration role:** Ground-truth repro input for this regression case; all expected output files are derived from this exact image.
- **Risks:** Opaque binary artifact; hard to review/diff semantically, and easy to invalidate expectations if regenerated with any metadata/content drift.
- **Study notes:** If behavior changes, regenerate `expect.1/expect.2` from this image before assuming a regression in checker logic.

### `sources/base-system/e2fsprogs/tests/f_fast_symlink_extents/name`
- **Purpose:** Human-readable testcase label: `fast symlink with extents flag set`.
- **Important symbols/config:** Plain-text descriptor only.
- **Dependencies:** Test harness/reporting conventions that read `name` files from testcase directories.
- **Integration role:** Documents intent of the fixture and improves failure triage readability.
- **Risks:** Low technical risk; stale wording can mislead if fixture intent changes.
- **Study notes:** Keep this aligned with the specific invariant validated by `expect.1`/`expect.2` (`EXTENT_FL` on a fast symlink is invalid and must be cleared).

