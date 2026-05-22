# Research: sources/base-system/bluez/obexd/client/pbap.c

## Purpose
Implements PBAP client driver and `org.bluez.obex.PhonebookAccess1` interface, including phonebook selection, listing/search/pull operations, PBAP app-parameter filtering, and optional feature/property support from SDP.

## Important symbols/config
- PBAP constants:
  - OBEX target UUID bytes and service UUIDs (`PBAP_UUID`, `PBAP_CLIENT_UUID`).
  - Filter and app-param tags (`ORDER_TAG`, `FILTER_TAG`, `PHONEBOOKSIZE_TAG`, `SUPPORTED_FEATURES_TAG`, etc.).
  - Supported feature bits (`DATABASEID_FEATURE`, `FOLDER_VERSION_FEATURE`, `DEFAULT_IMAGE_FEATURE`, ...).
- State:
  - `struct pbap_data` tracks selected path, SDP version, supported features, database/version counters.
- Main D-Bus methods (`pbap_methods`):
  - `Select`, `PullAll`, `Pull`, `List`, `Search`, `GetSize`, `ListFilterFields`, `UpdateVersion`.
- Filter processing:
  - `parse_filters()` handles Format/Order/Offset/MaxCount/Fields.
  - `parse_attribute()` maps Search field to PBAP search attribute.
- Result handling:
  - vCard listing XML parsed by `listing_parser`.
  - app params from responses update properties via `read_version()`/`read_databaseid()`.
- Additional BlueZ integration:
  - Registers temporary `org.bluez.Profile1` on system bus for PBAP client UUID (`register_profile`).
  - Managed through logind callbacks (`pbap_init_cb`/`pbap_exit_cb`) and service watch on `org.bluez`.

## Dependencies
- Session/transfer APIs and gobex app-param helpers.
- SDP attributes via transport-backed `obc_session_get_attribute`.
- `obexd/src/logind.h` for deferred registration lifecycle.

## Integration role
Provides full PBAP client behavior on OBEX sessions and advertises profile capability to BlueZ when available.

## Risks
- `u128_to_string()` appears to duplicate `data[3]` and skip `data[4]` in formatted output, potentially incorrect identifier serialization.
- `pbap_reset_path()` comment notes it should be called only within path-set flow; misuse may desync local/remote folder state.
- Multiple async DBus/system-bus interactions increase teardown-order sensitivity.

## Study notes
- Defaults for missing PBAP SupportedFeatures on remote PSE follow spec assumption `0x00000003`.
- `Select` must be called before most operations; otherwise methods return `.Forbidden`.
