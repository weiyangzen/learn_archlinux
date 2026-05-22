# Research: sources/arch-packaging/mkinitcpio/hooks/udev

## Purpose
Bootstraps udev in initramfs, triggers kernel uevents, waits for device graph stabilization, and cleanly tears down udev state.

## Important Symbols and Config
- `run_earlyhook()`:
  - Optionally runs tmpfiles creation for static device nodes using substituted `@TMPFILES_PATH@`.
  - Starts udev daemon via substituted `@UDEVD_PATH@ --daemon --resolve-names=never`.
  - Honors `quiet=y` by redirecting daemon output.
  - Sets `udevd_running=1` (used by external `poll_device()` logic).
- `run_hook()`:
  - `udevadm trigger --action=add --type=subsystems`
  - `udevadm trigger --action=add --type=devices`
  - `udevadm settle`
- `run_cleanuphook()`:
  - `udevadm control --exit`
  - `udevadm info --cleanup-db`

## Dependencies
- Runtime tools: `kmod`, `udevadm`, tmpfiles implementation, udevd binary.
- Build-time substitution through Meson `conf_data` for placeholder paths.
- Kernel netlink/uevent infrastructure.

## Integration Role
- Foundational initramfs hook: many other hooks depend on populated `/dev` nodes and settled events.
- Lifecycle spans early start, operational trigger/settle, and cleanup teardown.

## Risks
- Broken path substitution (`@TMPFILES_PATH@`, `@UDEVD_PATH@`) causes hard runtime failure.
- Settling can stall on problematic hardware events.
- Cleanup timing issues may affect late hooks relying on active udev state.

## Study Notes
- Explicit two-stage trigger (subsystems then devices) is standard for deterministic device enumeration.
- The exported `udevd_running` flag indicates designed inter-hook contract beyond this file.
