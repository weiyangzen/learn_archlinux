# Research: sources/base-system/systemd/mkosi/mkosi.images/minimal-0/mkosi.extra/usr/lib/systemd/user/minimal-app0.service

Source group: `group-008517-7f7f22b70547`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `minimal-app0.service` (`sources/base-system/systemd/mkosi/mkosi.images/minimal-0/mkosi.extra/usr/lib/systemd/user/minimal-app0.service`)

### Purpose
A minimal **systemd user service** used in the mkosi `minimal-0` image to run a simple, time-bounded process and print OS metadata before startup.

### Important symbols / configuration
- `[Service]`: only service behavior is defined (no `[Unit]` metadata or `[Install]` target in this fragment).
- `ExecStartPre=cat /usr/lib/os-release`
  - Pre-start hook that outputs distro/build identity info.
- `ExecStart=sleep 120`
  - Main process sleeps for 120 seconds, then exits.

### Dependencies
- `systemd --user` service manager.
- `/usr/bin/cat` and `/usr/bin/sleep` (or equivalent in PATH).
- `/usr/lib/os-release` file must exist for the pre-start command to succeed.

### Integration role
- Located under `mkosi.extra/usr/lib/systemd/user/`, so it is image content intended for user-level service tests/examples in mkosi-built minimal systems.
- Likely serves as a smoke-test or fixture service: verifies runtime basics (file visibility, command execution, user manager behavior) with very low complexity.

### Risks / caveats
- If `/usr/lib/os-release` is missing/unreadable, `ExecStartPre` failure prevents service start.
- No restart policy is set; after 120 seconds the service exits and stays inactive.
- No install section shown, so enablement/activation likely handled externally (or not intended for autostart).

### Study notes
- Confirm whether this service is expected to be manually started or enabled via another unit/preset.
- Check journal output expectations: pre-start OS-release output may be used by tests to assert image identity.
- Compare with sibling `minimal-app*.service` files to identify intended test matrix patterns.

