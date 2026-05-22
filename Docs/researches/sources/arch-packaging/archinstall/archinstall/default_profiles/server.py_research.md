# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/server.py

## Purpose
Defines `ServerProfile`, the top-level aggregator for selecting and installing server-oriented subprofiles.

## Important symbols/config
- `ServerProfile(Profile)`
- `__init__(current_value=[])`: initializes `ProfileType.Server` with selected server subprofiles.
- `do_on_select()`: builds TUI multi-select from `profile_handler.get_server_profiles()`, supports skip/reset, and updates `current_selection`.
- `install()`: logs selected servers, installs subprofile packages, enables subprofile services, invokes each subprofile’s `install()` hook, and warns about potential port conflicts.
- `post_install()` / `provision()`: delegated to selected subprofiles.

## Dependencies
- Base contracts: `Profile`, `ProfileType`, `SelectResult`.
- UI flow: `Selection`, `MenuItem`, `MenuItemGroup`, `ResultType`.
- Registry: `profile_handler.get_server_profiles()`.
- Runtime integration: `Installer`, `User`, logging `info`.

## Integration role
- Connects interactive server selection to concrete installation actions.
- Serves as a top-level profile adapter that fans out behavior to selected server components.

## Risks
- Mutable default argument (`current_value: list[Self] = []`) can persist selection state unexpectedly.
- No explicit deduplication/conflict checks for package/service overlap beyond a log warning for ports.
- As with similar match blocks, missing fallback branch may return `None` on unexpected result type.

## Study notes
- Installation order follows selected list order, which may matter when subprofiles have implicit dependencies.
- Warning about port conflicts indicates expected multi-service coexistence challenges are left to user/admin configuration.
