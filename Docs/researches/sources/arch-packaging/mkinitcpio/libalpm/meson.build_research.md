# Research: sources/arch-packaging/mkinitcpio/libalpm/meson.build

## Purpose
This Meson sub-build file defines how mkinitcpio installs ALPM integration artifacts (pacman/libalpm hooks and helper script). It gates installation behind the `alpm` Meson option so non-ALPM environments can skip these files.

## Important Symbols / Config
- `alpm_hooks`: list of hook templates to install.
  - `60-mkinitcpio-remove.hook`
  - `90-mkinitcpio-install.hook`
- `alpm_scripts`: list of ALPM helper scripts.
  - `mkinitcpio`
- `if want_alpm`: conditional branch that enables all work in this file.
- `configure_file(...)`:
  - Uses `configuration: conf_data` (token substitution from top-level Meson config).
  - Hook install target: `datadir / 'libalpm/hooks'`.
  - Script install target: `datadir / 'libalpm/scripts'`.
  - Script mode explicitly set to `rwxr-xr-x`.

## Dependencies
- Top-level variables from `sources/arch-packaging/mkinitcpio/meson.build`:
  - `want_alpm = get_option('alpm')`
  - `conf_data = configuration_data(...)`
  - `datadir = prefixdir / get_option('datadir')`
- Input files expected relative to this directory:
  - `hooks/<hook-name>` for each entry in `alpm_hooks`
  - `scripts/mkinitcpio`
- Meson build system primitives: `foreach`, `configure_file`, path join operator (`/`).

## Integration Role
- Invoked through `subdir('libalpm')` in the mkinitcpio root `meson.build`.
- Produces install-time integration so package transactions can trigger initramfs regeneration/removal via libalpm hooks.
- Keeps ALPM-specific behavior isolated from the rest of mkinitcpio packaging by option gating.

## Risks / Maintenance Notes
- File list drift risk: if new ALPM hooks/scripts are added in-tree but not listed here, they will not be installed.
- Template substitution risk: placeholders in hook/script templates depend on `conf_data`; missing keys would break or misconfigure generated outputs.
- Permission consistency risk: only scripts set explicit mode; hooks rely on default mode behavior.
- Path expectation risk: install destinations are hardcoded under `datadir/libalpm/...`; distro-specific layout changes require edits here.

## Study Notes
- This file is intentionally small and declarative; most runtime behavior lives in hook/script template content, not in Meson logic.
- The numeric hook prefixes (`60`, `90`) imply ordered execution semantics controlled by pacman hook naming conventions.
