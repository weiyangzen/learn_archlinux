# Research: sources/base-system/bluez/test/example-endpoint

## Purpose
Media endpoint application example using `org.bluez.MediaEndpoint1` through `Media1.RegisterApplication()`.

## Important Symbols / Config
- Declares A2DP source/sink UUIDs and SBC/MP3 codec capability/configuration payloads.
- `Endpoint` handles `SelectConfiguration`, `SetConfiguration`, `ClearConfiguration`, `Release`.
- `Application` implements ObjectManager root with endpoint child object.

## Dependencies
- `dbus`, GLib loop, local `bluezutils` adapter discovery.

## Integration Role
- Demonstrates endpoint exported as app object tree instead of direct `RegisterEndpoint` call.
- Supports mode switches via CLI (`sbcsink`, `mp3source`, `mp3sink`).

## Risks / Caveats
- No deep validation of remote capabilities before returning default config.
- Exits on release by default; not suitable for persistent service behavior.

## Study Notes
Highlights older but still useful media API patterns in BlueZ test suite.
