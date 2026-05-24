# Research: sources/base-system/e2fsprogs/tests/f_trunc_dirent_header/image.gz

Source group: `group-001793-73853f7cb7b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_trunc_dirent_header/expect.1`

- **Purpose**: Golden output for the **first** `e2fsck` run on this fixture image, where corruption is detected and repaired.
- **Important symbols/configuration**:
  - Pass sequence (`Pass 1`..`Pass 5`) confirms full fsck traversal.
  - Two key diagnostics:
    - `Directory inode 15, block #0, offset 4092: directory corrupted`
    - `Directory inode 13, block #1, offset 28: directory corrupted`
  - Interactive repair decision is captured as `Salvage? yes` (consistent with test harness default `FSCK_OPT=-yf`).
  - `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1` encode expected first-pass behavior.
- **Dependencies**: Compared by test harness (`run_e2fsck`) against first-pass log after `filter.sed` normalization.
- **Integration role**: Validates that truncated dirent-header corruption is detected at specific inode/block/offset locations and auto-salvaged.
- **Risks**:
  - Brittle to message wording/order changes in `e2fsck` output.
  - Potential brittleness if filtering rules or locale handling change (though tests force `LC_ALL=C`).
- **Study notes**: This file is the behavioral contract for “repair-needed” pass; the inode/offset details are the core regression signal.

---

### `sources/base-system/e2fsprogs/tests/f_trunc_dirent_header/expect.2`

- **Purpose**: Golden output for the **second** `e2fsck` run after repairs from pass 1.
- **Important symbols/configuration**:
  - Same 5-pass structure, but no corruption/salvage lines.
  - No “filesystem modified” banner.
  - `Exit status is 0` indicates clean filesystem post-repair.
- **Dependencies**: Compared by harness as `EXP2` against second fsck run (`SECOND_FSCK_OPT=-yf` by default).
- **Integration role**: Confirms idempotence/repair completeness: once fixed, immediate re-check is clean.
- **Risks**:
  - Any nondeterministic metadata changes could cause output drift.
  - Version-to-version status/text changes can invalidate fixture even if behavior is acceptable.
- **Study notes**: Together with `expect.1`, this encodes the two-phase invariant: “detect+fix” then “clean”.

---

### `sources/base-system/e2fsprogs/tests/f_trunc_dirent_header/image.gz`

- **Purpose**: Compressed ext filesystem fixture containing the crafted corruption scenario.
- **Important symbols/configuration (observable metadata only)**:
  - Gzip payload: compressed size `2873`, uncompressed size `2097152` bytes.
  - `file` on decompressed image: `Linux rev 1.0 ext2 filesystem data` with `(extents) (64bit) (large files) (huge files)`.
  - Embedded UUID present (`6ae10a6d-...`).
- **Dependencies**:
  - Decompressed by harness (`gunzip < image.gz > $TMPFILE`) before invoking `e2fsck`.
  - Consumed by `e2fsck` binary behavior under current build/config.
- **Integration role**: Primary test input that triggers “no space for dirent header at end of buf” repair path.
- **Risks**:
  - Binary fixture is opaque; intent is hard to audit without generation script.
  - Format/tooling drift (future fsck heuristics) may alter expected textual output.
- **Study notes**: Keep fixture stable; if behavior intentionally changes, regenerate `expect.*` via project test tooling rather than hand-editing.

---

### `sources/base-system/e2fsprogs/tests/f_trunc_dirent_header/name`

- **Purpose**: Human-readable test description string: `no space for dirent header at end of buf`.
- **Important symbols/configuration**: Single-line description consumed by `test_one.in` as `test_description`.
- **Dependencies**: Used by test runner output/reporting, not by fsck logic itself.
- **Integration role**: Labels failures/ok results so this case is discoverable in large regression runs.
- **Risks**: Low technical risk; naming drift can reduce discoverability or mismatch intent wording.
- **Study notes**: Description directly maps to the corruption class being exercised (dirent header truncation boundary case).

