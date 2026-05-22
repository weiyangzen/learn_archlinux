# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/awesome.py

## Purpose
Defines `AwesomeProfile`, an Xorg window-manager profile for AwesomeWM, including post-install file edits for defaults.

## Important symbols/config
- `AwesomeProfile(Profile)` with:
- Name: `Awesome`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `awesome`, `alacritty`, `xorg-xrandr`, `xterm`, `feh`, `slock`, `terminus-font`, `gnu-free-fonts`, `ttf-liberation`, `xsel`.
- `install(...)` override:
- Rewrites `/etc/xdg/awesome/rc.lua` replacing `"xterm"` with `"alacritty"`.
- Edits `/etc/X11/xinit/xinitrc` to comment out default `twm`, `xclock`, `xterm` lines and append `exec awesome`.

## Dependencies
- Imports `DisplayServerType`, `Profile`, `ProfileType` from profile framework.
- Type-check import for `Installer`.
- Uses direct file I/O against `install_session.target` filesystem.

## Integration role
- Supplies a non-greeter-oriented Awesome setup path in archinstall profile selection.
- Customizes upstream sample configs so first login starts Awesome and uses Alacritty.

## Risks
- String replacement in config files is brittle if upstream file format/content changes.
- Repeated install/provision runs can append duplicate `exec awesome` lines.
- Assumes `xinitrc` and Awesome config paths exist.

## Study notes
- TODOs in file indicate planned move to user-level config deployment and richer menu setup.
- Unlike many profiles, no explicit `default_greeter_type` override is present.
