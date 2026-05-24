# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/006-partitioned-loopdev/partition-1g-1g

Source group: `group-001099-879aa4bb1a58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/006-partitioned-loopdev/partition-1g-1g`

**Purpose**
- Fixture disk image used by the mkfs test to validate handling of partitioned loop devices.
- Intended to be copied to a temp file and resized to `2g` before loop setup with partition scanning.

**Important symbols/configuration**
- No textual symbols; this is binary data.
- Name suggests a layout like “1G + 1G” partitions, but exact partition table type/offsets are not visible from provided chunk.

**Dependencies**
- Consumed by `test.sh` via `cp partition-1g-1g img`.
- Interpreted by kernel/`losetup --partscan` as a partitioned block image.

**Integration role**
- Provides deterministic partition metadata so `/dev/loopXpY` device nodes appear for subsequent `mkfs.btrfs` and `dump-super` checks.

**Risks**
- Opaque binary fixture is hard to audit and easy to accidentally corrupt.
- Partition parsing behavior can vary across kernel/util-linux versions.

**Study notes**
- To understand exact layout, inspect with tools like `fdisk -l`, `parted -s print`, or `hexdump` on the fixture in a local environment.

---

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/006-partitioned-loopdev/test.sh`

**Purpose**
- Regression/coverage test: ensure btrfs mkfs tooling works on partitions exposed from a loop device with `--partscan`.

**Important symbols/configuration**
- `source "$TEST_TOP/common"`: pulls shared test harness helpers.
- `losetup --help | grep -q 'partscan'`: feature gate; skips test if unsupported.
- `check_prereq mkfs.btrfs`: ensures required binary exists.
- `setup_root_helper` + `$SUDO_HELPER`: enables privileged operations in test harness.
- `_mktemp_local img`, `cp ...`, `truncate -s2g img`: prepares mutable image file.
- `loopdev=$(... losetup --partscan --find --show img)`: creates loop device and triggers partition node creation.
- `for looppart in $(ls /dev/"$base"?*)`: enumerates detected partition devices.
- Per partition:
  - `mkfs.btrfs -f "$looppart"`
  - `btrfs inspect-internal dump-super "$looppart"`
- Cleanup: detach loop (`losetup -d`) and remove temp image.

**Dependencies**
- Runtime tools: `losetup`, `basename`, `ls`, `truncate`, shell coreutils.
- Project binaries: `mkfs.btrfs`, `btrfs`.
- Linux `/dev` semantics for loop partition naming (expects `loop0p1` style).

**Integration role**
- Part of `mkfs-tests/006-partitioned-loopdev`; validates device-discovery path before filesystem creation and superblock inspection.

**Risks**
- `ls /dev/"$base"?*` is brittle:
  - may match unintended nodes,
  - unsafe if no matches (shell expansion behavior depends on options),
  - ordering is lexical, not guaranteed semantic.
- Assumes naming pattern with suffix after base; may fail on atypical device naming.
- Cleanup is non-trapped; abrupt failure could leave attached loop devices.

**Study notes**
- Compare with neighboring mkfs tests for consistent error handling and globbing robustness.
- Consider whether harness has wrappers for safe device enumeration and trap-based cleanup.

