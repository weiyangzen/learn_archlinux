# Research: sources/base-system/e2fsprogs/tests/f_dirlink/image.gz

Source group: `group-001653-a8f3d4c9fdd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dirlink/expect.1`
- **Purpose**: Golden output for the **first** checker run on a crafted filesystem containing a directory hard-link issue.
- **Important symbols/config**:
  - `Entry 'quux' in /foo (12) is a link to directory /bar (13).`
  - Interactive repair confirmation captured as `Clear? yes`.
  - `***** FILE SYSTEM WAS MODIFIED *****`
  - `Exit status is 1` (non-clean run with fixes applied).
  - Includes `Filesystem did not have a UUID; generating one.` indicating initial image state.
- **Dependencies**:
  - Depends on `e2fsck` pass ordering/messages (`Pass 1..5`) and exact wording.
  - Depends on test harness doing exact text comparison.
- **Integration role**:
  - Validates detection and repair path for directory hard links in fsck workflow.
- **Risks**:
  - Highly brittle to output text changes, localization, or prompt formatting changes.
  - UUID-generation line may differ if image creation behavior changes.
- **Study notes**:
  - This file represents “dirty -> repaired” behavior; compare with `expect.2` for post-repair steady state.

### `sources/base-system/e2fsprogs/tests/f_dirlink/expect.2`
- **Purpose**: Golden output for the **second** checker run after repair.
- **Important symbols/config**:
  - Same pass sequence (`Pass 1..5`) but no error/prompt.
  - No “FILE SYSTEM WAS MODIFIED” line.
  - `Exit status is 0` (clean filesystem).
- **Dependencies**:
  - Same dependency on stable `e2fsck` output and harness comparison.
- **Integration role**:
  - Confirms idempotence: once repaired, subsequent check is clean.
- **Risks**:
  - Output-format coupling; benign wording changes can fail test.
- **Study notes**:
  - Pairwise with `expect.1`, this encodes a two-phase regression check: fix then verify clean.

### `sources/base-system/e2fsprogs/tests/f_dirlink/image.gz`
- **Purpose**: Compressed binary filesystem fixture used as test input.
- **Important symbols/config**:
  - Opaque gzip payload (`image.gz`); content is not human-readable in this view.
- **Dependencies**:
  - Requires test harness tooling to decompress/mount/check image with `e2fsck`.
- **Integration role**:
  - Provides the reproducible on-disk state that triggers the directory-link anomaly tested by `expect.1`/`expect.2`.
- **Risks**:
  - Binary fixtures are hard to review/diff; corruption or silent regeneration can be hard to audit.
  - Fixture assumptions (block/inode layout) may drift against newer tooling.
- **Study notes**:
  - Treat as canonical artifact; behavior is primarily documented by expected outputs.

### `sources/base-system/e2fsprogs/tests/f_dirlink/name`
- **Purpose**: Human-readable test label: `directory hard links`.
- **Important symbols/config**:
  - Single-line descriptor used by harness/reporting.
- **Dependencies**:
  - Depends on test framework convention for `name` files.
- **Integration role**:
  - Improves test discoverability and result readability.
- **Risks**:
  - Minimal technical risk; mainly metadata.
- **Study notes**:
  - Confirms test intent succinctly and aligns with `expect.*` semantics.

