# Research: `sources/base-system/bluez/unit/test-gdbus-client.c`

## Purpose
End-to-end unit coverage for BlueZ `GDBusClient`/`GDBusProxy` behaviors on a private session bus: service connect/disconnect, property retrieval across multiple DBus types, property set/changed ordering, proxy removal, and readiness sequencing.

## Important Symbols and Config
- Bus/service constants: `SERVICE_NAME`, `SERVICE_NAME1`, `SERVICE_PATH`.
- Shared test state: `struct context` (connections, client/proxy handles, timeout source, mutable property data).
- Core setup/teardown:
  - `create_context()` uses `g_dbus_setup_private` + object manager attachment.
  - `destroy_context()` unregisters interface, closes connection, and marks pass.
- Property getter/setter helpers by type:
  - `get_string`, `get_boolean`, `get_uint64`, `get_array`, `get_dict`
  - setter path via `set_string` and `g_dbus_pending_property_success`.
- Ordering/lifecycle checks:
  - `client_check_order` validates local proxy cache update timing after property set callback.
  - `client_ready` asserts proxy-added callback does not occur after ready watch (`client_ready_watch`).
  - `client_force_disconnect` exercises remote connection teardown and proxy removed watch handling.

## Dependencies
- GLib event loop/tester framework (`src/shared/tester.h`).
- BlueZ gdbus abstraction (`gdbus/gdbus.h`) + underlying libdbus iter APIs.

## Integration Role
- Regression net for BlueZ DBus client-side model consistency (watch callbacks, object manager behaviors, property marshaling).
- Ensures higher-level components relying on `GDBusClient` receive deterministic ordering guarantees.

## Risks and Gaps
- Operates on private session bus in-process; does not model hostile or high-latency remote DBus peers.
- Type coverage is solid for common scalar/array/dict cases but limited for nested complex signatures.
- Timeout-based failure detection may mask race edge cases on very slow CI unless carefully tuned.

## Study Notes
- `client_no_object_manager` demonstrates manual proxy creation path when object manager use is disabled.
- The file is a good map of watch callbacks: connect/disconnect, ready, proxy add/remove, property changed.
