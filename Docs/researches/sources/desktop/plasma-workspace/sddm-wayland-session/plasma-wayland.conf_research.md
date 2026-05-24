# Research: sources/desktop/plasma-workspace/sddm-wayland-session/plasma-wayland.conf

Source group: `group-013133-9d87161f9c72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/sddm-wayland-session/plasma-wayland.conf`

### Purpose
Configuration for running SDDM with a Wayland-based Plasma greeter session. It selects Wayland as display server and tells SDDM how to launch the compositor/greeter stack.

### Important Symbols / Configuration
- `[General]`
- `DisplayServer=wayland`: forces SDDM to use Wayland backend.
- `GreeterEnvironment=QT_WAYLAND_SHELL_INTEGRATION=layer-shell`: injects env var so Qt greeter uses layer-shell integration (important for proper login-screen shell behavior under Wayland compositors).
- `InputMethod=`: explicitly empty at SDDM level (input method not configured here).
- `[Wayland]`
- `CompositorCommand=kwin_wayland --no-global-shortcuts --no-lockscreen --inputmethod plasma-keyboard --locale1`:
  - launches `kwin_wayland` as greeter compositor,
  - disables global shortcuts/lockscreen in greeter context,
  - enables `plasma-keyboard` input method,
  - passes locale handling flag `--locale1`.

### Dependencies
- `sddm` with Wayland support.
- `kwin_wayland` binary (from Plasma/KWin stack).
- Qt Wayland layer-shell integration support for greeter.
- `plasma-keyboard` input method component.

### Integration Role
This file is a glue point between SDDM and Plasma Wayland session startup. It defines the exact compositor command-line and environment required for a functional Plasma greeter on Wayland, likely consumed by distro/session packaging for the SDDM Wayland session profile.

### Risks / Operational Notes
- If `kwin_wayland` flags change upstream, greeter startup can fail.
- Empty `InputMethod=` plus compositor-level `--inputmethod plasma-keyboard` means IM behavior is centralized in compositor args; mispackaging `plasma-keyboard` breaks virtual keyboard input.
- `layer-shell` integration dependency mismatch can cause rendering/placement issues in greeter.
- Disabling shortcuts/lockscreen is intended for greeter safety/isolation; removing these flags could create UX/security regressions.

### Study Notes
- Compare with X11 SDDM session config to understand behavioral differences.
- Verify where this file is referenced in packaging/session descriptors to trace activation path.
- Track KWin CLI option stability across Plasma releases during upgrades.

