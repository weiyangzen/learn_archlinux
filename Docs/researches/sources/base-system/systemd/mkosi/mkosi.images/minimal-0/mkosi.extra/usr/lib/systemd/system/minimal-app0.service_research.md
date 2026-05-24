# Research: sources/base-system/systemd/mkosi/mkosi.images/minimal-0/mkosi.extra/usr/lib/systemd/system/minimal-app0.service

Source group: `group-008516-521476f1d1ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `minimal-app0.service`

### Purpose
A tiny `systemd` service unit used in the `mkosi` minimal image to demonstrate or validate service startup behavior with minimal runtime action.

### Important Symbols / Configuration
- `[Service]`
- `ExecStartPre=cat /usr/lib/os-release`
  - Prints OS metadata before the main process starts.
- `ExecStart=sleep 120`
  - Main service process sleeps for 120 seconds, then exits.

### Dependencies
- Runtime binaries:
  - `cat`
  - `sleep`
- Files:
  - `/usr/lib/os-release` must exist (normally present on systemd-based Linux images).
- Requires `systemd` service manager to interpret and run the unit.

### Integration Role
- Likely part of image-level smoke testing or minimal boot validation in the mkosi build output.
- Provides a low-complexity, deterministic service lifecycle:
  - Pre-start visibility into OS identity.
  - Predictable active period (2 minutes) for observation/log capture.

### Risks / Caveats
- `ExecStartPre` fails if `/usr/lib/os-release` is missing or unreadable, preventing service start.
- Service exits after 120s; without restart policy (not shown), it will become inactive, which may be mistaken for failure in naive health checks.
- No `[Unit]` metadata (description, ordering, dependencies) shown, so behavior depends on how/when it is pulled in elsewhere.

### Study Notes
- Good example of a deliberately minimal unit for early boot/image verification.
- To understand actual activation timing and boot impact, trace where this unit is enabled or wanted (symlinks in `.wants/`, presets, or image build scripts).

