# Research: sources/graphics/xserver/hw/xwayland/desktop/org.freedesktop.Xwayland.desktop.in

Source group: `group-022492-cc0fbc2b2655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xwayland/desktop/org.freedesktop.Xwayland.desktop.in`

### Purpose
Template for an XDG desktop entry that launches a **rootful** Xwayland server instance. It is primarily for system/session integration rather than user-facing app launch.

### Important symbols / configuration
- `Name=Xwayland`: Display name.
- `Comment=A rootful instance of the Xwayland X11 server`: Clarifies mode (rootful, not rootless embedding).
- `Type=Application`, `Terminal=false`, `Categories=System;`: Standard desktop entry metadata.
- `Exec=@XWAYLAND@ @DECORATE@ -displayfd 1`:
  - `@XWAYLAND@` and `@DECORATE@` are build-time substitution tokens from the build system.
  - `-displayfd 1` means Xwayland writes chosen display info to file descriptor 1 (stdout), implying a launcher/manager is expected to consume it.
- `NoDisplay=true`: Hides this entry from normal application menus.

### Dependencies
- XDG desktop entry consumer (desktop/session manager or launcher).
- Built Xwayland binary path substituted into `@XWAYLAND@`.
- Build-time option/flag expansion for `@DECORATE@`.
- Runtime environment that correctly handles `-displayfd` contract.

### Integration role
Acts as a packaging/session integration artifact so compositor/session infrastructure can spawn Xwayland in a controlled way, while keeping it hidden from regular app launch UX.

### Risks
- If `@XWAYLAND@`/`@DECORATE@` substitution fails, launch command is invalid.
- `-displayfd 1` can misbehave if started outside an expected supervisor that reads stdout.
- Rootful mode has different exposure/behavior than rootless mode; mis-selection can affect UX/security assumptions.

### Study notes
- This is an `.in` template, so final behavior depends on generated `.desktop` output.
- To fully understand runtime path, inspect where this desktop entry is installed and which component launches it.

