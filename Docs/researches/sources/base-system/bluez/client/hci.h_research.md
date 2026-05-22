# hci.h research

## Purpose
Declares lifecycle hooks for HCI submenu registration.

## Important symbols and config
- `hci_add_submenu()`
- `hci_remove_submenu()`

## Dependencies
- No direct includes in header; implementation owns detailed dependencies.

## Integration role
Imported by shell bootstrap to expose/remove low-level HCI command set.

## Risks and caveats
- No explicit external accessors for current HCI state; all operations are command-driven.

## Study notes
- Mirrors the minimal submenu header pattern used across this client directory.
