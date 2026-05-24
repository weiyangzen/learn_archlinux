# Research: sources/base-system/dosfstools/tests/label-fat32_xp_none_dosfslabel_label1.xxd

Source group: `group-001487-a1e389678c92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dosfstools/tests/label-fat32_xp_none_dosfslabel_label1.xxd`
- **Purpose:** Golden FAT32 image fixture for a label-related test case (`xp_none_dosfslabel_label1`), likely validating how label state is interpreted after `dosfslabel`-style writes on an XP-era layout.
- **Important symbols/config:** FAT32 BPB/boot sectors with `MSDOS5.0`, boot signatures `55aa`, FSInfo markers (`RRaA`/`rrAa`), visible label text `label1` in boot-sector label field, and FAT32 marker entries (`f8ff ff0f`, etc.).
- **Dependencies:** Consumed via `xxd -r` by shell harnesses (`test-label`/other test drivers).
- **Integration role:** Acts as byte-exact input/reference to catch regressions in label parsing/normalization behavior.
- **Risks:** Very brittle to intended behavioral changes (e.g., label canonicalization rules, boot-sector update policy). Any legitimate upstream metadata change will break fixture comparisons.
- **Study notes:** Presence of XP-style boot code strings (`NTLDR`, disk error text) indicates this is compatibility-focused, not a minimal mkfs-generated image.

## `sources/base-system/dosfstools/tests/label-fat32_xp_none_mlabel_label1.label`
- **Purpose:** Expected stdout for label-read test.
- **Important symbols/config:** Single line `LABEL1` (uppercase).
- **Dependencies:** Compared by `test-label` using `diff`.
- **Integration role:** Encodes expected normalization/casing behavior at CLI output level.
- **Risks:** Newline/case-sensitive; trivial formatting changes in tool output will fail test.
- **Study notes:** Serves as contract for user-visible output, not on-disk layout.

## `sources/base-system/dosfstools/tests/label-fat32_xp_none_mlabel_label1.xxd`
- **Purpose:** FAT32 fixture for the `mlabel`-derived labeling scenario.
- **Important symbols/config:** Boot-sector label text `LABEL1`; root directory contains a volume-label entry (`LABEL1`, attr `0x08`) near `0x86000`; also contains an older/alternate `NO NAME` boot-label region in later sectors.
- **Dependencies:** Decoded by `xxd`, then read by `fatlabel` in `test-label`.
- **Integration role:** Exercises precedence/consistency between root-directory label and boot-sector label copies.
- **Risks:** Dual-label-location images can become stale if tool logic about “read from root dir, write both places” changes.
- **Study notes:** Good case for understanding FAT label ambiguity and legacy compatibility behavior.

## `sources/base-system/dosfstools/tests/mkfs-fat32_1_bad_block.bad`
- **Purpose:** Bad-block list input for mkfs test.
- **Important symbols/config:** Single entry `32` (one bad block index).
- **Dependencies:** Passed to `mkfs.fat -l` by paired `.mkfs` config.
- **Integration role:** Forces deterministic bad-cluster marking path.
- **Risks:** Block-number semantics depend on mkfs expectations; parser or unit mismatch can invalidate test intent.
- **Study notes:** Minimal repro-style fixture for bad-block handling.

## `sources/base-system/dosfstools/tests/mkfs-fat32_1_bad_block.mkfs`
- **Purpose:** Parameter file for `test-mkfs`.
- **Important symbols/config:** `ARGS="-F 32 -n TESTFAT32 -a -l mkfs-fat32_1_bad_block.bad"`, `SIZE=1024`, `CMP_LIMIT=10M`.
- **Dependencies:** Sourced by shell (`. "$1"`), consumed by `mkfs.fat` and later `cmp`.
- **Integration role:** Declares deterministic mkfs invocation including external bad-block file.
- **Risks:** Tiny size + FAT32 + bad blocks is edge-heavy; behavior changes in allocator heuristics may alter layout.
- **Study notes:** `-a` and `-l` together are key knobs for this case.

## `sources/base-system/dosfstools/tests/mkfs-fat32_1_bad_block.xxd`
- **Purpose:** Golden image for the bad-block mkfs scenario.
- **Important symbols/config:** FAT entries include bad-cluster markers (`f7ff ff0f`) in both FAT copies; volume label `TESTFAT32`; standard FAT32 boot/FSInfo signatures.
- **Dependencies:** Generated to `.refimg` by `xxd -r` and byte-compared by `test-mkfs`.
- **Integration role:** Verifies mkfs maps listed bad block(s) into correct FAT reserved/bad states.
- **Risks:** Changes in cluster mapping or bad-block translation policy can shift which cluster numbers are marked bad.
- **Study notes:** Compare FAT region offsets directly when diagnosing failures.

