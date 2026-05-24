# Research: sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected/mnt-mkfs.mount.requires/systemd-makefs@dev-sdx12.service

Source group: `group-009102-7da4ebb0e5c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected/mnt-mkfs.mount.requires/systemd-makefs@dev-sdx12.service`

### Purpose
Expected generated unit for `systemd-fstab-generator` test coverage: it verifies that a `makefs` path in fstab options yields a `systemd-makefs@.service` instance that creates an `ext4` filesystem on `/dev/sdx12` before mounting `mnt-mkfs.mount`.

### Important symbols / configuration
- `Description=Make File System on %f`: template-style description using `%f` specifier expansion.
- `DefaultDependencies=no`: explicit ordering/dependency model (boot/shutdown edges are manually set).
- `BindsTo=%i.device`, `After=%i.device`: service is tied to device unit lifecycle and waits for device availability.
- `Before=systemd-fsck@%i.service mnt-mkfs.mount`: filesystem creation runs before fsck and before the target mount.
- `Conflicts=shutdown.target`, `Before=shutdown.target`: ensures clean shutdown ordering.
- Service behavior:
  - `Type=oneshot`
  - `RemainAfterExit=yes`
  - `ExecStart=/usr/lib/systemd/systemd-makefs ext4 /dev/sdx12`
  - `TimeoutSec=infinity`

### Dependencies
- Device unit: `%i.device` (instance-bound block device).
- Related units in ordering graph:
  - `systemd-fsck@%i.service`
  - `mnt-mkfs.mount`
  - `shutdown.target`
- Binary dependency: `/usr/lib/systemd/systemd-makefs`.

### Integration role
This file sits under a `.fstab.expected/...` test fixture path, so it is a golden expected output used to validate generator behavior, not a hand-authored production unit. It confirms correct dependency wiring and command line synthesis for makefs-enabled mount entries.

### Risks / edge concerns
- `TimeoutSec=infinity` can stall boot indefinitely if makefs blocks/hangs.
- Destructive potential is inherent: makefs on wrong device path would wipe data.
- `RemainAfterExit=yes` marks unit active after run; consumers must rely on oneshot semantics correctly.
- Tight coupling via `BindsTo` means device disappearance can impact dependent mount flow.

### Study notes
- Compare with sibling expected files in the same test case to infer how different fstab options alter generated unit edges.
- Pay attention to `%i`/`%f` specifier behavior in instantiated units when mapping generator output back to template definitions.
- Useful manpages (already referenced): `systemd-makefs@.service(8)` and related generator docs for exact option-to-unit translation rules.

