# Research: sources/base-system/e2fsprogs/tests/f_htree_bad_csum/expect.1

Source group: `group-001715-ecf300e55e84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_htree_bad_csum/expect.1`
- **Purpose:** Golden output for the **first** `e2fsck` run on a deliberately corrupted image; verifies detection + repair flow.
- **Important symbols/config:** `Pass 1..5`, extra `Pass 3A: Optimizing directories`, repeated `Problem in HTREE directory inode ... root node fails checksum`, `Directory inode 24 ... offset 1020: directory corrupted`, `Salvage? yes`, `Clear HTree index? yes`, `***** FILE SYSTEM WAS MODIFIED *****`, `Exit status is 1`.
- **Dependencies:** Depends on `e2fsck` interactive behavior and stable wording/order of diagnostics for this fixture.
- **Integration role:** First-phase regression oracle: run 1 must report/fix errors and return status `1`.
- **Risks:** Fragile to message text changes across e2fsprogs versions, prompt behavior changes, or pass-order/report formatting drift.
- **Study notes:** This case combines at least two repair paths: corrupted dirent tail salvage plus HTree root checksum index clearing across multiple directory inodes.

### FILE: `sources/base-system/e2fsprogs/tests/f_htree_bad_csum/expect.2`
- **Purpose:** Golden output for the **second** `e2fsck` run after repairs.
- **Important symbols/config:** Clean `Pass 1..5`, no problem prompts, `Exit status is 0`, same final file/block accounting line.
- **Dependencies:** Assumes first run already mutated filesystem to a consistent state.
- **Integration role:** Idempotency/cleanup oracle: run 2 must be clean and non-modifying.
- **Risks:** Any residual corruption, changed accounting output format, or altered pass logging will break this expectation.
- **Study notes:** Absence of `Pass 3A` here reinforces that directory optimization work is expected only during the repairing first pass.

### FILE: `sources/base-system/e2fsprogs/tests/f_htree_bad_csum/image.gz`
- **Purpose:** Compressed on-disk ext4 fixture containing crafted corruption for this test.
- **Important symbols/config:** gzip fixture, `5462` bytes compressed, `2097152` bytes uncompressed (2 MiB), gzip mtime `2014-07-29`; `file` identifies ext4 rev1 with `extents`, `64bit`, `huge files`, UUID `ddfaf004-1926-489e-bea3-8aed04e291fc`.
- **Dependencies:** Test harness must decompress image and run `e2fsck` against it.
- **Integration role:** Source-of-truth binary state that produces the exact `expect.1` then `expect.2` transcripts.
- **Risks:** Binary fixtures are opaque/difficult to review; small accidental edits or recompression/regeneration can invalidate expected outputs.
- **Study notes:** Local environment lacked `e2fsck`, so corruption internals were inferred only from expectation transcripts and metadata (not live fsck replay).

### FILE: `sources/base-system/e2fsprogs/tests/f_htree_bad_csum/name`
- **Purpose:** Human-readable short descriptor for the fixture.
- **Important symbols/config:** `htree block bad csum/tail dirent/htree index corruption`.
- **Dependencies:** Likely consumed by test listing/logging conventions used across `tests/f_*` directories.
- **Integration role:** Quick semantic label connecting binary fixture to expected corruption classes.
- **Risks:** Mostly informational; functional impact is low unless external tooling parses this string format.
- **Study notes:** The slash-separated text matches the multi-symptom behavior seen in `expect.1` (htree checksum failures + dirent corruption + index rebuild).

