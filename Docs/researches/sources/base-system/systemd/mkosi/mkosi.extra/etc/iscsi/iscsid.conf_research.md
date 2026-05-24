# Research: sources/base-system/systemd/mkosi/mkosi.extra/etc/iscsi/iscsid.conf

Source group: `group-008493-48801dd9d307`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.extra/etc/iscsi/iscsid.conf`

**Purpose**
- Provides a minimal `iscsid` client configuration override in the mkosi extra tree.
- Sets how the iSCSI daemon should be started when invoked via `iscsid` tooling.

**Important symbols / configuration**
- `iscsid.startup = /usr/bin/systemctl start iscsid.socket`
- This points startup to `systemd` socket activation (`iscsid.socket`) rather than directly launching a daemon binary.

**Dependencies**
- `systemd` userspace with `systemctl` at `/usr/bin/systemctl`.
- Presence of `iscsid.socket` unit in the image/runtime.
- iSCSI userspace stack that reads `iscsid.conf` (typically open-iscsi components).

**Integration role**
- Bridges legacy/daemon config expectations into a systemd-managed startup model inside the mkosi-built base system.
- Helps align iSCSI service bring-up with systemd unit management instead of ad-hoc process spawning.

**Risks / caveats**
- Hardcoded path to `systemctl` can fail on nonstandard layouts.
- If `iscsid.socket` is missing/renamed/disabled, iSCSI session startup may fail.
- Behavior depends on runtime actually using systemd as PID 1 and allowing `systemctl` operations.

**Study notes**
- Confirm whether this file is a full config replacement or a drop-in fragment in this image layout.
- Verify matching unit files (`iscsid.socket`, possibly `iscsid.service`) are included/enabled in the same mkosi profile.
- Test path by triggering iSCSI discovery/login in-image and confirming socket activation flow.

