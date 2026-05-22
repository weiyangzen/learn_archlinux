# Research: sources/base-system/bluez/client/player.h

## Purpose
Minimal public header exposing submenu lifecycle entry points for the player module.

## Important symbols and configuration
- `void player_add_submenu(void);`
- `void player_remove_submenu(void);`
- No structs/macros/types defined; this header is strictly interface declarations.

## Dependencies
- No includes in this header; consumers are expected to include required shell headers separately.
- Implemented by `sources/base-system/bluez/client/player.c`.

## Integration role
- Imported by higher-level bluetoothctl client code to register and unregister media-related command submenus at runtime.
- Acts as a boundary between command framework and large implementation unit.

## Risks and edge cases
- Very low direct risk due to tiny API surface.
- ABI/API stability risk if function signatures change without synchronized call-site updates.

## Study notes
- Treat as module boundary marker; substantive behavior resides in `player.c`.
