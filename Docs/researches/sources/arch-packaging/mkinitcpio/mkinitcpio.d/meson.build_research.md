# Research: sources/arch-packaging/mkinitcpio/mkinitcpio.d/meson.build

## Purpose
Meson build fragment that installs mkinitcpio preset templates (`example.preset`, `hook.preset`) conditionally when preset installation is enabled.

## Important Symbols / Config
- `presets = ['example.preset', 'hook.preset']`: authoritative local preset file list.
- `if want_presets`: feature gate controlling whether preset files are processed/installed.
- `configure_file(...)` with:
- `input`/`output` set to preset name.
- `configuration: conf_data` enabling token substitution (e.g., `%PKGBASE%`).
- `install_dir: datadir / 'mkinitcpio'` controlling final installation path.

## Dependencies
- Meson build system context providing `want_presets`, `conf_data`, and `datadir`.
- Source preset files must exist in same directory.
- Downstream tooling/package scripts rely on installed files in data directory.

## Integration Role
Connects source preset templates to distribution artifacts. It is the packaging-time path where placeholders are resolved and files are installed for later use by mkinitcpio and package hooks.

## Risks
- Misconfigured `conf_data` can leave unsubstituted placeholders in installed presets.
- Disabling `want_presets` removes preset installation entirely, potentially breaking package hook expectations.
- Install path under `datadir/mkinitcpio` must align with consumers that copy or reference these templates.

## Study Notes
- Logic is intentionally minimal and list-driven, making preset additions straightforward.
- Uses `configure_file` rather than raw install to support compile-time variable substitution.
- This file is the linkage point between static template content and package-specific generated presets.
