# Research: sources/base-system/systemd/test/test-fstab-generator/test-15-partuuid.expected/systemd-fsck-root.service

Source group: `group-009069-2176327a019d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-15-partuuid.expected/sysroot.mount`

**Purpose**
- Expected generated mount unit for initrd root mounting when kernel cmdline resolves root by `PARTUUID`.
- Verifies `systemd-fstab-generator` emits correct ordering and fsck linkage for `/sysroot`.

**Important symbols / configuration**
- `SourcePath=/proc/cmdline`: generation source is kernel cmdline, not static `/etc/fstab`.
- `What=/dev/disk/by-partuuid/3f5ad593-...`
- `Where=/sysroot`
- `Options=ro` (read-only root in initrd stage).
- Ordering/requirements:
- `Before=initrd-root-fs.target`
- `After=imports.target`
- `Requires=systemd-fsck-root.service`
- `After=systemd-fsck-root.service`
- `After=blockdev@dev-disk-by\x2dpartuuid-....target`

**Dependencies**
- Hard dependency on generated `systemd-fsck-root.service`.
- Device availability dependency via escaped blockdev target name for the PARTUUID symlink.

**Integration role**
- Bridges early-boot device discovery and root fs mounting in initrd flow.
- Ensures fsck is completed before mounting root and before `initrd-root-fs.target` continues.

**Risks / edge cases**
- Ordering mistakes can cause mount before fsck or before device readiness.
- Escaped unit-name correctness (`\x2d`) is critical; mismatch breaks dependency wiring.
- Assumes stable `/dev/disk/by-partuuid/*` presence in initrd environment.

**Study notes**
- Compare with UUID/LABEL test variants to understand generator normalization differences.
- Trace how `blockdev@...target` is derived from device path escaping rules.

---

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-15-partuuid.expected/systemd-fsck-root.service`

**Purpose**
- Expected generated fsck service unit for root device addressed by `PARTUUID`.
- Validates generator emits correct root-check service semantics in early boot.

**Important symbols / configuration**
- `Description=File System Check on /dev/disk/by-partuuid/...`
- `DefaultDependencies=no` (manual early-boot ordering control).
- `BindsTo=...device` ties service lifetime to the root device unit.
- `After=initrd-root-device.target local-fs-pre.target ...device`
- `Conflicts=shutdown.target`, `Before=shutdown.target`
- Service behavior:
- `Type=oneshot`, `RemainAfterExit=yes`
- `ExecStart=/usr/lib/systemd/systemd-fsck /dev/disk/by-partuuid/...`
- `TimeoutSec=infinity`
- `ImportCredential=fsck.*`

**Dependencies**
- Depends on the specific device unit created from PARTUUID path.
- Ordered within initrd/local-fs-pre boot graph; consumed by `sysroot.mount`.

**Integration role**
- Performs required root filesystem check before root mount.
- Serves as prerequisite for `sysroot.mount` via `Requires`/`After` in the mount unit.

**Risks / edge cases**
- Infinite timeout can stall boot indefinitely on problematic media.
- Incorrect device unit escaping or missing symlink prevents fsck execution.
- `DefaultDependencies=no` requires precise explicit ordering; regressions are easy if targets change.

**Study notes**
- Useful reference for how generator encodes device-bound fsck units.
- Check related tests for fsck omission conditions (e.g., fsck passno or `nofail`-like scenarios) to understand conditional generation boundaries.

