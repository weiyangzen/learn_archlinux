# admin.h research

## Purpose
Declares lifecycle hooks for the admin submenu.

## Important symbols and config
- `void admin_add_submenu(void);`
- `void admin_remove_submenu(void);`

## Dependencies
- No includes; consumers must include proper shell/DBus context separately.

## Integration role
Used by higher-level shell bootstrap code to mount/unmount the admin command group.

## Risks and caveats
- Very thin API; behavior and state ownership are entirely in `admin.c`.

## Study notes
- Consistent with other submenu headers (`assistant.h`, `hci.h`).
