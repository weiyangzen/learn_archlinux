# Research: sources/base-system/systemd/test/test-fstab-generator/test-13-label.expected/initrd-root-fs.target.requires/sysroot.mount

Source group: `group-009063-40768176f0a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-13-label.expected/initrd-root-fs.target.requires/sysroot.mount`

**Purpose**
- Expected generated `sysroot.mount` unit for a systemd `fstab-generator` test case (`test-13-label`), validating initrd root mounting by filesystem label.
- Confirms translation from kernel cmdline (`SourcePath=/proc/cmdline`) into a mount unit with correct ordering and dependencies.

**Important symbols / configuration**
- `[Unit]`
- `SourcePath=/proc/cmdline`: generator input provenance.
- `Before=initrd-root-fs.target`: mount must complete before initrd root-fs target.
- `After=imports.target`: delays until imports complete.
- `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service`: root fs check is mandatory and ordered before mount.
- `After=blockdev@dev-disk-by\x2dlabel-Root.target`: waits for labeled block device target.
- `[Mount]`
- `What=/dev/disk/by-label/Root`: device selection via stable label symlink.
- `Where=/sysroot`: initrd handoff mountpoint.
- `Options=ro`: readonly root in this stage.

**Dependencies**
- Runtime/systemd units: `imports.target`, `systemd-fsck-root.service`, `blockdev@...label-Root.target`, `initrd-root-fs.target`.
- Naming/path dependency on udev-created `/dev/disk/by-label/Root`.

**Integration role**
- Fits into initrd boot pipeline: fsck root device, ensure labeled block device availability, mount root to `/sysroot`, then allow `initrd-root-fs.target` progress.
- Serves as golden expected output to detect regressions in generator behavior.

**Risks / edge cases**
- Label collisions or missing label `Root` can break device resolution.
- Escaped unit name (`\x2d`) correctness is critical for matching blockdev unit.
- Hard requirement on fsck service may fail boot progression if fsck unit behavior changes.
- Read-only mount expectation may diverge if generator logic or cmdline flags change.

**Study notes**
- Compare with sibling expected files for UUID/PARTUUID/PARTLABEL variants to understand identifier-specific dependency naming.
- Cross-check ordering semantics with `systemd-fstab-generator(8)` and `fstab(5)` expectations for initrd root flow.
- Useful anchor for tracing how cmdline root parameters become mount units during early boot.

