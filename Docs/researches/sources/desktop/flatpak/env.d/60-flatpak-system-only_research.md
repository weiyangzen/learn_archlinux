# Research: sources/desktop/flatpak/env.d/60-flatpak-system-only

Source group: `group-009672-f391fdefa573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/env.d/60-flatpak`

- **Purpose**: Environment-generator helper script that asks Flatpak to emit updated environment variables, intended for user-session env generation.
- **Important symbols/config**:
  - `GIO_USE_VFS=local`: forces local GVfs behavior before invoking Flatpak.
  - `flatpak --print-updated-env`: prints env assignments to stdout for consumption by env generators.
  - `exec`: replaces shell process with `flatpak`, avoiding extra wrapper process.
- **Dependencies**:
  - Runtime dependency on `flatpak` CLI being installed and in `PATH`.
  - Assumes a consumer that reads generated env output (e.g., systemd env generator pipeline).
- **Integration role**:
  - Installed (via Meson) into the user env-generator directory (`systemduserenvgendir`), so it contributes session environment on login/startup.
- **Risks**:
  - If `flatpak` is missing/fails, environment augmentation fails silently unless caller logs errors.
  - Hard-setting `GIO_USE_VFS=local` may alter expected remote/VFS behavior for edge workflows.
- **Study notes**:
  - Verify actual emitted variables from `--print-updated-env` in target distro/runtime.
  - Check ordering relative to other env generators (filename prefix `60-` suggests precedence expectations).

## FILE: `sources/desktop/flatpak/env.d/60-flatpak-system-only`

- **Purpose**: Variant env-generator script for system scope only, excluding per-user Flatpak paths.
- **Important symbols/config**:
  - Same `GIO_USE_VFS=local`.
  - `flatpak --print-updated-env --print-system-only`: limits output to system installation context.
- **Dependencies**:
  - Same Flatpak CLI requirement.
  - Consumed by system-level env generation path.
- **Integration role**:
  - Installed to `systemdsystemenvgendir`, aligning with system environment generation rather than user session-only generation.
- **Risks**:
  - Potential confusion if both user and system generators are active; path precedence may differ.
  - System-only output can omit user-installed app exports, causing “works for some users only” behavior.
- **Study notes**:
  - Compare outputs of both scripts to document exact deltas.
  - Confirm when this script is selected in deployment profiles (server/kiosk/GDM/systemd units).

## FILE: `sources/desktop/flatpak/env.d/flatpak.env.in`

- **Purpose**: Template for a static environment file defining `XDG_DATA_DIRS` with Flatpak export paths.
- **Important symbols/config**:
  - `XDG_DATA_DIRS=...`: prepends user and system Flatpak export directories.
  - `@localstatedir@`: Meson-substituted token to resolve install-time path.
  - Includes standard fallbacks: `/usr/local/share/` and `/usr/share/`.
- **Dependencies**:
  - Meson `configure_file` substitution.
  - Consumers such as display manager env loaders (installed under GDM env.d per build config).
- **Integration role**:
  - Provides a non-dynamic fallback/companion environment source for desktop login environments (notably GDM).
- **Risks**:
  - Overwrites `XDG_DATA_DIRS` rather than appending existing value; may drop site-specific custom dirs.
  - Path ordering impacts desktop file discovery and icon lookup precedence.
- **Study notes**:
  - Validate whether runtime merges this with existing `XDG_DATA_DIRS` or replaces it.
  - Confirm trailing slashes/ordering conventions match Flatpak and distro expectations.

## FILE: `sources/desktop/flatpak/env.d/meson.build`

- **Purpose**: Build/install wiring for Flatpak environment generator scripts and optional GDM env file generation.
- **Important symbols/config**:
  - `install_data('60-flatpak', install_dir : get_option('systemduserenvgendir'))`
  - `install_data('60-flatpak-system-only', install_dir : get_option('systemdsystemenvgendir'))`
  - Conditional block: `if get_option('gdm_env_file')`
  - `configuration_data()` + `configure_file()` to render `flatpak.env` from `flatpak.env.in`.
  - Substitutions: `localstatedir`, `sysconfdir` set as `prefix`-relative.
- **Dependencies**:
  - Meson options: `systemduserenvgendir`, `systemdsystemenvgendir`, `gdm_env_file`, `prefix`, `localstatedir`, `sysconfdir`, `datadir`.
  - Target layout assumption: `datadir/gdm/env.d`.
- **Integration role**:
  - Central switchboard deciding where env scripts land and whether GDM gets a generated env file.
  - Bridges dynamic generation (scripts) and static env injection (GDM env.d).
- **Risks**:
  - Misconfigured Meson options can install files to wrong/nonexistent env-generator dirs.
  - `sysconfdir` is computed but unused in this snippet, which may indicate dead config or planned extension.
  - Enabling/disabling `gdm_env_file` changes login environment behavior significantly across desktop stacks.
- **Study notes**:
  - Audit project-wide Meson options defaults to understand intended target environments.
  - Check packaging patches: distros often override env-generator dirs and GDM integration toggles.

