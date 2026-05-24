# Research: sources/base-system/util-linux/tests/expected/minix/fsck-images-check-blocks.BE

Source group: `group-009356-4512378bf0be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck`
- **Purpose:** Golden output for a `mkfs.minix`/`fsck.minix` option matrix across Minix versions (`-1/-2/-3`) and name lengths (`-n 14/30/60`).
- **Important symbols/config:** Valid combos return `mkfs: 0` + `fsck: 0`; invalid combos return `mkfs: 8`. `-3` only accepts `namelen=60`; `-1/-2` accept `14/30` and reject `60`.
- **Dependencies/integration:** Consumed by util-linux test harness validating stdout and exit codes of `mkfs.minix` and `fsck.minix`.
- **Risks/study notes:** Very text-sensitive (counts, wording, spacing). Useful baseline for CLI compatibility and filesystem-header interpretation rules.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-auto-fix`
- **Purpose:** Expected `fsck.minix` behavior on a dirty/corrupt image with auto-fix enabled.
- **Important symbols/config:** Detects bad root-directory structure (`'.'`/`'..'` order), inode bitmap inconsistency, reports `FILE SYSTEM HAS BEEN CHANGED`, overall status `7` (“changed and uncorrected”).
- **Dependencies/integration:** Couples fsck diagnostics with post-fix hexdump, so tests verify both messages and on-disk mutation.
- **Risks/study notes:** High brittleness to repair strategy changes; hexdump bytes encode exact fixer behavior.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-badblocks`
- **Purpose:** Golden output for image creation/check with explicit bad blocks on little-endian fixture.
- **Important symbols/config:** Shows `2 bad blocks`, successful `mkfs`/`fsck` return `0`, and `.badblocks` directory entry in dump.
- **Dependencies/integration:** Verifies mkfs bad-block bookkeeping and fsck acceptance of that metadata.
- **Risks/study notes:** Any change in bad-block inode layout or directory packing will break dump comparison.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-badblocks.BE`
- **Purpose:** Big-endian counterpart of bad-blocks fixture.
- **Important symbols/config:** Same logical assertions as LE file, but multi-byte fields are byte-swapped in hexdump.
- **Dependencies/integration:** Ensures endian-aware parsing/serialization paths are tested.
- **Risks/study notes:** Prevents regressions where code passes on LE but mishandles BE field ordering.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-broken-root`
- **Purpose:** Expected diagnostics for severely broken root directory without successful correction.
- **Important symbols/config:** Repeated read errors, `'.'`/`'..'` ordering failures, bitmap mismatch, `fsck reports uncorrected: 4`.
- **Dependencies/integration:** Negative test for corruption detection and non-repair status reporting.
- **Risks/study notes:** Exit-count semantics are contract-like; changes to error categorization may require fixture updates.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-bug.773892`
- **Purpose:** Regression fixture for bug ID `773892`.
- **Important symbols/config:** Minimal assertion: `fsck reports uncorrected: 4`.
- **Dependencies/integration:** Protects previously reported failure mode from silent behavior drift.
- **Risks/study notes:** Sparse fixture means context is external; keep linked bug history when modifying fsck error accounting.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-check-blocks`
- **Purpose:** Baseline image check (no extra bad blocks) on little-endian fixture.
- **Important symbols/config:** `mkfs`/`fsck` both `0`; clean superblock/inode/dir hexdump with root entries.
- **Dependencies/integration:** Reference for “known-good” block/bitmap/inode layout.
- **Risks/study notes:** Acts as canonical comparator for corruption/fix tests; sensitive to structural layout changes.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-check-blocks.BE`
- **Purpose:** Big-endian variant of clean block-check baseline.
- **Important symbols/config:** Same logical filesystem state, endian-swapped numeric fields.
- **Dependencies/integration:** Confirms BE decode/encode consistency for clean images.
- **Risks/study notes:** Useful to isolate endian bugs from logical fsck logic.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v1c14`
- **Purpose:** Golden image for Minix v1 with 14-char names (LE).
- **Important symbols/config:** `Maxsize=268966912`, return values `0`, v1-style header/magic bytes and root dir encoding.
- **Dependencies/integration:** Validates v1+c14 formatting from mkfs and acceptance by fsck.
- **Risks/study notes:** Distinguish from `v1c30` by name-length-related metadata bytes and directory packing.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v1c14.BE`
- **Purpose:** BE version of v1/c14 fixture.
- **Important symbols/config:** Same logical values as LE with swapped multi-byte storage.
- **Dependencies/integration:** Ensures v1/c14 support is endian-agnostic.
- **Risks/study notes:** Key for cross-architecture reproducibility.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v1c30`
- **Purpose:** Golden image for Minix v1 with 30-char names (LE).
- **Important symbols/config:** Similar to v1c14 but with c30-specific header/magic variant and directory entry footprint.
- **Dependencies/integration:** Verifies mkfs/fsck option handling for v1 long-name mode.
- **Risks/study notes:** Easy to regress if only default name-length path is exercised.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v1c30.BE`
- **Purpose:** BE variant of v1/c30 fixture.
- **Important symbols/config:** Byte-order-swapped equivalent of v1c30.
- **Dependencies/integration:** Endian coverage for v1 c30 parsing and checks.
- **Risks/study notes:** Complements LE fixture to catch serialization asymmetry.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v2c14`
- **Purpose:** Golden image for Minix v2 with 14-char names (LE).
- **Important symbols/config:** `16 inodes`, `Maxsize=2147483647`, v2 metadata layout and root directory encoding.
- **Dependencies/integration:** Validates v2+c14 mkfs layout and fsck pass behavior.
- **Risks/study notes:** v2 has different inode/superblock sizing than v1; structural drift should be intentional.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v2c14.BE`
- **Purpose:** BE counterpart of v2/c14 fixture.
- **Important symbols/config:** Same semantics as LE, endian-swapped fields.
- **Dependencies/integration:** Tests BE support for v2+c14 paths.
- **Risks/study notes:** Critical for portability validation.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v2c30`
- **Purpose:** Golden image for Minix v2 with 30-char names (LE).
- **Important symbols/config:** c30-specific header differences with successful mkfs/fsck.
- **Dependencies/integration:** Coverage for v2 long-name mode.
- **Risks/study notes:** Compare with v2c14 to isolate name-length-dependent bytes.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v2c30.BE`
- **Purpose:** BE version of v2/c30 fixture.
- **Important symbols/config:** Endian-swapped representation of v2c30 structures.
- **Dependencies/integration:** Ensures v2/c30 works on BE code paths.
- **Risks/study notes:** Guards against one-endian-only test blind spots.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v3c60`
- **Purpose:** Golden image for Minix v3 with 60-char names (LE).
- **Important symbols/config:** `namelen=60`-compatible metadata; v3 superblock signature pattern and wider dir-entry format visible in dump.
- **Dependencies/integration:** Confirms v3-only long-name support and fsck compatibility.
- **Risks/study notes:** Strongly tied to v3 directory-entry binary layout.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck-images-v3c60.BE`
- **Purpose:** BE counterpart for v3/c60 fixture.
- **Important symbols/config:** Same filesystem semantics, byte-swapped numeric fields.
- **Dependencies/integration:** Endian coverage for v3 long-name parsing and checks.
- **Risks/study notes:** Helps separate v3 logic bugs from endian conversion bugs.

### FILE: `sources/base-system/util-linux/tests/expected/minix/fsck.err`
- **Purpose:** Expected stderr stream for the `fsck` matrix run.
- **Important symbols/config:** Enumerates unsupported combinations with explicit messages (`unsupported name length`); confirms which invocations are silent on stderr.
- **Dependencies/integration:** Paired with `fsck` stdout fixture to validate complete CLI behavior.
- **Risks/study notes:** Message text is user-facing API for tests; localization or wording changes will fail fixtures.

### FILE: `sources/base-system/util-linux/tests/expected/minix/mkfs-v1c14`
- **Purpose:** Expected mkfs-only run for Minix v1/c14 on larger image.
- **Important symbols/config:** `3424 inodes`, `10224 blocks`, `Firstdatazone=112`, `Maxsize=268966912`, return `0`.
- **Dependencies/integration:** Baseline for mkfs sizing math and reported geometry.
- **Risks/study notes:** Geometry changes from algorithm tweaks will ripple through multiple fixtures.

### FILE: `sources/base-system/util-linux/tests/expected/minix/mkfs-v1c30`
- **Purpose:** Mkfs baseline for Minix v1/c30.
- **Important symbols/config:** Same geometry as v1c14 here, still return `0`.
- **Dependencies/integration:** Confirms c30 mode is accepted for v1 on this image size.
- **Risks/study notes:** Useful to verify that name-length switch does not unexpectedly alter block geometry in v1.

### FILE: `sources/base-system/util-linux/tests/expected/minix/mkfs-v2c14`
- **Purpose:** Mkfs baseline for Minix v2/c14.
- **Important symbols/config:** `3408 inodes`, `Firstdatazone=218`, `Maxsize=2147483647`, return `0`.
- **Dependencies/integration:** Validates v2 sizing/limits in mkfs output.
- **Risks/study notes:** Contrast with v1 values to confirm version-specific inode/table sizing.

### FILE: `sources/base-system/util-linux/tests/expected/minix/mkfs-v2c30`
- **Purpose:** Mkfs baseline for Minix v2/c30.
- **Important symbols/config:** Same geometry as v2c14, return `0`.
- **Dependencies/integration:** Confirms v2 accepts c30 and keeps expected geometry.
- **Risks/study notes:** Good control case for name-length effects in v2.

### FILE: `sources/base-system/util-linux/tests/expected/minix/mkfs-v2i65535`
- **Purpose:** Stress/limit fixture for explicit inode count in v2.
- **Important symbols/config:** `-i 65535` yields `65535 inodes`, `Firstdatazone=4107`, return `0`.
- **Dependencies/integration:** Validates mkfs handling of large inode tables and corresponding data-zone shift.
- **Risks/study notes:** Boundary-like case; useful for overflow/regression checks in sizing math.

### FILE: `sources/base-system/util-linux/tests/expected/minix/mkfs-v3c60`
- **Purpose:** Mkfs baseline for Minix v3/c60.
- **Important symbols/config:** `3408 inodes`, `Firstdatazone=218`, `Maxsize=2147483647`, return `0`.
- **Dependencies/integration:** Confirms v3 long-name mode creation path and reported geometry.
- **Risks/study notes:** Pairs with `fsck`/image fixtures to cover both creation and verification for v3-only name length behavior.

