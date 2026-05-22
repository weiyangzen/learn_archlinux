# Research: sources/base-system/bluez/profiles/audio/media.c

## Purpose
Implements BlueZ `org.bluez.Media1` adapter interface and the core media app plumbing for external media endpoints/players. It bridges D-Bus registered endpoints to both classic A2DP (`a2dp_sep`) and LE Audio BAP PAC abstractions, and manages local player tracking/control callbacks.

## Important Symbols / Config
- D-Bus interfaces/methods:
  - `MEDIA_INTERFACE` (`org.bluez.Media1`) with `RegisterEndpoint`, `UnregisterEndpoint`, `RegisterPlayer`, `UnregisterPlayer`, `RegisterApplication`, `UnregisterApplication`.
  - `MEDIA_ENDPOINT_INTERFACE` (`org.bluez.MediaEndpoint1`) async calls: `SelectConfiguration`, `SelectProperties`, `SetConfiguration`, `ClearConfiguration`, `Release`.
  - MPRIS player interface name constant: `org.mpris.MediaPlayer2.Player`.
- Core state structs:
  - `media_adapter`: per-adapter state (`apps`, `endpoints`, `players`, `so_timestamping`).
  - `media_endpoint`: sender/path/uuid/codec/vendor, QoS/metadata/capabilities, pending requests, transports, feature bitfields.
  - `media_app`: external app registration session via `GDBusClient` and proxy discovery.
  - `local_player`: mirror of remote MPRIS player properties and control capability flags.
- Endpoint init matrix (`init_table`): maps UUID to init function and support predicate (A2DP, PAC source/sink, broadcast source/sink, ASHA).
- Feature advertising:
  - Adapter property `SupportedUUIDs` computed from init support.
  - Adapter property `SupportedFeatures` currently probes `tx-timestamping` (`SIOCETHTOOL` + `SOF_TIMESTAMPING_TX_SOFTWARE`).
- LE Audio feature folding:
  - `update_features()` aggregates endpoint TMAP/GMAP role/features and writes into `bt_tmap`/`bt_gmap` database objects.

## Dependencies
- BlueZ core: `src/adapter.h`, `src/device.h`, `src/profile.h`, `src/service.h`, `src/gatt-database.h`.
- Shared stacks: `src/shared/bap.h`, `src/shared/asha.h`, `src/shared/tmap.h`, `src/shared/gmap.h`, `src/shared/att.h`, queue/util helpers.
- D-Bus runtime: `gdbus`, GLib, low-level libdbus iter parsing.
- Transport bridge: local `transport.h` and `media_transport_*` lifecycle functions.
- Conditional classic profile path (`#ifdef HAVE_A2DP`): `a2dp.h`, `avdtp.h`.

## Integration Role
- Entry points exported to other BlueZ components:
  - `media_register()` / `media_unregister()` for adapter lifecycle.
  - Endpoint helper getters (`media_endpoint_get_uuid`, `media_endpoint_get_codec`, etc.).
  - Local player API surface consumed by other audio plugins (`local_player_*` callbacks, metadata/settings, playback commands, watch registration).
- Registers dynamic custom profile property `MediaEndpoints` keyed by endpoint UUID so profile layers can discover registered endpoint metadata.
- Acts as the glue for endpoint async negotiation:
  - BAP path: `pac_select`, `pac_config`, `pac_clear`.
  - A2DP path: `select_config`, `set_config`, `clear_config`, `set_delay`.

## Risks / Edge Cases
- Complex async cancellation paths (`endpoint->requests` + disconnect cleanup) are sensitive to ordering and double-removal bugs.
- Manual D-Bus parsing is strict; malformed or type-shifted client properties cause registration failure (`-EINVAL`) quickly.
- In `app_register_endpoint`, `PreferredMaximumDelay` assignment stores to `qos.ppd_min` (same as preferred minimum), likely typo; can skew QoS preferences.
- Large single translation unit with many responsibilities (endpoint lifecycle + player bridge + app discovery) increases regression blast radius.
- Experimental gates (`G_DBUS_FLAG_ENABLE_EXPERIMENTAL`, ISO capabilities) control major code paths; behavior differs substantially by adapter feature bits.

## Study Notes
- Read in three layers:
  1. Endpoint request lifecycle (`media_endpoint_async_call` / `endpoint_reply` / cancel paths).
  2. Endpoint init table and UUID support predicates.
  3. Local player mirror (`parse_player_properties`, property change watches, callback emitters).
- For LE Audio work, trace from `register_endpoint` -> `media_endpoint_create` -> `endpoint_init_pac*` -> `bt_bap_add_vendor_pac_full`.
- For media app behavior, inspect `GDBusClient` handlers (`proxy_added_cb`, `client_ready_cb`, `proxy_removed_cb`) as the authoritative registration flow.
