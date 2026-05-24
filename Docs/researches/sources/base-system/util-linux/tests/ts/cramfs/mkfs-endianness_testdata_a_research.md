# Research: sources/base-system/util-linux/tests/ts/cramfs/mkfs-endianness_testdata_a

Source group: `group-009414-d70e468892c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/cramfs/cramfs-big.img`
- **Purpose:** Golden cramfs image in **big-endian** format used by endianness/fsck tests.
- **Important symbols/configuration:** Contains `Compressed ROMFS` superblock text; directory/file names visible in dump (`dirA`, `dirB`, `a`, `b`); appears built with 4K block assumptions in related tests.
- **Dependencies:** Consumed by `fsck-endianness` (and potentially other cramfs regression checks).
- **Integration role:** Serves as fixed binary fixture to validate extraction/rebuild correctness across endian conversion.
- **Risks:** Binary fixture is opaque; accidental regeneration or line-ending/tool corruption would invalidate checksum-based expectations.
- **Study notes:** Compare with `cramfs-little.img` plus `mkfs-endianness` hexdumps to map header fields and byte-order differences.

## `sources/base-system/util-linux/tests/ts/cramfs/cramfs-little.img`
- **Purpose:** Golden cramfs image in **little-endian** format paired with the big-endian fixture.
- **Important symbols/configuration:** Same visible filesystem payload pattern (`Compressed ROMFS`, `dirA/dirB/a/b`), but header field byte order differs.
- **Dependencies:** Used directly by `fsck-endianness`.
- **Integration role:** Baseline input for cross-endian extract + rebuild testing.
- **Risks:** Same binary-fixture fragility; any silent edits break reproducibility.
- **Study notes:** Diff this against `cramfs-big.img` at superblock/inode fields to understand endian-sensitive parsing paths.

## `sources/base-system/util-linux/tests/ts/cramfs/doubles`
- **Purpose:** Regression test for creating/mounting cramfs with duplicate-content files (`a`, `b` both `"hello"`), likely exercising dedup/compression behavior without explicit assertions.
- **Important symbols/configuration:** `TS_CMD_MKCRAMFS`, `TS_CMD_MOUNT`, `TS_CMD_UMOUNT`; root-only via `ts_skip_nonroot`; loop support check via `ts_check_losetup`; `umask 133`; `chgrp -R 0`.
- **Dependencies:** Shared test harness (`functions.sh`), mount helpers (`ts_mount`, `ts_is_mounted`), cramfs tooling.
- **Integration role:** Smoke test that image creation and read-only mount succeed for a minimal duplicated-data tree.
- **Risks:** No payload/content verification after mount; could miss subtle data-layout regressions. Uses unquoted expansions in places.
- **Study notes:** If strengthening, add checksum/content checks from mounted tree and assert expected inode/link/compression behavior.

## `sources/base-system/util-linux/tests/ts/cramfs/fsck-bad-header`
- **Purpose:** Fuzz-like boundary test for `fsck.cramfs` handling of corrupted size fields in the header.
- **Important symbols/configuration:** `num2binary()` encodes 32-bit values in `be`/`le`; `fsck_loop_sizes()` patches image bytes with `dd` at `seek=4` (nopad) or `seek=516` (pad); tests sizes around lower bounds, block boundaries, and `4294967295`.
- **Dependencies:** `mkcramfs`, `fsck.cramfs`, `dd`, harness subtest API (`ts_init_subtest`, `ts_finalize_subtest`).
- **Integration role:** Validates robust header validation across endian modes and padded/non-padded images.
- **Risks:** Logs return codes but does not assert exact expected codes/messages; may allow behavior drift if output contracts change.
- **Study notes:** Map tested thresholds (`75/76`, `587/588`, `blocksize±1`) to cramfs format minimum-size rules for clearer intent documentation.

