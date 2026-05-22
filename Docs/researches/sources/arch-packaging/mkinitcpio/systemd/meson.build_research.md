# Research: sources/arch-packaging/mkinitcpio/systemd/meson.build

## Purpose
This Meson fragment conditionally installs a systemd service used by mkinitcpio for shutdown ramfs generation, and wires it into multiple shutdown-related targets.

## Important Symbols and Configuration
- `want_systemd.enabled()`: gate; if false, `subdir_done()` exits this subdir early.
- `shutdown_targets`: list of target `.wants` directories:
  - `halt.target.wants`
  - `kexec.target.wants`
  - `poweroff.target.wants`
  - `reboot.target.wants`
- `configure_file(...)`: copies/templates `mkinitcpio-generate-shutdown-ramfs.service` to build output with `conf_data` substitutions and installs to `systemd_system_unit_dir`.
- `install_symlink(...)`: for each target, installs a symlink to `../mkinitcpio-generate-shutdown-ramfs.service` so systemd pulls the unit during these shutdown flows.

## Dependencies
- Meson build environment and functions (`configure_file`, `install_symlink`, `subdir_done`).
- External variables from parent Meson files:
  - `want_systemd`
  - `conf_data`
  - `systemd_system_unit_dir`
- Runtime integration depends on systemd unit resolution semantics for `.target.wants` symlinks.

## Integration Role
This file is the packaging/build-time connector between mkinitcpio and systemd shutdown sequences. It ensures the shutdown-ramfs generator unit is installed and enabled for key shutdown/reboot paths without hardcoding behavior in runtime scripts.

## Risks and Edge Cases
- If `want_systemd` is off, no unit/symlinks are installed; shutdown ramfs generation path is unavailable in systemd mode.
- Incorrect `systemd_system_unit_dir` from higher-level config would silently place unit/symlinks in wrong location.
- Symlink target path is relative (`../...`); layout assumptions must match actual install tree.

## Study Notes
- This file does no runtime logic; it only controls installation topology.
- Actual behavior and hardening are defined in the paired service file.
- `configure_file` indicates template substitution may occur (even if currently minimal), so review `conf_data` definitions in parent Meson files when auditing variable expansion.
