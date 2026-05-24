# Research: sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-nopad-4K-le.err

Source group: `group-009316-6ab4a81faaaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/expected/cramfs/doubles`
- Purpose: Golden stdout for a basic cramfs lifecycle test (`create mountpoint`, `create image`, `umount`), likely validating duplicate handling or repeated mount workflow stability.
- Important symbols/config: Step markers only; no return codes or stderr expectations here.
- Dependencies/integration: Compared by test harness against command pipeline using `mkfs.cramfs`, `mount`, and `umount`.
- Risks: Very output-format sensitive; any wording change in test script breaks expectation.
- Study notes: This file is a control-flow transcript, not a filesystem correctness oracle.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-nopad-4K-be`
- Purpose: Expected exit codes for bad-header checks on big-endian cramfs with no padding and 4K size boundary.
- Important symbols/config: Sizes tested: `0, 75, 76, 4095, 4096, 4097, 4294967295`; `ret: 0` only at `4096`, else `ret: 4`.
- Dependencies/integration: Contracts `fsck.cramfs` exit behavior under malformed header/length scenarios.
- Risks: Exit-code semantics are strict; upstream fsck behavior changes would invalidate.
- Study notes: `4096` acts as valid boundary; off-by-one values fail.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-nopad-4K-be.err`
- Purpose: Expected stderr text paired with the previous exit-code test.
- Important symbols/config: Error strings include `superblock size too small`, `file extends past end of filesystem`, `crc error`, `file length too short`.
- Dependencies/integration: Binds fsck diagnostics to exact malformed-size cases.
- Risks: Message text localization/rewording breaks tests even if behavior is still correct.
- Study notes: Transition points map cleanly to parsing stage: tiny sizes fail superblock checks; mid-range hits extent/CRC; oversize sentinel hits file-length check.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-nopad-4K-le`
- Purpose: Same matrix as big-endian case but for little-endian.
- Important symbols/config: Identical return map (`0` only at `4096`, `4` otherwise).
- Dependencies/integration: Verifies endian-independent fsck status handling.
- Risks: Hidden endianness regressions may show only in stderr, not exit code.
- Study notes: Exit semantics are symmetric across endianness for this case set.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-nopad-4K-le.err`
- Purpose: Little-endian stderr expectations for bad-header no-pad 4K run.
- Important symbols/config: Same diagnostic strings and size mapping as big-endian file.
- Dependencies/integration: Ensures parser/validator emits consistent diagnostics across endian modes.
- Risks: Coupling to exact phrasing.
- Study notes: Confirms no endian-specific error-text divergence in these malformed cases.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-pad-4K-be`
- Purpose: Exit-code expectations for padded header layout at 4K boundary, big-endian.
- Important symbols/config: Sizes `76, 587, 588, 4095, 4096, 4097, 4294967295`; only `4096` passes.
- Dependencies/integration: Validates behavior when header includes padding assumptions.
- Risks: Threshold constants (`76/588`) are fragile if struct layout logic changes.
- Study notes: Padding shifts minimum acceptable header region compared to nopad case.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-pad-4K-be.err`
- Purpose: Stderr oracle for padded 4K big-endian bad-header test.
- Important symbols/config: `superblock size too small` now applies up to `587`; `588` transitions to extent/CRC errors.
- Dependencies/integration: Ties header-size thresholds to diagnostics.
- Risks: Overfits exact validation order.
- Study notes: Useful for inferring internal check sequence and cutoff values.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-pad-4K-le`
- Purpose: Little-endian exit-code matrix for padded 4K case.
- Important symbols/config: Same return pattern as big-endian (`4096` valid only).
- Dependencies/integration: Cross-endian consistency check for padded-header rules.
- Risks: Endian-specific parser regressions may be masked if only exit codes observed.
- Study notes: Confirms symmetric status-code behavior.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-pad-4K-le.err`
- Purpose: Little-endian stderr oracle for padded 4K scenario.
- Important symbols/config: Same thresholds and messages as big-endian stderr counterpart.
- Dependencies/integration: Verifies diagnostic parity across endianness.
- Risks: String-level brittleness.
- Study notes: Reinforces that cutoff logic is format-based, not endian-branch-specific.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-pad-64K-be`
- Purpose: Exit-code expectations for padded header with 64K size boundary, big-endian.
- Important symbols/config: Sizes `76, 587, 588, 65535, 65536, 65537, 4294967295`; only `65536` succeeds.
- Dependencies/integration: Validates behavior under larger block/size context.
- Risks: Depends on boundary constant (`65536`) and exact failure mapping.
- Study notes: Mirrors 4K pattern with boundary scaled to 64K.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-pad-64K-be.err`
- Purpose: Stderr mapping for 64K padded big-endian test.
- Important symbols/config: `65535` yields extent/CRC; `65537` and max-u32 yield file-length-short.
- Dependencies/integration: Ensures fsck’s staged validation emits expected diagnostics at 64K edges.
- Risks: Changes in overflow handling or errno-text can break.
- Study notes: Captures off-by-one behavior around 64K validity point.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-pad-64K-le`
- Purpose: Little-endian exit-code matrix for 64K padded case.
- Important symbols/config: Same as big-endian; only `65536` passes.
- Dependencies/integration: Endian parity for 64K header validation.
- Risks: Same strictness concerns as other exit-code oracles.
- Study notes: Confirms status behavior is structurally consistent across endian modes.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header-pad-64K-le.err`
- Purpose: Little-endian stderr oracle for 64K padded run.
- Important symbols/config: Message/size mapping identical to big-endian peer.
- Dependencies/integration: Completes symmetric test matrix (pad+nopad × 4K/64K × be/le).
- Risks: Diagnostic text coupling.
- Study notes: Good reference for expected fsck messaging taxonomy.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-bad-header.err`
- Purpose: Empty stderr expectation file.
- Important symbols/config: Intentionally blank content.
- Dependencies/integration: Asserts no stderr output for its paired test.
- Risks: Any incidental warning/noise in tool output will fail test.
- Study notes: Empty-oracle files are useful to detect regressions in noiseless paths.

## `sources/base-system/util-linux/tests/expected/cramfs/fsck-endianness`
- Purpose: High-level transcript for creating/extracting little- and big-endian cramfs images and validating deterministic digests.
- Important symbols/config: Includes two hashes (`bc0b7b...` and `4666f0...`) and step labels (`extract`, `create`).
- Dependencies/integration: Exercises `mkfs.cramfs` + extraction/check tooling across endian conversions.
- Risks: Hash expectations depend on deterministic image layout and metadata normalization.
- Study notes: Validates round-trip interoperability, not only parseability.

## `sources/base-system/util-linux/tests/expected/cramfs/mkfs`
- Purpose: Comprehensive golden output for cramfs creation, mounting, listing, and data integrity verification on a large synthetic tree.
- Important symbols/config: Massive MD5 inventory (original vs new data), loop device setup, `fsck` check, `mount`, and directory listings (`dir-000`..`dir-110`, `data.000`..`data.010`), normalized timestamps around epoch.
- Dependencies/integration: Integrates `mkfs.cramfs`, loop/mount stack, `ls`, `md5sum`, and likely extraction/copy path used by util-linux test harness.
- Risks: Highly brittle against environment differences (locale, `ls` format, permissions display, timestamp formatting, root ownership, compression determinism).
- Study notes: Core invariant is content identity after image round-trip; duplicate MD5 blocks before/after demonstrate no corruption despite compression and mounting.

## `sources/base-system/util-linux/tests/expected/cramfs/mkfs-endianness`
- Purpose: Byte-level oracle showing hexdump of little-endian and big-endian cramfs images.
- Important symbols/config: Magic bytes differ by endianness (`45 3d cd 28` vs `28 cd 3d 45`), header fields reorder accordingly, payload/compressed blocks largely identical.
- Dependencies/integration: Requires deterministic `mkfs.cramfs` output and a stable hex dump tool format.
- Risks: Any header-field layout change, padding policy change, or hexdump formatting variation causes failure.
- Study notes: Strong low-level regression guard for on-disk format encoding and endian serialization correctness.