## `sources/base-system/dosfstools/tests/mkfs-fat32_2_res_sects.mkfs`
- **Purpose:** mkfs parameter case for custom reserved-sector count.
- **Important symbols/config:** `ARGS="-n TESTFAT32 -a -R 2"`, `SIZE=1024000`, `CMP_LIMIT=10M`.
- **Dependencies:** Sourced by `test-mkfs`; drives `mkfs.fat` invocation.
- **Integration role:** Tests low reserved-sector FAT32 layout behavior.
- **Risks:** `-R 2` is near minimum for FAT32 metadata; tooling assumptions about backup boot/FSInfo placement may differ.
- **Study notes:** Useful for validating BPB reserved-sector field handling.

## `sources/base-system/dosfstools/tests/mkfs-fat32_2_res_sects.xxd`
- **Purpose:** Golden image for `-R 2` FAT32 creation.
- **Important symbols/config:** BPB reserved sectors encoded as `0x0002`; early FAT starts accordingly; volume label `TESTFAT32`; FSInfo signatures present.
- **Dependencies:** Used by `test-mkfs` `cmp`.
- **Integration role:** Ensures mkfs honors reserved-sector override exactly.
- **Risks:** Any mkfs default-placement logic updates (backup boot sector, FAT alignment) may alter bytes beyond BPB.
- **Study notes:** First divergence point in failures should be around BPB + first metadata sectors.

## `sources/base-system/dosfstools/tests/mkfs-fat32_4K.mkfs`
- **Purpose:** mkfs parameter case for 4 KiB sector size.
- **Important symbols/config:** `ARGS="-n TEST4K -S 4096"`, `SIZE=614400`, `CMP_LIMIT=10M`.
- **Dependencies:** Sourced by `test-mkfs`.
- **Integration role:** Exercises non-512-byte sector layout generation.
- **Risks:** Sector-size-sensitive offsets can break consumers that assume 512-byte sectors.
- **Study notes:** Key regression target for geometry math and metadata-sector placement.

## `sources/base-system/dosfstools/tests/mkfs-fat32_4K.xxd`
- **Purpose:** Golden FAT32 image for 4 KiB sectors.
- **Important symbols/config:** BPB bytes/sector = `4096`; boot/backup/FSInfo structures appear at 4 KiB-multiple offsets (`0x1000`, `0x6000`, `0x7000`); label `TEST4K`.
- **Dependencies:** Compared by `test-mkfs`.
- **Integration role:** Confirms mkfs computes FAT/data offsets correctly under large logical sectors.
- **Risks:** Offset arithmetic bugs show up here first; also fragile if default cluster-size heuristics change.
- **Study notes:** Validate derived sector addresses before deeper FAT diffing.

## `sources/base-system/dosfstools/tests/referenceFAT12.mkfs`
- **Purpose:** Baseline FAT12 mkfs config.
- **Important symbols/config:** `ARGS="-n TESTFAT12"`, `SIZE=1440`, empty `CMP_LIMIT`.
- **Dependencies:** `test-mkfs` sources and runs with fixed volume ID/time.
- **Integration role:** Canonical FAT12 reference case.
- **Risks:** Without `CMP_LIMIT`, full-image compare is strict; any harmless tail differences would fail.
- **Study notes:** Represents classic floppy geometry baseline.

## `sources/base-system/dosfstools/tests/referenceFAT12.xxd`
- **Purpose:** Golden FAT12 filesystem image.
- **Important symbols/config:** FAT12 BPB values match floppy profile; two FAT copies; root directory includes volume label entry `TESTFAT12`.
- **Dependencies:** Used as byte reference in mkfs tests.
- **Integration role:** Regression anchor for FAT12 formatting path.
- **Risks:** FAT12 packing behavior and BPB defaults are highly compatibility-sensitive.
- **Study notes:** Good fixture for checking 12-bit FAT entry encoding expectations.

## `sources/base-system/dosfstools/tests/referenceFAT16.mkfs`
- **Purpose:** Baseline FAT16 mkfs config.
- **Important symbols/config:** `ARGS="-n TESTFAT16"`, `SIZE=256000`, `CMP_LIMIT=1M`.
- **Dependencies:** Sourced by `test-mkfs`.
- **Integration role:** Canonical FAT16 reference generation.
- **Risks:** Geometry/default cluster policy changes may affect first megabyte and break compare.
- **Study notes:** `CMP_LIMIT=1M` balances strictness and speed.

## `sources/base-system/dosfstools/tests/referenceFAT16.xxd`
- **Purpose:** Golden FAT16 image.
- **Important symbols/config:** FAT16 BPB fields, FAT type string `FAT16`, label `TESTFAT16`, dual FATs and root directory area.
- **Dependencies:** Compared by `test-mkfs`.
- **Integration role:** Verifies FAT16 formatter behavior and deterministic metadata.
- **Risks:** FAT16 boundary logic (cluster count thresholds) can change selected format path.
- **Study notes:** Useful alongside FAT12/FAT32 fixtures for tri-format comparison.

