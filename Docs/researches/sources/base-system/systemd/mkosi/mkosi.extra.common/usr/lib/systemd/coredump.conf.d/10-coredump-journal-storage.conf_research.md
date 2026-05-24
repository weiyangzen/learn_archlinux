# Research: sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/coredump.conf.d/10-coredump-journal-storage.conf

Source group: `group-008486-7278e3f18ef1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/coredump.conf.d/10-coredump-journal-storage.conf`

### Purpose
Defines a systemd coredump drop-in that forces core dumps to be stored in the system journal instead of external files.

### Important symbols / configuration
- `[Coredump]`: systemd-coredump config section.
- `Storage=journal`: stores coredump data/metadata in `journald`.

### Dependencies
- `systemd-coredump` reads `coredump.conf` and `coredump.conf.d/*.conf`.
- `systemd-journald` must be available and configured for retention/size limits.

### Integration role
- Located under a mkosi extra path, so it is likely baked into built images as a default policy.
- As a `10-*.conf` drop-in, it participates in systemd’s config layering and can be overridden by later-numbered drop-ins.

### Risks / operational considerations
- Journal growth pressure: large/frequent crashes can consume journal space.
- Sensitive memory content may end up in logs; access controls and retention policy matter.
- If persistent journal storage is disabled, coredump persistence may be reduced across reboot.

### Study notes
- Verify effective merged config with `systemd-analyze cat-config systemd/coredump.conf`.
- Check related limits (`ProcessSizeMax`, `ExternalSizeMax`, journald `SystemMaxUse`/`RuntimeMaxUse`) to understand storage impact.
- Confirm whether any higher-priority drop-ins override this setting.

