# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/bspwm.py

## Purpose
Defines `BspwmProfile`, an Xorg window-manager profile that also provisions per-user starter configs.

## Important symbols/config
- `BspwmProfile(Profile)` with:
- Name: `Bspwm`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `bspwm`, `sxhkd`, `dmenu`, `xdo`, `rxvt-unicode`.
- `default_greeter_type`: `GreeterType.Lightdm`.
- `provision(install_session, users)`:
- Creates `~/.config/bspwm` and `~/.config/sxhkd`.
- Copies sample `bspwmrc` and `sxhkdrc` from `/usr/share/doc/bspwm/examples/`.
- Marks `bspwmrc` executable.

## Dependencies
- Imports profile enums/base types plus `Installer` and `User`.
- Relies on `Installer.arch_chroot(..., run_as=...)` for user-context shell execution.

## Integration role
- Adds a complete BSPWM bootstrap path, not just package install, improving first-login usability.
- Integrates with user-account creation flow through `provision` hook.

## Risks
- Assumes documentation example files are present in package layout.
- Shell commands are not guarded for idempotence failures (copy overwrites/permission issues).
- Provision success depends on user home/environment readiness in chroot context.

## Study notes
- This is one of few desktop profiles that actively populates user config files.
- Good candidate for future error handling/logging hardening around chroot commands.