## `sources/base-system/util-linux/tests/ts/cramfs/fsck-endianness`
- **Purpose:** Verifies `fsck.cramfs` can extract known images of one endianness and `mkcramfs` can rebuild them in the opposite endianness.
- **Important symbols/configuration:** Fixtures `cramfs-little.img` and `cramfs-big.img`; `test_image(from,to,image)` pipeline uses `--extract`, `-N`, `-b 4096`; records first verbose token and MD5 of rebuilt image.
- **Dependencies:** `mkcramfs`, `fsck.cramfs`, `TS_HELPER_MD5`, root requirement.
- **Integration role:** Cross-tool interoperability check between parser/extractor and image creator across endian transitions.
- **Risks:** Script records MD5 but does not compare against an expected constant in-script; depends on external expected-output harness matching.
- **Study notes:** Confirm expected MD5 lines are asserted by `.expect` artifacts in the util-linux test framework.

## `sources/base-system/util-linux/tests/ts/cramfs/mkfs`
- **Purpose:** End-to-end cramfs creation/mount validation with deterministic tree generation and checksum-oriented output.
- **Important symbols/configuration:** Computes expected image MD5 from `byte-order` + `pagesize`; creates `dir-000..110` and `data.000..010`; sets label `testCramfs`; uses `losetup`, `blkid`, mount by label (`-L`), and file MD5 listings pre/post image.
- **Dependencies:** `mkcramfs`, `mount`, `umount`, `blkid`, `TS_HELPER_MD5`, `TS_HELPER_SYSINFO`, root + loop device.
- **Integration role:** Broad regression guard for mkfs determinism, filesystem detectability, mountability, and file-content preservation.
- **Risks:** Expected image MD5 is platform-dependent (endianness/page size) and may still vary with tooling/version details; unknown platforms only warn. Many unquoted vars.
- **Study notes:** Strong signal comes from comparing file-level MD5 lists before/after mount; image-level MD5 is stricter and more brittle.

## `sources/base-system/util-linux/tests/ts/cramfs/mkfs-endianness`
- **Purpose:** Generates little- and big-endian cramfs images from fixed input and dumps full hexdump for byte-level comparison.
- **Important symbols/configuration:** `test_image()` runs `mkcramfs -N <endian> -b 4096` then `hexdump -C`; input files `mkfs-endianness_testdata_a/b` under `dirA/dirB`.
- **Dependencies:** `mkcramfs`, `hexdump`, root requirement, shared harness.
- **Integration role:** Produces canonical textual binary traces used to verify endian encoding behavior.
- **Risks:** No explicit assertion in script itself; relies on expected output comparison. Unquoted paths in several commands.
- **Study notes:** Useful companion to `cramfs-*.img` fixtures for understanding exact field ordering and data block placement.

## `sources/base-system/util-linux/tests/ts/cramfs/mkfs-endianness_testdata_a`
- **Purpose:** Controlled small-ish text payload for endian test image generation.
- **Important symbols/configuration:** Repeated `"Testing cramfs ... Endianness check"` string; shorter/truncated ending (`"Testing cramfs "`), likely intentional to produce non-uniform tail block.
- **Dependencies:** Copied by `mkfs-endianness` into test tree.
- **Integration role:** Ensures repeatable compression/input characteristics for hexdump comparisons.
- **Risks:** Any text change alters output image bytes and invalidates expected hexdump baselines.
- **Study notes:** Tail irregularity likely helps catch boundary handling differences versus purely uniform content.

## `sources/base-system/util-linux/tests/ts/cramfs/mkfs-endianness_testdata_b`
- **Purpose:** Larger repetitive payload paired with `_a` to diversify file sizes/content in endian image generation.
- **Important symbols/configuration:** Many repeated identical lines; ends with truncated `"Testing cramfs 123456789"` tail.
- **Dependencies:** Also copied by `mkfs-endianness`.
- **Integration role:** Provides a longer file to exercise multi-block compression/index metadata and endian-sensitive offsets.
- **Risks:** High repetitiveness can mask some compression bugs if only one data pattern is tested; fixture edits are baseline-breaking.
- **Study notes:** Combined with `_a`, gives two-size corpus for comparing directory entries, inode tables, and data offset encoding between endian modes.

