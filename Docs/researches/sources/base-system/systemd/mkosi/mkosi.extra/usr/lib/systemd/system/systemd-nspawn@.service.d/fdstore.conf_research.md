# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-nspawn@.service.d/fdstore.conf

Source group: `group-008497-f956e3f29bd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-nspawn@.service.d/fdstore.conf`

### Purpose
This is a systemd **drop-in** for the `systemd-nspawn@.service` template, adjusting how many file descriptors (FDs) systemd can keep in the per-unit FD store and whether they survive service lifecycle events.

### Important symbols / configuration
- `[Service]`: modifies service-level unit behavior.
- `FileDescriptorStoreMax=16`: allows storing up to 16 FDs for each `systemd-nspawn@...` unit instance.
- `FileDescriptorStorePreserve=yes`: preserve stored FDs across stop/restart behavior (instead of dropping them when the unit stops).

### Dependencies
- Depends on systemd support for FD store features in service units.
- Effective only if the service (or cooperating components) actually places descriptors into the store (via systemd notification mechanisms).

### Integration role
- Scoped to container instances started via `systemd-nspawn@.service`.
- In `mkosi.extra`, this looks like an image/runtime tuning to improve handoff/persistence behavior for nspawn-managed resources that are represented as FDs.

### Risks
- `Max=16` may be too low if an instance needs to retain more descriptors, causing store failures.
- `Preserve=yes` can retain stale descriptors across restarts if cleanup discipline is weak, potentially pinning resources.

### Study notes
- Verify against the base `systemd-nspawn@.service` to see what FD-store workflow is expected.
- Check runtime logs (`journalctl -u systemd-nspawn@<name>.service`) for FD-store limit or preservation-related warnings.
- Confirm whether container orchestration logic relies on preserved FDs during restart/recovery paths.

