# Research: sources/base-system/e2fsprogs/tests/f_baddir/expect.2

Source group: `group-001611-8ba97d486901`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_baddir/expect.1`
- **Purpose**: Golden expected output for the **first** `e2fsck` run against a deliberately corrupted filesystem image in `f_baddir`.
- **Important symbols/configuration**:
  - Five-pass fsck flow is explicit (`Pass 1` … `Pass 5`).
  - Contains many interactive repair prompts with expected answer `yes` (`Fix? yes`, `Clear? yes`, `Salvage? yes`).
  - Ends with `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1` (non-clean initial check with repairs).
- **Dependencies**:
  - Depends on stable `e2fsck` message text/ordering for this test mode.
  - Depends on corruption layout in `image.gz` being exactly as expected.
- **Integration role**:
  - Acts as regression oracle for directory-corruption handling: bad inode refs, illegal names, root/self links, missing `.`/`..`, bitmap/count inconsistencies.
- **Risks**:
  - Very brittle to wording changes in `e2fsck` diagnostics/prompts.
  - Locale/output-format differences can break match-based tests.
- **Study notes**:
  - Captures broad repair surface in one fixture; useful map of which corruption classes this test targets.

### `sources/base-system/e2fsprogs/tests/f_baddir/expect.2`
- **Purpose**: Golden expected output for the **second** `e2fsck` run after repairs from `expect.1`.
- **Important symbols/configuration**:
  - Same five-pass structure, but no error/fix prompts.
  - Ends with clean summary and `Exit status is 0`.
- **Dependencies**:
  - Assumes first pass repairs are fully persisted to the test image state used by this step.
- **Integration role**:
  - Verifies idempotence/convergence: after fixing once, next check is clean.
- **Risks**:
  - Can fail if any repair path regresses or if first-pass expected edits change.
- **Study notes**:
  - Paired with `expect.1` to validate both detection/repair and post-repair stability.

### `sources/base-system/e2fsprogs/tests/f_baddir/image.gz`
- **Purpose**: Compressed filesystem fixture containing crafted bad directory entries and related metadata corruption.
- **Important symbols/configuration**:
  - Binary gzip payload (not human-readable in provided view).
  - Fixture content is implied by `expect.1` diagnostics (e.g., bad names/inodes, missing dot entries, bitmap/count mismatches).
- **Dependencies**:
  - Consumed by test harness and `e2fsck`; requires deterministic decompression and consistent on-disk layout.
- **Integration role**:
  - Core input artifact driving both expected-output files.
- **Risks**:
  - Opaque binary makes review difficult; accidental regeneration may silently alter many expectations.
  - Compression/container differences or corruption can invalidate the whole test.
- **Study notes**:
  - For deeper analysis, decompress and inspect with ext filesystem tools (`dumpe2fs`, `debugfs`, targeted `e2fsck` runs).

### `sources/base-system/e2fsprogs/tests/f_baddir/name`
- **Purpose**: Human-readable test label: `corrupted directory entries`.
- **Important symbols/configuration**:
  - Single-line descriptor, likely surfaced by the test runner in listings/reports.
- **Dependencies**:
  - Depends only on harness convention for per-test metadata files.
- **Integration role**:
  - Improves discoverability/diagnostics when selecting or reporting this test case.
- **Risks**:
  - Minimal technical risk; mainly naming drift if behavior broadens beyond directory-entry corruption.
- **Study notes**:
  - Label matches the corruption classes demonstrated in `expect.1`.

