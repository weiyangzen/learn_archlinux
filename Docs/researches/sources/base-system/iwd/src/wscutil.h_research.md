# Research: sources/base-system/iwd/src/wscutil.h

Source group: `group-003468-5e671cd3ec8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/src/wiphy.c`

**Purpose**
- Core radio (`wiphy`) capability/state manager for IWD.
- Parses nl80211 attributes into internal capability models, exposes policy decisions (AKM/cipher selection, offload support, regdom handling), publishes D-Bus properties, and coordinates per-radio work queue.

**Important symbols / configuration**
- `struct wiphy`: central state (bands, ciphers, ext features, rfkill, regdom, driver quirks, work queue, D-Bus registration).
- Driver quirk flags (`DEFAULT_IF`, `FORCE_PAE`, `SAE_DISABLE`, etc.) from built-in patterns + `[DriverQuirks]` config.
- `wiphy_select_cipher`, `wiphy_select_akm`, `wiphy_can_connect_sae`: key connection-policy logic.
- `wiphy_generate_random_address` / `wiphy_generate_address_from_ssid`: MAC randomization controlled by `AddressRandomizationRange` (`nic` vs `full`).
- Regulatory flow: `wiphy_reg_notify` → `wiphy_update_reg_domain` → `wiphy_dump_after_regdom` with watch events.

**Dependencies / integration role**
- Heavy integration with `ell` (`l_genl`, `l_dbus`, queues/watchlists), nl80211 parsing helpers, `band`, `scan`, `rfkill`, `netdev`, `storage`, and global IWD config.
- Acts as infrastructure provider to higher layers (station/scan/connect paths) via `wiphy.h` API.

**Risks**
- Complex capability gating around SAE/FT/FILS/offload can regress interop if changed.
- Static buffers (`wiphy_get_path`, HT capability buffer) are not thread-safe patterns.
- Frequent driver-specific quirks imply maintenance burden and potential overmatching.
- Regdom dump cancellation/superseding logic is subtle; watcher event ordering is critical.

**Study notes**
- Follow lifecycle: `wiphy_create` → `wiphy_update_from_genl` → `wiphy_create_complete` → runtime notifications.
- For debugging connection behavior, inspect AKM/cipher choice and driver flags first.
- For channel issues, inspect regdom update path and `wiphy_constrain_freq_set`.

---

## `sources/base-system/iwd/src/wiphy.h`

**Purpose**
- Public interface for `wiphy.c`: capability queries, lifecycle hooks, regdom/watch APIs, and per-radio work scheduling.

**Important symbols**
- `struct wiphy_radio_work_item` + ops (`do_work`, `destroy`) and priority constants.
- `enum wiphy_state_watch_event` for power/rfkill/regdom transitions.
- Capability/query APIs (`wiphy_has_ext_feature`, `wiphy_supports_*`, `wiphy_select_akm`, etc.).

**Dependencies / integration role**
- Used across station/scan/netdev and related subsystems that need radio capabilities or serialized radio work.

**Risks / study notes**
- API assumes caller respects lifetimes of `struct wiphy`.
- Work queue semantics (`insert`, `done`, `reschedule`) rely on correct callback discipline; misuse can stall radio operations.

---

## `sources/base-system/iwd/src/wsc.c`

**Purpose**
- Implements WSC/WPS enrollee flow and exposes D-Bus control (`PushButton`, `StartPin`, `GeneratePin`, `Cancel`) per station netdev.

**Important symbols / behavior**
- `struct wsc_enrollee`: transient enrollee state, credential capture, callback completion.
- `struct wsc_station_dbus`: D-Bus session state (pending calls, scan/timer IDs, station watch, target BSS).
- Scan-selection logic:
  - PBC: detects session overlap by band/UUID consistency.
  - PIN: prioritizes Selected Registrar APs and AuthorizedMACs matching local MAC (or wildcard).
- Credential path: collect from EAP-WSC events, validate/sanitize, persist via storage, then attempt network connection.

