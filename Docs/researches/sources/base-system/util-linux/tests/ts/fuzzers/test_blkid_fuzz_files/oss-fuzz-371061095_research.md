# Research: sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-371061095

Source group: `group-009428-b59b3d1b9b9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [oss-fuzz-371061095](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-371061095)
**Purpose:** OSS-Fuzz repro corpus seed for `libblkid` probing; appears designed to stress multi-signature detection and boundary checks.

**Important symbols/configuration:**
- `EXFAT` near start (exFAT boot-sector probe target).
- Repeated `EXFS` markers and many malformed percent-filled regions.
- `FVE-FS-` string (BitLocker metadata signature).
- `MZ`/`PE`-like bytes and mixed text fragments (`MSSDOW`, `WEV`) suggesting polyglot-like overlap.

**Dependencies:** Exercises `libblkid` filesystem recognizers (at least exFAT, likely BitLocker/NTFS-adjacent logic) plus generic superblock scanning and string/offset validators.

**Integration role:** Stored under `test_blkid_fuzz_files`; used as a regression input so previously found crash/UB paths stay covered in CI fuzz tests.

**Risks:** Signature collisions across formats can trigger wrong parser path, offset miscalculation, integer/length issues, and deep scan behavior on corrupted fields.

**Study notes:** Inspect with `xxd`, `strings -a`, and offset mapping of each magic to see which probe accepts first; useful for probe-order and false-positive analysis.

---

## [oss-fuzz-53142](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-53142)
**Purpose:** Minimal NTFS-themed fuzz seed aimed at boot-parameter-block parsing robustness.

**Important symbols/configuration:**
- Clear `NTFS` OEM signature.
- Mostly sparse/padded bytes with malformed high-byte regions.

**Dependencies:** NTFS probe path in `libblkid`, especially BPB field decoding and sanity checks on sector/cluster geometry.

**Integration role:** Regression artifact from OSS-Fuzz issue `53142`, retained to prevent reintroduction of parser crash/UB.

**Risks:** Truncated/invalid BPB values can cause divide-by-zero, out-of-range offsets, or invalid size arithmetic if guards regress.

**Study notes:** Confirm which exact NTFS fields are garbage vs zeroed; correlate with NTFS probe validation branches.

---

## [oss-fuzz-53149](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-53149)
**Purpose:** Large, mostly-zero crafted image targeting ISO9660/HFS-style probing and repeated descriptor handling.

**Important symbols/configuration:**
- Multiple `CD001` primary volume descriptor signatures.
- Repeated long label text (`LINUX`, `ThisWonderfulLabelIsVeryVeryLong`).
- Creator strings referencing `ISO 9660_HFS` and `CDRKIT TEAM`.
- Many duplicated descriptor-like blocks and huge zero padding.

**Dependencies:** `libblkid` ISO9660/HFS-related recognizers, volume descriptor iteration logic, text decoding (ASCII/UCS-2-like fields), and label length handling.

**Integration role:** Regression corpus item for OSS-Fuzz bug `53149`; likely protects against loop/offset bugs when descriptor blocks repeat or are partially malformed.

**Risks:** Repetition-heavy descriptors can trigger excessive scanning, duplicate-acceptance bugs, parser desynchronization, or memory/time blowups in weakly bounded loops.

**Study notes:** Map descriptor offsets and count loops/iterations in probe code; test reduced/minimized variants to isolate the crashing structure.

---

## [oss-fuzz-53160](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-53160)
**Purpose:** Another NTFS-focused malformed seed, likely variant coverage for a related parser bug family.

**Important symbols/configuration:**
- `NTFS` signature present.
- Sparse payload with scattered nonzero bytes and corrupted-looking tail bytes.

**Dependencies:** Same NTFS probe surface as `53142`, but likely different path through field validation or metadata size checks.

**Integration role:** Regression seed tied to OSS-Fuzz issue `53160`, ensuring variant malformed NTFS layouts remain tested.

**Risks:** Near-empty-but-signed inputs can pass early magic checks, then fail later with unsafe reads if bound checks are incomplete.

**Study notes:** Diff structurally against `53142` (field-by-field) to identify which bytes drive distinct code branches.

---

## [oss-fuzz-55282](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-55282)
**Purpose:** Very large mixed-structure fuzz seed for broad blkid probe hardening, not a single clean filesystem image.

**Important symbols/configuration:**
- Dominant zero padding with embedded high-entropy islands.
- `MSWIN4.1` OEM string appears (common FAT boot sector marker).
- `Label` string and table-like integer regions suggest crafted directory/allocation metadata fragments.
- Multiple repeated long sparse regions likely forcing long-scan behavior.

**Dependencies:** FAT/vfat-related probing is strongly suggested; additional generic probe dispatch, bounds checking, and size arithmetic paths are likely exercised.

**Integration role:** OSS-Fuzz regression corpus item (`55282`) to lock in a fix for crash/timeout/UB on oversized sparse malformed media blobs.

**Risks:** Oversized sparse inputs can expose integer overflow, seek/offset wrap, pathological loops, and heavy CPU scans across many probe candidates.

**Study notes:** Use `strings -a`, `binwalk`, and offset-indexed hex views to segment “structured islands”; then map each island to probe modules to understand why this seed is high-value.

