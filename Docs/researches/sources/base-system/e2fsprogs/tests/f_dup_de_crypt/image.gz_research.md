# Research: sources/base-system/e2fsprogs/tests/f_dup_de_crypt/image.gz

Source group: `group-001661-826a2e6cfa83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dup_de_crypt/expect.1`
- **Purpose:** First-pass expected `e2fsck` transcript for a crafted filesystem with duplicate directory entries inside an encrypted directory.
- **Important symbols/configuration:**  
  - Fsck phase markers: `Pass 1`..`Pass 5`.  
  - Key diagnostics: `Duplicate entry ... found`, `Marking /test (12) to be rebuilt`, `Duplicate filename entry ... Clear? yes`, `Unattached inode 13`, `Connect to /lost+found? yes`.  
  - Expected side effects: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- **Dependencies:** Depends on stable `e2fsck` output format, interactive answer script (`yes`), and consistent inode numbers from fixture image.
- **Integration role:** Validates that repair logic detects and fixes duplicate encrypted dir entries and reconnects detached inode on first run.
- **Risks:** Output is brittle to wording/version changes, locale/encoding differences, and prompt-flow changes; mojibake-like filename bytes are expected for encrypted name material and can be misread as corruption in the test artifact itself.
- **Study notes:** Exit `1` here means “errors found and corrected” behavior is expected, not failure of the test.

### `sources/base-system/e2fsprogs/tests/f_dup_de_crypt/expect.2`
- **Purpose:** Second-pass expected `e2fsck` transcript after repairs from pass 1.
- **Important symbols/configuration:** Clean `Pass 1`..`Pass 5` with no repair prompts; `Exit status is 0`.
- **Dependencies:** Same formatting/version stability requirement as `expect.1`.
- **Integration role:** Confirms idempotence: after repair, rerun should be clean and non-modifying.
- **Risks:** Same output-fragility risk; block/file counts (`14/16`, `26/60`) may shift if fixture generation changes.
- **Study notes:** Pairing `expect.1` + `expect.2` tests both fix-up and post-fix consistency.

### `sources/base-system/e2fsprogs/tests/f_dup_de_crypt/image.gz`
- **Purpose:** Compressed filesystem image fixture used as test input.
- **Important symbols/configuration:** Binary gzip payload; not human-readable source. Likely contains encrypted-dir metadata plus deliberate duplicate directory entry condition.
- **Dependencies:** Requires gzip decompression in test harness and `e2fsck`/libext2fs compatibility with image format/features.
- **Integration role:** Deterministic reproduction of the corruption scenario exercised by `expect.1`/`expect.2`.
- **Risks:** Opaque binary fixture is hard to audit and easy to desynchronize from expectations; potential cross-version behavior drift if fsck heuristics evolve.
- **Study notes:** Any update to this image usually requires regenerating/refreshing both expect files.

### `sources/base-system/e2fsprogs/tests/f_dup_de_crypt/name`
- **Purpose:** Human-readable test label: “duplicate directory entries for encrypted dirs”.
- **Important symbols/configuration:** Single-line descriptor used by test listing/reporting.
- **Dependencies:** Test harness convention that reads `name` metadata.
- **Integration role:** Documents scenario intent and improves discoverability in suite output.
- **Risks:** Low technical risk; stale wording can mislead if fixture behavior changes.
- **Study notes:** This file anchors interpretation of mojibake-looking entry names as encrypted-dir test data, not text corruption.

