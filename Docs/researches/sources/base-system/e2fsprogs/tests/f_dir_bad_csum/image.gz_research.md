# Research: sources/base-system/e2fsprogs/tests/f_dir_bad_csum/image.gz

Source group: `group-001651-2c2ef86a6542`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dir_bad_csum/expect.1`
- **Purpose:** Golden output for the first `e2fsck` pass on a deliberately corrupted filesystem image, where interactive repairs are accepted and the filesystem is modified.
- **Important symbols/configuration:** Encodes `e2fsck` phase flow (`Pass 1`..`Pass 5`), corruption classes (bad checksum, missing checksum, corrupted directory blocks, missing `.`/`..`, invalid inode `4294967295`, bad `'..'` parent, unattached inode), and expected terminal state (`FILE SYSTEM WAS MODIFIED`, `Exit status is 1`).
- **Dependencies:** Tied to `e2fsck` message text, inode numbering in the fixture image, and test harness behavior for auto-answering prompts (`Fix? yes`, `Salvage? yes`, `Clear? yes`, `Connect to /lost+found? yes`).
- **Integration role:** Acts as the “repair run” oracle; verifies both detection and mutation behavior, not just success/failure.
- **Risks:** Highly brittle to output wording/order changes across `e2fsprogs` versions, localization, or image regeneration that shifts inode/block offsets.
- **Study notes:** This file documents intended recovery semantics for directory checksum/tail corruption and connectivity repair; it is effectively executable spec for first-pass fsck remediation.

### `sources/base-system/e2fsprogs/tests/f_dir_bad_csum/expect.2`
- **Purpose:** Golden output for the follow-up `e2fsck` run after repairs, expecting a clean check.
- **Important symbols/configuration:** Same pass structure but no repair prompts/messages; expected `Exit status is 0` and stable file/block counts.
- **Dependencies:** Depends on prior run having applied all fixes and on deterministic filesystem state post-repair.
- **Integration role:** Confirms idempotency and closure: once repaired, subsequent fsck should report clean.
- **Risks:** Can fail if first-run behavior changes subtly (leaving residual issues) or if summary counts drift with fixture/tool changes.
- **Study notes:** Together with `expect.1`, this forms a two-step regression pattern: “detect+repair” then “clean recheck”.

### `sources/base-system/e2fsprogs/tests/f_dir_bad_csum/image.gz`
- **Purpose:** Compressed binary fixture containing the corrupted test filesystem used by the `f_dir_bad_csum` test.
- **Important symbols/configuration:** Binary gzip payload (`0x1f 0x8b` header); internal filesystem structure is not human-readable from this view.
- **Dependencies:** Consumed by test setup tooling that decompresses/mounts/feeds it to `e2fsck`; tightly coupled to expected inode/block references in `expect.1`.
- **Integration role:** Source of all corruption scenarios exercised by this test (bad/missing dir checksums, block corruption, directory linkage issues).
- **Risks:** Opaque artifact is hard to review; accidental regeneration or compression differences may invalidate expected outputs without obvious textual diff signal.
- **Study notes:** If deeper analysis is needed, inspect by decompressing and running fs metadata tools (`debugfs`, `dumpe2fs`, `e2fsck -n`) rather than reading raw bytes.

### `sources/base-system/e2fsprogs/tests/f_dir_bad_csum/name`
- **Purpose:** Human-readable test title/descriptor.
- **Important symbols/configuration:** `"dir block w/ missing/bad csum/tail or block corruption"` summarizes target fault classes.
- **Dependencies:** Used by test harness/reporting for labeling.
- **Integration role:** Quick semantic index for what this fixture/expect pair validates.
- **Risks:** Abbreviated wording may hide full scope (also covers connectivity/refcount cleanup seen in `expect.1`).
- **Study notes:** Useful as a high-level entry point; rely on `expect.*` for exact behavioral contract.

