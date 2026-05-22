# assistant.h research

## Purpose
Declares submenu lifecycle hooks for media assistant commands.

## Important symbols and config
- `assistant_add_submenu()`
- `assistant_remove_submenu()`

## Dependencies
- No direct includes; implementation depends on shell/DBus stack.

## Integration role
Allows top-level shell setup/teardown to mount/unmount assistant submenu.

## Risks and caveats
- No explicit state-reset API beyond submenu removal.

## Study notes
- Follows the same pattern as `admin.h`/`hci.h`.
