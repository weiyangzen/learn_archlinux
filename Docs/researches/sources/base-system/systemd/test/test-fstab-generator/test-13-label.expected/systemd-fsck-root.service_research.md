# Research: sources/base-system/systemd/test/test-fstab-generator/test-13-label.expected/systemd-fsck-root.service

Source group: `group-009061-d8aebf010567`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-13-label.expected/sysroot.mount`

**Purpose**
- Expected generated mount unit for initrd root mount (`/sysroot`) when root is specified by filesystem label (`Root`) on kernel cmdline.
- Validates `systemd-fstab-generator` output shape and ordering for label-based root discovery.

**Important symbols / configuration**
- `SourcePath=/proc/cmdline`: confirms unit is derived from kernel parameters, not static `/etc/fstab`.
- `What=/dev/disk/by-label/Root`: stable symlink path for root block device.
- `Where=/sysroot`: initrd staging mount point before switch-root.
- `Options=ro`: root is mounted read-only initially.
- Ordering:
  - `Before=initrd-root-fs.target` ensures mount is ready before root-fs target.
  - `After=imports.target` and `After=blockdev@dev-disk-by\x2dlabel-Root.target` delay mount until import/block-device readiness.
- Integrity dependency:
  - `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service` enforces fsck before mount.

**Dependencies**
- Generated fsck unit: `systemd-fsck-root.service`.
- Device readiness target: `blockdev@dev-disk-by\x2dlabel-Root.target`.
- Initrd boot target graph: `initrd-root-fs.target`, `imports.target`.

**Integration role**
- Bridges cmdline root specification into concrete initrd unit topology.
- Coordinates device availability + fsck + mount ordering for early boot reliability.

**Risks / edge cases**
- Label collisions (`Root` not unique) can mount wrong filesystem.
- Missing label symlink or delayed udev population can stall boot dependency chain.
- Forced `ro` may require later remount logic; failure there can impact writable root transition.

**Study notes**
- Compare with UUID/PARTUUID expected outputs to see generator differences in `What=` and dependency naming.
- Inspect escaping (`\x2d`) behavior for device unit names to understand path-to-unit conversion rules.

---

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-13-label.expected/systemd-fsck-root.service`

**Purpose**
- Expected generated fsck service for root device identified by label.
- Ensures root filesystem check is represented as an explicit oneshot unit in initrd flow.

**Important symbols / configuration**
- `Description=File System Check on /dev/disk/by-label/Root`: human-readable binding to resolved root path.
- `DefaultDependencies=no`: explicit early-boot ordering, avoiding normal service defaults.
- `BindsTo=dev-disk-by\x2dlabel-Root.device`: service lifecycle tied to device presence.
- `After=... dev-disk-by\x2dlabel-Root.device` and `Before=shutdown.target`: strict ordering.
- `ExecStart=/usr/lib/systemd/systemd-fsck /dev/disk/by-label/Root`: concrete checker invocation.
- `TimeoutSec=infinity`: fsck is allowed to run until completion.
- `ImportCredential=fsck.*`: supports credential-based fsck behavior/config injection.

**Dependencies**
- Device unit: `dev-disk-by\x2dlabel-Root.device`.
- Early boot targets: `initrd-root-device.target`, `local-fs-pre.target`.
- Shutdown integration: `Conflicts=shutdown.target`, `Before=shutdown.target`.

**Integration role**
- Safety gate before `sysroot.mount` (which requires/after this service).
- Encapsulates root fs validation in generator-produced boot graph for label-based root boot.

**Risks / edge cases**
- Infinite timeout can hang boot indefinitely on problematic media/filesystems.
- If fsck binary/path mismatches target environment, boot can fail early.
- Device flapping can stop service via `BindsTo`, impacting mount progression.

**Study notes**
- Track how generator decides when to emit fsck units (fs type / passno / cmdline flags).
- Compare with non-root fsck unit generation to understand root-specific policy differences (naming, dependencies, docs references).

