# Research: sources/base-system/systemd/test/test-fstab-generator/test-14-uuid.expected/systemd-fsck-root.service

Source group: `group-009065-61b0efa6c3fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/test-fstab-generator/test-14-uuid.expected/sysroot.mount`

**Purpose**
- Expected generated mount unit for initrd root mount (`/sysroot`) when root is specified by UUID on kernel cmdline (`SourcePath=/proc/cmdline`).
- Serves as golden output for `test-fstab-generator` (`test-14-uuid`).

**Important symbols / configuration**
- `[Unit]`
  - `Before=initrd-root-fs.target`: ensures mount completes before initrd root-fs target.
  - `After=imports.target`: ordering after import setup.
  - `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service`: hard dependency on fsck success path.
  - `After=blockdev@dev-disk-by\x2duuid-...target`: device availability ordering via escaped unit name.
- `[Mount]`
  - `What=/dev/disk/by-uuid/...`: stable device identity (UUID indirection).
  - `Where=/sysroot`: initrd root staging mountpoint.
  - `Options=ro`: read-only root mount in this scenario.

**Dependencies**
- Depends on generated `systemd-fsck-root.service`.
- Indirect dependency on UUID-backed block device target.

**Integration role**
- Connects kernel cmdline root selection to systemd initrd boot ordering and mount activation.
- Validates generator behavior for UUID parsing + unit escaping.

**Risks / edge concerns**
- UUID mismatch or missing symlink breaks device target ordering and mount.
- Incorrect escaping (`\x2d`) would break unit name linkage.
- `ro` default may surprise downstream steps if rw expected later.

**Study notes**
- Compare this fixture with non-UUID and LABEL/PARTUUID test fixtures to map generator translation rules.
- Track `Requires` vs `After` semantics here: both are used intentionally for readiness + ordering.

---

## `sources/base-system/systemd/test/test-fstab-generator/test-14-uuid.expected/systemd-fsck-root.service`

**Purpose**
- Expected generated fsck service for root device identified by UUID.
- Golden test artifact ensuring `systemd-fstab-generator` emits correct pre-mount integrity check unit.

**Important symbols / configuration**
- `[Unit]`
  - `DefaultDependencies=no`: explicit early-boot dependency model.
  - `BindsTo=...device`: service lifecycle tied to root device presence.
  - `After=initrd-root-device.target local-fs-pre.target ...device`: runs after root device/pre-fs milestones.
  - `Conflicts=shutdown.target` + `Before=shutdown.target`: correct shutdown interaction.
- `[Service]`
  - `Type=oneshot`, `RemainAfterExit=yes`: single check action retained as active state.
  - `ExecStart=/usr/lib/systemd/systemd-fsck /dev/disk/by-uuid/...`: concrete fsck invocation target.
  - `TimeoutSec=infinity`: no timeout cutoff for fsck.
  - `ImportCredential=fsck.*`: credential-based fsck tuning/hooks.

**Dependencies**
- Hard-bound to `dev-disk-by\x2duuid-...device`.
- Ordered relative to initrd and local-fs-pre targets; consumed by `sysroot.mount` via `Requires/After`.

**Integration role**
- Gatekeeper for root filesystem health before mounting `/sysroot`.
- Encodes generator’s UUID-to-device-unit transformation consistency.

**Risks / edge concerns**
- Infinite timeout can stall boot indefinitely on pathological fsck/device states.
- If device unit naming or symlink resolution diverges, fsck unit won’t trigger correctly.
- Credentials import introduces behavior variance if `fsck.*` credentials are injected.

**Study notes**
- Correlate with `man systemd-fsck-root.service` and generator tests for when fsck is omitted (e.g., passno/flags scenarios).
- Useful anchor for understanding early-boot unit graph: `device -> fsck-root -> sysroot.mount`.

