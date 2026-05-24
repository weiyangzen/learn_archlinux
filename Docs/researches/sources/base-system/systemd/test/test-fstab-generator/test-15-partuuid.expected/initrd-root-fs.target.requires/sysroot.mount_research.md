# Research: sources/base-system/systemd/test/test-fstab-generator/test-15-partuuid.expected/initrd-root-fs.target.requires/sysroot.mount

Source group: `group-009071-10247064f53d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-15-partuuid.expected/initrd-root-fs.target.requires/sysroot.mount`

**Purpose**
- Golden/expected output fixture for `systemd-fstab-generator` tests.
- Verifies initrd root mount unit generation when root is identified by `PARTUUID`.

**Important symbols/configuration**
- `[Unit]`
  - `SourcePath=/proc/cmdline`: generator input is kernel command line.
  - `Before=initrd-root-fs.target`: mount must be ready before initrd root-fs target.
  - `After=imports.target`: ordering dependency on imports.
  - `Requires=systemd-fsck-root.service` and `After=systemd-fsck-root.service`: root fs check is required and ordered first.
  - `After=blockdev@dev-disk-by\x2dpartuuid-...target`: waits for device availability unit (escaped unit name form).
- `[Mount]`
  - `What=/dev/disk/by-partuuid/...`: stable device identity via PARTUUID.
  - `Where=/sysroot`: initrd handoff mountpoint.
  - `Options=ro`: root mounted read-only at this stage.

**Dependencies**
- `systemd-fsck-root.service`
- `imports.target`
- block device target for `/dev/disk/by-partuuid/...`
- `initrd-root-fs.target` (ordering relationship)

**Integration role**
- Part of `test-fstab-generator` expected tree.
- Ensures generator emits correct unit content, ordering, and dependency wiring for initrd root mounts by PARTUUID.

**Risks / fragility**
- Highly order-sensitive; small generator ordering changes can break this fixture.
- Escaped unit-name encoding (`\x2d`) is easy to regress.
- Hardcoded UUID and exact directive set make the test strict against benign formatting/ordering shifts.

**Study notes**
- Useful reference for how kernel cmdline-derived root mounts differ from static fstab input.
- Demonstrates systemd unit-name escaping and initrd boot sequencing around fsck + block device readiness.

