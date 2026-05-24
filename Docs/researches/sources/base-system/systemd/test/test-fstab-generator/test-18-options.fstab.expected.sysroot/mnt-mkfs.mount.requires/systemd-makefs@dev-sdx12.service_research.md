# Research: sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-mkfs.mount.requires/systemd-makefs@dev-sdx12.service

Source group: `group-009092-454e2b615a38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected.sysroot/mnt-mkfs.mount.requires/systemd-makefs@dev-sdx12.service`

**Purpose**
- Expected output fixture for `systemd-fstab-generator`: a generated per-device makefs unit that creates an `ext4` filesystem on `/dev/sdx12` before mounting `mnt-mkfs.mount`.
- Validates generator behavior in test `test-18-options` for `makefs`-related fstab options.

**Important symbols / configuration**
- `Description=Make File System on %f`: `%f` is a unit specifier expanded by systemd for display context.
- `BindsTo=%i.device`, `After=%i.device`: ties lifecycle and ordering to the backing block device instance (`%i`).
- `Before=systemd-fsck@%i.service mnt-mkfs.mount`: ensures filesystem creation runs before fsck and mount.
- `ExecStart=/usr/lib/systemd/systemd-makefs ext4 /dev/sdx12`: concrete mkfs command line expected from generator.
- `Type=oneshot` + `RemainAfterExit=yes`: modeled as a completed one-time setup step.
- `TimeoutSec=infinity`: no timeout during mkfs operation.

**Dependencies**
- Runtime dependency on `%i.device` unit existence/activation.
- Functional dependency on `systemd-makefs@.service` semantics and `/usr/lib/systemd/systemd-makefs` binary.
- Ordering relationship with `systemd-fsck@%i.service`, target mount unit, and `shutdown.target`.

**Integration role**
- Part of the generated `.mount.requires/` graph for `mnt-mkfs.mount`, expressing “prepare filesystem first, then check/mount.”
- In test context, this file is a golden expected artifact used to assert correct generator output.

**Risks / edge concerns**
- `TimeoutSec=infinity` can hang boot if mkfs blocks on bad media or device issues.
- Wrong generator mapping (wrong fs type/device) would be destructive (`mkfs` is data-destroying).
- Tight `BindsTo` coupling means device disappearance can tear down related activation path.

**Study notes**
- Cross-check with `man systemd-makefs@.service` and unit specifier docs (`%i`, `%f`) to confirm expansions.
- Compare this expected unit with sibling test fixtures to see when `Before=systemd-fsck@...` and `makefs` are emitted.
- Trace back to the originating fstab option in `test-18-options` (likely `x-systemd.makefs`) for full generator rule mapping.

