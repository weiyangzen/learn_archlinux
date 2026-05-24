# Research: sources/base-system/systemd/test/test-fstab-generator/test-15-partuuid.expected/initrd-usr-fs.target.requires/sysroot.mount

Source group: `group-009072-37c4b4316fb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-15-partuuid.expected/initrd-usr-fs.target.requires/sysroot.mount`

### Purpose
Expected output fixture for `systemd-fstab-generator` in an initrd scenario where the root/sysroot device is identified by `PARTUUID`. It validates that generator output for `/sysroot` mount unit is structurally correct and ordered correctly.

### Important symbols / configuration
- `[Unit]`
  - `Documentation=man:fstab(5) man:systemd-fstab-generator(8)` ties unit semantics to fstab and generator docs.
  - `SourcePath=/proc/cmdline` indicates mount config comes from kernel command line parsing.
  - `Before=initrd-root-fs.target` ensures `/sysroot` mount happens before initrd root-fs milestone.
  - `After=imports.target` places mount after import-related initrd work.
  - `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service` enforces fsck before mount.
  - `After=blockdev@dev-disk-by\x2dpartuuid-...target` encodes dependency on PARTUUID block device readiness.
- `[Mount]`
  - `What=/dev/disk/by-partuuid/...` stable device identity by PARTUUID.
  - `Where=/sysroot` mountpoint used in initrd handoff.
  - `Options=ro` read-only mount for early boot safety.

### Dependencies
- Generated from kernel cmdline (`/proc/cmdline`) by `systemd-fstab-generator`.
- Runtime linkage to:
  - `systemd-fsck-root.service`
  - `blockdev@...target`
  - initrd targets (`imports.target`, `initrd-root-fs.target`).

### Integration role
Acts as a golden expected file in systemd test suite (`test-fstab-generator`) to assert correct unit generation for PARTUUID-based root mounts during initrd boot flow.

### Risks / edge cases
- PARTUUID string/escaping in dependency unit name (`\x2d`) is fragile if formatting rules change.
- Tight coupling to generator output ordering may cause test churn on harmless upstream ordering edits.
- Assumes fsck service and block device target naming conventions remain stable.

### Study notes
- Useful exemplar of how initrd mount units encode ordering and device readiness.
- Good reference for mapping raw device identifiers into escaped systemd unit dependencies.
- Confirms that root-like initrd mounts are expected to be `ro` and fsck-gated before `initrd-root-fs.target`.

