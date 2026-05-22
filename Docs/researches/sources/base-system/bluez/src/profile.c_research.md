# Research: sources/base-system/bluez/src/profile.c

## Purpose
Implements BlueZ `org.bluez.ProfileManager1` and the runtime machinery for external profiles (`org.bluez.Profile1`): registration, defaults, SDP record generation, inbound listener setup, outbound connection orchestration, authorization, and lifecycle cleanup.

## Important symbols/config
- `struct ext_profile`, `struct ext_io`, `struct ext_record`: core state for profile definitions, active sockets/connections, and adapter-specific SDP record handles.
- Large XML macros (`HFP_*_RECORD`, `SPP_RECORD`, `GENERIC_RECORD`, etc.): template SDP payloads used for dynamic registration.
- Profile registry lists: `profiles`, `ext_profiles`, and custom property list `custom_props`.
- Entry points: `btd_profile_register`, `btd_profile_unregister`, `btd_profile_find_remote_uuid`, `btd_profile_sort_list`, `btd_profile_init`, `btd_profile_cleanup`.
- D-Bus handlers: `register_profile`, `unregister_profile` for `ProfileManager1`.
- Connection callbacks: `ext_confirm`, `ext_direct_connect`, `ext_connect`, `ext_auth`, `new_conn_reply`, `disconn_reply`, `ext_io_disconnected`.
- SDP lookup path for client mode: `resolve_service` -> `record_cb` -> `connect_io`.

## Dependencies
- BlueZ core: `adapter.h`, `device.h`, `service.h`, `sdp-client.h`, `sdp-xml.h`, `sdpd.h`.
- IO/security: `btio`, `btd_request_authorization`, SDP parser/search helpers.
- D-Bus: `gdbus/gdbus.h`, `dbus/dbus.h`, `dbus-common.h`.
- UUID conversion helper: `uuid-helper.h`.

## Integration role
- Acts as bridge between external profile providers and internal adapter/device/service model.
- Registers listeners and SDP records on adapter probe; removes all state on adapter/profile cleanup.
- Converts user profile options to effective runtime behavior (role, channel/PSM, auth level, auto-connect, version/features).
- Feeds `btd_service` transitions by calling `service_set_connecting`, `btd_service_connecting_complete`, `btd_service_disconnecting_complete`.

## Risks
- Very large, multi-responsibility module; subtle lifecycle regressions are likely when touching teardown paths.
- `btd_profile_remove_custom_prop` returns `false` even after successful removal (looks like behavioral bug/legacy quirk).
- Dynamic SDP template generation is string-based and easy to desynchronize from spec or role assumptions.
- Complex async interactions (D-Bus pending calls + socket watches + authorization) are prone to double-cleanup or stale references if altered incorrectly.

## Study notes
- Track flow by mode:
  - Server mode: `ext_start_servers` -> accept/authorize -> `NewConnection`.
  - Client mode: `ext_connect_dev` -> optional SDP discovery -> outbound connect -> `NewConnection`.
- The `defaults[]` table is the policy center for many classic profiles; read it before changing behavior.
- `btd_profile_sort_list` is a stable dependency-aware priority sorter using `after_services` constraints.
