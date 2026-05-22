# Research: sources/base-system/bluez/doc/bluetoothctl-player.rst

- Purpose: Media player submenu documentation for transport-independent playback and browse control.
- Important symbols/config: Playback controls (`play/pause/stop/next/previous`), transport controls (`fast-forward/rewind`), mode toggles (`repeat/shuffle/scan/equalizer`), browsing (`change-folder`, `list-items`, `search`, `queue`, `show-item`).
- Dependencies: `org.bluez.MediaPlayer(5)` and remote/local AVRCP/media browsing support.
- Integration role: Human-facing playback controller and media browser for connected players.
- Risks: Path-based item selection can break across devices with different media hierarchies; mode semantics vary by remote implementation.
- Study notes: Start with `list` + `show` to confirm selected player context before issuing control commands.
