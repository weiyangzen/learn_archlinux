# Research: sources/base-system/bluez/Makefile.plugins

## Purpose
Declares built-in `bluetoothd` plugin modules and their source sets under feature flags.

## Important symbols/config
- Base plugins: `hostname`, `autopair`, `policy`, `gap`, `scanparam`, `deviceinfo`, `battery`, `rap`.
- Conditional profiles/modules: `admin`, `neard` (NFC), `a2dp`, `avrcp`, `network`, `input` (HID), `hog`, `midi`, `sixaxis`, LE Audio set (`bap`, `bass`, `mcp`, `vcp`, `micp`, `ccp`, `csip`, `tmap`, `gmap`, `asha`), `hfp`.
- Accumulates `builtin_modules`, `builtin_sources`, optional `builtin_cppflags`/`builtin_ldadd`.

## Dependencies
- Feature toggles from configure/automake conditionals.
- External libs injected for specific plugins (e.g., ALSA for MIDI, udev for sixaxis).

## Integration role
Controls which profile functionality is compiled directly into `bluetoothd`.

## Risks
- Misconfigured flags can produce missing runtime profile capabilities.
- Large manual lists make refactors error-prone.

## Study notes
Fastest way to see profile-to-source mapping in daemon builds.
