# File Research: sources/base-system/bluez/doc/org.bluez.MediaPlayer.rst

## Purpose
Specifies `org.bluez.MediaPlayer1` playback and AVRCP passthrough controls exposed by BlueZ in controller role.

## Important Symbols / Config
- Transport controls: `Play`, `Pause`, `Stop`, `Next`, `Previous`, `FastForward`, `Rewind`.
- Passthrough key control: `Press`, `Hold`, `Release` with `avc_key` byte.
- Tunables: `Equalizer`, `Repeat`, `Shuffle`, `Scan`.
- Status property values include seek states and error state.

## Dependencies
- Tied to AVRCP target capabilities and media browsing objects.
- Examples use `bluetoothctl-player(1)`.

## Integration Role
Acts as the primary runtime playback control surface for remote player interaction.

## Risks
- Held-key lifecycle can leak into undesired remote behavior if `Release` handling is missed.
- Property value enums are strict strings; validation is required.

## Study Notes
- Any method call may implicitly terminate active fast-forward/rewind or hold state.