## `sources/base-system/dosfstools/tests/referenceFAT32.mkfs`
- **Purpose:** Baseline FAT32 mkfs config.
- **Important symbols/config:** `ARGS="-n TESTFAT32"`, `SIZE=1024000`, `CMP_LIMIT=10M`.
- **Dependencies:** Sourced by `test-mkfs`.
- **Integration role:** Primary FAT32 reference scenario.
- **Risks:** FAT32 defaults (reserved sectors, FAT size, backup boot position) are common churn points.
- **Study notes:** Acts as control case for specialized FAT32 variants in this directory.

## `sources/base-system/dosfstools/tests/referenceFAT32.xxd`
- **Purpose:** Golden baseline FAT32 image.
- **Important symbols/config:** `mkfs.fat` OEM, BPB FAT32 fields, FSInfo sectors (`RRaA`/`rrAa`), backup boot copy, FAT signatures, label `TESTFAT32`.
- **Dependencies:** Consumed by `test-mkfs`.
- **Integration role:** Byte-level contract for default FAT32 layout.
- **Risks:** Sensitive to deterministic metadata generation; mitigated partly by fixed `SOURCE_DATE_EPOCH` and volume ID in harness.
- **Study notes:** Compare against `referenceFAT32mbr.xxd` to isolate MBR-related differences.

## `sources/base-system/dosfstools/tests/referenceFAT32mbr.mkfs`
- **Purpose:** FAT32 baseline with explicit MBR partition-table creation.
- **Important symbols/config:** `ARGS="-n TESTFAT32 --mbr"`, `SIZE=1024000`, `CMP_LIMIT=10M`.
- **Dependencies:** Sourced by `test-mkfs`.
- **Integration role:** Tests mkfs code path that emits DOS MBR metadata.
- **Risks:** Partition CHS/LBA encoding differences can vary across implementations.
- **Study notes:** Complements plain FAT32 reference for whole-disk image workflows.

## `sources/base-system/dosfstools/tests/referenceFAT32mbr.xxd`
- **Purpose:** Golden FAT32 image including MBR partition entry.
- **Important symbols/config:** MBR partition table bytes present near `0x1BE`; type `0x0c` (FAT32 LBA) visible; FAT32 BPB/FSInfo otherwise similar to non-MBR fixture.
- **Dependencies:** Compared by `test-mkfs`.
- **Integration role:** Ensures `--mbr` emits stable partition metadata plus valid FAT32 internals.
- **Risks:** CHS placeholder calculations and partition start/end encoding are historically fragile.
- **Study notes:** Fast failure triage: inspect first sector around partition entry before examining FAT structures.

## `sources/base-system/dosfstools/tests/test-fsck`
- **Purpose:** Test harness for fsck repair scenarios from `.fsck` hexdumps.
- **Important symbols/config:** `run_fsck()`, optional per-test `.args`, two-pass logic (`-a` then `-n`), expected first pass non-zero (error found) and second pass zero (fixed), optional image compare against `.xxd`.
- **Dependencies:** `xxd`, `cmp`, `basename`, `RUN` wrapper env, `srcdir`; external binaries `../src/fsck.fat`.
- **Integration role:** Functional verification that fsck both detects and repairs corruption deterministically.
- **Risks:** Exit-code semantics are baked into logic (`0/1` expected patterns); behavior changes in fsck return codes can cause false failures.
- **Study notes:** Exit `77` = skipped (no `xxd`), `99` = harness/setup error, `100` = logical test failure path.

## `sources/base-system/dosfstools/tests/test-label`
- **Purpose:** Harness for label-read tests from `.xxd` images and `.label` expected output.
- **Important symbols/config:** `run_label()`, converts image via `xxd -r`, captures stdout/stderr separately, compares stdout with `diff`, optional strict stderr gating via `CHECK_ERRORS=1`.
- **Dependencies:** `xxd`, `diff`, `cat`, `RUN`, `srcdir`, binary `../src/fatlabel`.
- **Integration role:** Validates user-visible label output and warning/error cleanliness.
- **Risks:** Output-sensitive (case, newline, extra diagnostics). Locale/encoding or warning-text changes can fail tests.
- **Study notes:** Always prints stderr; pass/fail on stderr is policy-controlled by `CHECK_ERRORS`.

## `sources/base-system/dosfstools/tests/test-mkfs`
- **Purpose:** Harness for mkfs reference-image regression tests.
- **Important symbols/config:** Sources `.mkfs` snippet (`ARGS`, `SIZE`, `CMP_LIMIT`), creates reference image from `.xxd`, runs mkfs with fixed ID (`-i 0x1234abcd`) and deterministic time (`SOURCE_DATE_EPOCH=1426325213`), compares with optional byte limit, then validates with `fsck -n`.
- **Dependencies:** `xxd`, `cmp`, shell `source` semantics, `RUN`, `srcdir`, binaries `../src/mkfs.fat` and `../src/fsck.fat`.
- **Integration role:** Core reproducibility gate for formatter output across FAT variants/options.
- **Risks:** Relies on deterministic mkfs internals; any intentional metadata change requires fixture refresh. `cmp` exit code handling is special-cased (`2` treated as harness error).
- **Study notes:** Combines structural byte-level regression with semantic consistency check (`fsck` clean).

