# Research: sources/base-system/e2fsprogs/tests/f_emptydir/expect.2

Source group: `group-001679-43edc3ad2b34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_emptydir/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run on the crafted `f_emptydir` image, where corruption is detected and repaired.
- **Important symbols/configuration:** `Pass 1..5` phase markers; inode-specific diagnostic (`Inode 12, i_size is 1024, should be 0`); directory block allocation fix for inode `12`; group/global free block recount mismatch (`957` vs `956`); `***** FILE SYSTEM WAS MODIFIED *****`; `Exit status is 1`.
- **Dependencies:** Coupled to `e2fsck` message text/ordering and to the exact on-disk corruption in `image.gz`.
- **Integration role:** Regression oracle asserting that first-pass repair behavior is triggered and reported correctly.
- **Risks:** Fragile against diagnostic wording/output formatting changes, locale differences, or changed non-contiguity stats from allocator behavior.
- **Study notes:** This fixture encodes a two-step repair flow: structural inode/dir fixes plus summary recount correction, with non-zero exit indicating modifications were required.

### `sources/base-system/e2fsprogs/tests/f_emptydir/expect.2`
- **Purpose:** Golden output for a second `e2fsck` run after repairs, confirming clean-state convergence.
- **Important symbols/configuration:** Same `Pass 1..5` progression but no fix prompts; final filesystem summary only; `Exit status is 0`.
- **Dependencies:** Depends on the first run having applied fixes exactly as expected and on stable output formatting.
- **Integration role:** Verifies idempotence: once repaired, rechecking should produce no further modifications.
- **Risks:** Same string-fragility as `expect.1`; non-contiguous percentage (`16.7%`) may shift if layout behavior changes.
- **Study notes:** Together with `expect.1`, this forms a before/after contract: “repair-needed then clean”.

### `sources/base-system/e2fsprogs/tests/f_emptydir/image.gz`
- **Purpose:** Compressed test filesystem image used as the corruption fixture for this regression.
- **Important symbols/configuration:** Binary gzip payload; no human-readable metadata in this view.
- **Dependencies:** Consumed by the test harness plus `e2fsck`/libext2fs parsing and repair logic.
- **Integration role:** Provides deterministic on-disk state that reproduces the empty-directory/block-0 edge case.
- **Risks:** Opaque binary makes intent hard to audit; accidental regeneration can silently alter expected outputs.
- **Study notes:** To deepen analysis, decompress/mount or inspect with ext tools in a controlled environment; current snippet alone only confirms it is a gzipped fixture blob.

### `sources/base-system/e2fsprogs/tests/f_emptydir/name`
- **Purpose:** Short human-readable test intent/bug title.
- **Important symbols/configuration:** Text: `always iterate dir block 0 or e2fsck goes into infinite loop`.
- **Dependencies:** None at runtime; used by test listing/reporting tooling and maintainers.
- **Integration role:** Documents the behavioral target of the fixture: safe directory block-0 iteration to avoid infinite loops.
- **Risks:** If implementation or bug scope evolves, this label can become misleading unless updated.
- **Study notes:** This line is the key semantic anchor for interpreting why inode 12/block-0 behavior is encoded in the fixture and expectations.

