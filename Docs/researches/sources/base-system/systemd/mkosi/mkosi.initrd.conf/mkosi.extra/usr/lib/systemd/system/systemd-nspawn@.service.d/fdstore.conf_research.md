# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-nspawn@.service.d/fdstore.conf

Source group: `group-008534-80ad3e5766ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-nspawn@.service.d/fdstore.conf`

**Purpose**
- Adds a systemd drop-in override for `systemd-nspawn@.service` to enable and size the service-managed file descriptor store.

**Important symbols / configuration**
- `FileDescriptorStoreMax=16`
  - Allows the unit to keep up to 16 file descriptors in systemd’s FD store.
- `FileDescriptorStorePreserve=yes`
  - Preserves stored file descriptors across service restarts (instead of dropping them at stop/restart boundaries).

**Dependencies**
- Depends on systemd service manager features supporting FD store semantics.
- Applies only when the templated unit `systemd-nspawn@.service` is used.
- Behavior assumes participating processes/tools use FD passing (`sd_notify`/FDSTORE patterns) to place descriptors into the store.

**Integration role**
- This is a targeted runtime reliability/continuity tweak for nspawn instances in this mkosi/initrd context.
- Likely intended to keep critical FDs (for sockets/devices/pipes) available through restart flows of container services managed by this unit template.

**Risks / caveats**
- If descriptors are preserved unintentionally, stale or sensitive FDs may linger longer than expected.
- `Max=16` may be too small for some workloads (FD store overflow) or larger than needed for minimal setups.
- Operational complexity: restart behavior can differ from default expectations because preserved FDs survive lifecycle transitions.

**Study notes**
- Confirm effective merged unit with `systemctl cat systemd-nspawn@.service`.
- Validate runtime usage with `systemctl show ... -p NFileDescriptorStore` (or equivalent properties) during restart tests.
- Correlate with any nspawn/socket activation setup in adjacent mkosi/systemd files to identify which FDs are expected to persist.

