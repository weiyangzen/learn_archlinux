# Research: sources/base-system/e2fsprogs/tests/f_dupsuper/image.gz

Source group: `group-001665-21c0ccbe69b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dupsuper/expect.1`
- **Purpose**: Golden output for the *first* `e2fsck` run on a corrupted fixture where a regular file shares blocks with filesystem metadata (superblock/group descriptor area).
- **Important symbols/config**:
  - `Pass 1B/1C/1D` multi-claim recovery flow.
  - Inode-specific conflict: inode `#12` (`/termcap`) with multiply-claimed blocks.
  - Interactive decisions captured as expected answers: `Clone multiply-claimed blocks? yes`, `Fix? yes`.
  - Expected terminal state: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- **Dependencies**: `e2fsck` message text, pass ordering, and test harness behavior must match this transcript.
- **Integration role**: Acts as phase-1 assertion that repair is performed and reported as a modifying run.
- **Risks**:
  - Output-string brittleness (wording/version/localization changes can fail test).
  - Timestamp/path text (`mod time ... 1994`, `/termcap`) may be sensitive if fixture regeneration changes metadata.
- **Study notes**: This file defines the “repair happened” baseline; compare with `expect.2` for post-repair idempotence.

### `sources/base-system/e2fsprogs/tests/f_dupsuper/expect.2`
- **Purpose**: Golden output for the *second* `e2fsck` run after repairs.
- **Important symbols/config**:
  - Only standard `Pass 1..5` checks, no repair prompts.
  - Expected clean result: `Exit status is 0`.
- **Dependencies**: Relies on first run having applied fixes from `expect.1`.
- **Integration role**: Confirms repaired image is consistent and fsck-clean on recheck.
- **Risks**: Same output brittleness risk (format/text changes across e2fsprogs versions).
- **Study notes**: Together with `expect.1`, this is a two-step regression pattern: “dirty+fixed” then “clean+stable”.

### `sources/base-system/e2fsprogs/tests/f_dupsuper/image.gz`
- **Purpose**: Compressed filesystem fixture used as input for the duplicate-superblock/descriptor-claim scenario.
- **Important symbols/config**: Binary gzip payload; no inline human-readable symbols in this view.
- **Dependencies**: Requires decompression + fsck tooling in test pipeline; content is tightly coupled to expected transcripts in `expect.1`/`expect.2`.
- **Integration role**: Source artifact that triggers the exact corruption pattern under test.
- **Risks**:
  - Opaque binary makes review/diffing hard.
  - Regenerating fixture can invalidate expected inode numbers, block ranges, timestamps, and exit behavior.
- **Study notes**: Treat as canonical fixture; if changed, both expect files likely need synchronized updates.

### `sources/base-system/e2fsprogs/tests/f_dupsuper/name`
- **Purpose**: Short test description: “blocks claimed by a file and superblock or group descriptors”.
- **Important symbols/config**: Descriptive label only; no executable config.
- **Dependencies**: Used by test harness/reporting to identify scenario intent.
- **Integration role**: Human-readable metadata tying fixture + expectations to a specific corruption class.
- **Risks**: Minimal technical risk; drift risk if description no longer matches fixture semantics.
- **Study notes**: Good anchor for mapping this test to fsck duplicate-claim reconciliation coverage.

