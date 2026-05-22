# Research: sources/base-system/bluez/doc/org.bluez.MediaControl.rst

## Purpose
Defines legacy `org.bluez.MediaControl1` device media transport control surface.

## Important symbols/config
- Methods are all marked deprecated: `Play`, `Pause`, `Stop`, `Next`, `Previous`, `VolumeUp`, `VolumeDown`, `FastForward`, `Rewind`.
- Properties: `Connected`, optional `Player` object path.

## Dependencies and relations
- Historically tied to AVRCP-style control; modern flows often rely on player-centric interfaces.

## Integration role
Backward-compatible control API retained for existing clients.

## Risks and edge cases
- Deprecated methods may have reduced future support and varying behavior.

## Study notes
- Prefer newer media/player interfaces when designing new integrations.
