# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/tmpfiles.d/snapshot.conf

Source group: `group-008503-307ca34bb2f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/tmpfiles.d/snapshot.conf`

**Purpose**
- Defines a `systemd-tmpfiles` rule to create `/run/nextroot` as a symlink to `/snapshot` at boot/runtime setup.

**Important symbols / configuration**
- `L /run/nextroot - - - - /snapshot`
- `L`: tmpfiles “create symlink” entry type.
- Path: `/run/nextroot` (volatile runtime location under tmpfs).
- Target: `/snapshot`.
- `-` placeholders mean default/no explicit mode/owner/group/age fields.

**Dependencies**
- Requires `systemd-tmpfiles` processing of `tmpfiles.d` configs.
- Assumes `/snapshot` exists (or is expected to exist) when consumers use `/run/nextroot`.
- Depends on runtime filesystem semantics of `/run` (ephemeral across reboot).

**Integration role**
- Provides a stable runtime alias (`/run/nextroot`) pointing to snapshot root location.
- Likely used by snapshot/rollback/pivot logic so tooling can reference one canonical path even if snapshot backing path is fixed elsewhere.

**Risks / caveats**
- If `/snapshot` is missing or mounted late, link exists but is dangling.
- Name collision risk if another unit/process manages `/run/nextroot`.
- Because `/run` is ephemeral, behavior relies on tmpfiles being executed each boot.

**Study notes**
- Confirm where/when this tmpfiles fragment is applied in mkosi/system image boot flow.
- Trace consumers of `/run/nextroot` to verify ordering requirements versus snapshot mount/setup.
- Check whether any unit should declare `RequiresMountsFor=/snapshot` or similar to avoid timing issues.

