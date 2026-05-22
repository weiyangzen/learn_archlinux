# Research: sources/base-system/bluez/test/example-player

## Purpose
Media player test application exposing MPRIS-style player interface via BlueZ media registration.

## Important Symbols / Config
- `Player` object implements `GetAll`, `Set`, and `PropertiesChanged` signal.
- Can mirror an existing `org.bluez.MediaPlayer1` object or create synthetic metadata/properties.
- `InputHandler` allows interactive command execution from stdin.

## Dependencies
- `dbus`, GLib, `bluezutils`, stdin I/O.

## Integration Role
- Registers with `Media1.RegisterApplication()` and exports ObjectManager tree containing player object(s).

## Risks / Caveats
- Uses `exec "self.player.%s" % s` (unsafe command execution pattern).
- Interactive flow and Python2/3 compatibility idioms indicate legacy test intent.

## Study Notes
Useful for understanding property update signaling expected by AVRCP/media-control paths.
