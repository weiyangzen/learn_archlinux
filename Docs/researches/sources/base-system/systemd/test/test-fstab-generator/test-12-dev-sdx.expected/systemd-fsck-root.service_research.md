# Research: sources/base-system/systemd/test/test-fstab-generator/test-12-dev-sdx.expected/systemd-fsck-root.service

Source group: `group-009057-6c9b2c41070b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-fstab-generator/test-12-dev-sdx.expected/sysroot.mount`

**Purpose**
- Expected generated mount unit for initrd root mount (`/sysroot`) in the `test-fstab-generator` scenario using `/dev/sdx1`.
- Verifies how `systemd-fstab-generator` translates kernel cmdline/fstab-style root info into a mount unit.

**Important symbols / configuration**
- `SourcePath=/proc/cmdline`: generation is driven by kernel command-line source.
- `Before=initrd-root-fs.target`: root mount must be ready before initrd root-fs target.
- `After=imports.target`: delays mount until import jobs complete.
- `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service`: enforces fsck before mounting root.
- `After=blockdev@dev-sdx1.target`: waits for block device readiness abstraction.
- `[Mount] What=/dev/sdx1`, `Where=/sysroot`, `Options=ro`: root is mounted read-only in initrd phase.

**Dependencies**
- Hard runtime dependency on generated `systemd-fsck-root.service`.
- Ordering dependency on device-target activation and imports phase.

**Integration role**
- Core link in early-boot chain: device availability -> fsck -> mount `/sysroot` -> `initrd-root-fs.target`.

**Risks**
- Uses raw device node (`/dev/sdx1`), which may be less stable than UUID/LABEL naming in real deployments.
- `Options=ro` requires later remount/rw transition elsewhere; if missing, boot may continue with read-only root unexpectedly.

**Study notes**
- This file is test oracle output; compare exact ordering/dependency lines when validating generator behavior changes.
- Relationship with `systemd-fsck-root.service` is intentional and should remain synchronized.

---

### `sources/base-system/systemd/test/test-fstab-generator/test-12-dev-sdx.expected/systemd-fsck-root.service`

**Purpose**
- Expected generated fsck service unit for checking `/dev/sdx1` before root mount in initrd.

**Important symbols / configuration**
- `DefaultDependencies=no`: opts out of normal service dependency set for strict early-boot control.
- `BindsTo=dev-sdx1.device`: service lifecycle tied to the device presence.
- `After=... dev-sdx1.device` and `Before=shutdown.target`: explicit boot/shutdown ordering.
- `ExecStart=/usr/lib/systemd/systemd-fsck /dev/sdx1`: concrete check command.
- `Type=oneshot`, `RemainAfterExit=yes`: runs once, then stays active as completed.
- `TimeoutSec=infinity`: no timeout cutoff for fsck duration.
- `ImportCredential=fsck.*`: supports credential-driven fsck configuration inputs.

**Dependencies**
- Device unit `dev-sdx1.device`.
- Early boot targets: `initrd-root-device.target`, `local-fs-pre.target`.
- Shutdown interaction via `Conflicts=shutdown.target`.

**Integration role**
- Gatekeeper service required by generated root mount unit to ensure root filesystem consistency before mount.

**Risks**
- Infinite timeout can hang boot if fsck blocks or waits for interaction.
- Device-name coupling (`sdx1`) carries same rename/ordering fragility as mount unit.
- `DefaultDependencies=no` increases correctness sensitivity to explicit ordering mistakes.

**Study notes**
- In this test context, correctness is mostly in dependency graph shape, not command complexity.
- Any generator change affecting device binding/order should be checked against this expected file alongside `sysroot.mount`.

