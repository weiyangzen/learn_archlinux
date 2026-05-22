# Research: sources/base-system/bluez/src/profile.h

## Purpose
Declares the BlueZ profile abstraction (`struct btd_profile`) and profile manager APIs used by core and external modules.

## Important symbols/config
- Priority constants: `BTD_PROFILE_PRIORITY_LOW/MEDIUM/HIGH`.
- Bearer constants: `BTD_PROFILE_BEARER_ANY/LE/BREDR`.
- `struct btd_profile_uuid_cb` + `BTD_PROFILE_UUID_CB(...)`: declarative dependency ordering hooks.
- `struct btd_profile`: function pointers for adapter/device probe/remove/connect/disconnect/accept and metadata flags (`auto_connect`, `external`, `experimental`, `testing`).
- Custom property hooks: `btd_profile_add_custom_prop`, `btd_profile_remove_custom_prop`.
- Sorting/lookup APIs: `btd_profile_find_remote_uuid`, `btd_profile_sort_list`, `btd_profile_foreach`.

## Dependencies
- Requires BlueZ service/device/adapter types and D-Bus iterators.
- Consumed by `profile.c`, service/device orchestration, and profile implementations.

## Integration role
Defines contract boundaries between profile implementations and BlueZ core state machine.

## Risks
- Callback semantics (especially `connect`/`accept` completion expectations) are implicit and easy to misuse.
- Dependency metadata (`after_services`) can create cyclic ordering; sorter has fallback behavior but this can mask design issues.

## Study notes
- When adding a profile, ensure `local_uuid`/`remote_uuid` consistency with intended discovery and connection behavior.
- Use `experimental/testing` flags to avoid exposing unstable profiles in production.