**Dependencies / integration role**
- Integrates with `netdev`, `station`, `scan`, `network`, `storage`, `handshake`, `eap-wsc`, `wscutil`, `wiphy`.
- Bridges management-plane D-Bus requests to data-plane scan/connect handshake flow.

**Risks**
- Async state machine is cancellation-heavy; pending D-Bus reply ownership is easy to break.
- Credential limits (`creds[3]`) and filtering may drop valid but uncommon cases.
- Mixed station states and disconnect/reconnect sequencing can race if callbacks change behavior.

**Study notes**
- Trace a full request: D-Bus method → scan loop/timer → target selection → station disconnect/connect → handshake EAP notifications → credential store/connect.
- Error mapping (`SessionOverlap`, `NoCredentials`, timeout variants) is part of external API contract.

---

## `sources/base-system/iwd/src/wsc.h`

**Purpose**
- Public WSC module API and shared structs for enrollee and D-Bus wrappers.

**Important symbols**
- `struct wsc_credentials_info`: normalized credentials (SSID, security, PSK/passphrase, BSSID).
- `wsc_done_cb_t`: completion callback contract.
- `struct wsc_dbus`: polymorphic interface hooks (`get_path`, `connect`, `cancel`, `remove`) plus pending messages.

**Dependencies / integration role**
- Connects `wsc.c` internals with other modules invoking enrollee flows or D-Bus interface management.

**Risks / study notes**
- Contains sensitive credential material in memory; caller must respect cleanup semantics (`wsc_enrollee_free`).
- `wsc_dbus` pending message handling must remain consistent with async completion paths.

---

## `sources/base-system/iwd/src/wscutil.c`

**Purpose**
- WSC protocol utility implementation: TLV iterators, strict parsers for WSC messages/attrs, message builders, PIN/KDF helpers, and device-type conversions.

**Important symbols**
- Iterators: `wsc_attr_iter_*`, `wsc_wfa_ext_iter_*`.
- Generic parser engine: `wsc_parse_attrs(...)` with required/version2/registrar conditional checks.
- Per-message parse/build functions (`wsc_parse_m1...m8`, `wsc_build_m1...m8`, beacon/probe/assoc/ack/nack/done).
- Crypto/identity utilities: `wsc_kdf`, `wsc_uuid_from_addr`, `wsc_pin_*`.
- Device type mapping: `wsc_device_type_to_dbus_str`, `...from_setting_str`.

**Dependencies / integration role**
- Shared protocol codec used by WSC handshake and scan selection logic (`wsc.c`, EAP-WSC path).
- Depends on `ell` primitives and IE/util helpers.

**Risks**
- Parser correctness is security-sensitive; malformed TLV handling and authenticator-position checks are critical.
- Builder/parser must remain wire-compatible; subtle length/order changes can break interop.
- Some TODOs indicate partial spec coverage (e.g., EAP attrs, network key shareable).

**Study notes**
- `wsc_parse_attrs` is the key abstraction: understand its required-field progression, parse error modes (`-EINVAL` vs `-EBADMSG`), and vendor extension handling.
- For interop bugs, compare parse/build pairs for the same message type first.

---

## `sources/base-system/iwd/src/wscutil.h`

**Purpose**
- Protocol definitions and API surface for WSC utility layer.

**Important symbols**
- Spec enums/tables: attributes, message/request/response types, auth/encryption/config methods, device password IDs, RF bands, error codes.
- Message structs (`wsc_beacon`, `wsc_probe_*`, `wsc_m1..m8`, ack/nack/done, credentials, primary device type).
- Parse/build function declarations and iterator APIs.
- `enum wsc_attr_flag` for conditional parser requirements.

**Dependencies / integration role**
- Shared contract between codec implementation (`wscutil.c`) and consumers (`wsc.c`, likely EAP-WSC/handshake code).

**Risks / study notes**
- Header is effectively protocol ABI inside IWD; enum/struct drift can cascade widely.
- Typos in symbolic names (e.g., `CONFIGRATION`) are historical API surface and may be intentionally preserved for compatibility.

