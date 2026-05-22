# Research: sources/base-system/bluez/src/shared/mcp.h

## Purpose
Public API for MCP client and MCS server operations/callback contracts.

## Important symbols/config
- Client callback sets: `bt_mcp_callback`, `bt_mcp_listener_callback`.
- Rich command API: playback, navigation (segment/track/group), position/speed/order setters.
- Capability getters: `bt_mcp_get_supported_playing_order`, `bt_mcp_get_supported_commands`.
- Server callback contract: `struct bt_mcs_callback` with getters, setters, command handlers, debug/destroy.
- Lifecycle: `bt_mcp_attach/detach`, `bt_mcs_register/unregister`, `bt_mcs_unregister_all`.

## Dependencies
- Types from GATT client/db layers (`bt_gatt_client`, `gatt_db`).
- Constants from `mcs.h` used by implementations.

## Integration role
Defines extension points where product media engines connect to BLE MCP/MCS behavior.

## Risks
- Large callback surface means partial implementations can unintentionally advertise unsupported behavior if not carefully gated.

## Study notes
- Includes test utility hooks (`bt_mcs_test_util_reset_ccid`, `bt_mcp_test_util_get_client`).
