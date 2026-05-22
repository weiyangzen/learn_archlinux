# Research: sources/base-system/bluez/client/telephony.h

## Purpose
Public header exposing telephony submenu lifecycle hooks for bluetoothctl client integration.

## Important symbols and configuration
- `void telephony_add_submenu(void);`
- `void telephony_remove_submenu(void);`

## Dependencies
- No direct includes; implementation provided by `sources/base-system/bluez/client/telephony.c`.

## Integration role
- Called by client bootstrap/shutdown code to attach/detach the telephony command subtree.

## Risks and edge cases
- Minimal standalone risk; compatibility depends on caller and implementation staying synchronized.

## Study notes
- Behavioral details are entirely in `telephony.c`; this file is purely module API.
