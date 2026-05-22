# Research: sources/arch-packaging/packages/dbus/0001-Arch-Linux-tweaks.patch

## Purpose
Arch-specific downstream patch applied during `prepare()` to align upstream dbus build outputs with Arch policy and system layout.

## Important symbols/config
- Patch subject: `Arch Linux tweaks` (dated 2024-12-17).
- Changes in `bus/meson.build`:
- Removes `subdir('legacy-config')` inclusion.
- Stops installing `runstatedir / 'dbus'` empty directory.
- Change in `bus/sysusers.d/dbus.conf.in`:
- Sets fixed UID: `u @DBUS_USER@ 81 "System Message Bus"`.

## Dependencies
- Applied by `PKGBUILD prepare()` via `patch -Np1`.
- Semantically tied to Arch system user allocation and filesystem policy.

## Integration role
Bridges upstream defaults to distribution-specific expectations (legacy config handling, runtime dir ownership, deterministic service UID).

## Risks
- Patch can fail on upstream source rebase/line drift, breaking package builds.
- Fixed UID assumptions must stay synchronized with distro-wide user/group allocation policy.

## Study notes
- Minimal diff footprint (2 files) limits maintenance load.
- Because it alters build/install behavior, regression checks should include service startup and configuration discovery.
