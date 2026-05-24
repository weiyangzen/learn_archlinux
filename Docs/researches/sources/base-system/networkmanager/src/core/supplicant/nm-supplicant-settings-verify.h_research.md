# Research: sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-settings-verify.h

Source group: `group-003991-6bbf2ba344a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-manager.c`

**Purpose**
- Implements `NMSupplicantManager` (singleton `GObject`) that mediates NetworkManager’s lifecycle and D-Bus interaction with `wpa_supplicant`.
- Tracks supplicant availability/name-owner, global capabilities, and managed supplicant interface objects.
- Owns async workflow for creating/removing supplicant interfaces safely across races, cancellation, and shutdown.

**Important symbols/configuration**
- `CREATE_IFACE_TRY_COUNT_MAX` (7): retry bound for create/get-interface race handling.
- `NMSupplicantManagerPrivate`: core state (`dbus_connection`, `name_owner`, cancellables, interface hash/list, pending create list, capability mask, availability ternary).
- Availability signal: `NM_SUPPLICANT_MANAGER_AVAILABLE_CHANGED`.
- Key async handlers:
  - name-owner and startup poke: `_poke_name_owner*`, `name_owner_changed*`, `get_name_owner_cb`
  - capability fetch: `_dbus_get_capabilities_cb`
  - interface creation pipeline: `_create_iface_*`
- Capability defaults/parsing logic in `_dbus_get_capabilities_cb` maps supplicant D-Bus properties (`Capabilities`, `EapMethods`, `WFDIEs`) into `NMSupplCapMask`.

**Dependencies**
- GLib/GObject/GDBus async model (`GCancellable`, timeouts, signals).
- NM internal D-Bus helpers (`nm_dbus_connection_call_get_*`, signal subscription helpers).
- Platform interface-name lookup via `nm_platform_if_indextoname`.
- `NMSupplicantInterface` object lifecycle (`nm_supplicant_interface_new`, `_nm_supplicant_interface_set_state_down`).
- Types/constants from `nm-supplicant-types.h` (`NM_WPAS_*`, driver mapping, capability macros).

**Integration role**
- Acts as boundary between NM core device logic and external `wpa_supplicant` service.
- Serializes/queues create-interface requests until:
  1) D-Bus connection exists,
  2) supplicant name-owner is known,
  3) capabilities are fetched.
- Ensures cleanup correctness: remove interfaces on name-owner changes, shutdown, and post-cancel create races.

**Risks / edge cases**
- Complex async state machine: subtle race windows (owner changes mid-create, duplicate interface paths, callback reentrancy).
- Deliberate non-cancellation of in-flight `CreateInterface` request can be surprising; correctness relies on later forced remove path.
- Availability ternary with delayed reset (`FALSE`→`DEFAULT` after 60s) can affect upper-layer retry timing.
- Capability parsing is string-based; unknown/new capability tokens are ignored unless explicitly mapped.
- Multiple cancellables/timeouts require strict cleanup discipline to avoid stale callbacks.

**Study notes**
- Trace control flow from `nm_supplicant_manager_create_interface()` through `_create_iface_dbus_start()` and both D-Bus callbacks.
- Pay attention to invariant checks (`nm_assert`) around list membership and callback ownership.
- Name-owner transition handling is central: it drives availability, capability refresh, interface teardown, and pending request fail/proceed behavior.

---

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-manager.h`

**Purpose**
- Public/internal API declaration for `NMSupplicantManager`.

**Important symbols/configuration**
- GObject type macros and singleton accessor: `nm_supplicant_manager_get()`.
- Availability signal constant: `NM_SUPPLICANT_MANAGER_AVAILABLE_CHANGED`.
- Interface creation API:
  - `nm_supplicant_manager_create_interface(...)`
  - `nm_supplicant_manager_create_interface_cancel(...)`
  - callback typedef `NMSupplicantManagerCreateInterfaceCb`
- Capability/name-owner/DBus getters and global WFD IE setter.
- Internal helpers exported for peer modules:
  - `_nm_supplicant_manager_unregister_interface`
  - `_nm_supplicant_manager_dbus_call_remove_interface`

**Dependencies**
- `nm-supplicant-types.h` for shared supplicant enums/types.
- `devices/nm-device.h` indirectly for NM core type context.

**Integration role**
- Contract used by device/supplicant-facing NM core code to request/manage supplicant interfaces and query manager state.

**Risks / edge cases**
- Async callback API requires callers to handle cancellation and delayed completion correctly.
- Underscored exported functions imply internal coupling; misuse outside intended modules can break lifecycle invariants.

**Study notes**
- Read alongside `.c` implementation to understand callback guarantees and ownership semantics of `NMSupplMgrCreateIfaceHandle`.

---

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-settings-verify.c`

**Purpose**
- Validates supplicant network-setting key/value pairs and classifies each accepted value by `NMSupplOptType`.

**Important symbols/configuration**
- `struct Opt` + static sorted `opt_table[]`: canonical whitelist of supported supplicant keys.
- Per-type validators:
  - `validate_type_int`: range-checked integer parse.
  - `validate_type_bytes`: byte-length limit.
  - `validate_type_utf8`: UTF-8 character count limit (intentionally does not enforce valid UTF-8 bytes).
  - `validate_type_keyword`: tokenized membership check against allowed keyword sets.
- `nm_supplicant_settings_verify_setting(key, value, len)`:
  - bsearch in `opt_table`.
  - special-case `"mode"` accepting only `'1'|'2'|'5'`.
  - returns `NM_SUPPL_OPT_TYPE_INVALID` on unknown/invalid values.

**Dependencies**
- NM utility helpers (`_nm_utils_ascii_str_to_int64`, `nm_array_find_bsearch`, `nm_strv_contains`, `nm_strndup_a`).
- GLib primitives and assertions.

**Integration role**
- Defensive gate before generating/sending wpa_supplicant configuration; constrains accepted keys and value shapes to known-safe schema.

**Risks / edge cases**
- Requires lexicographically sorted `opt_table`; enforced only by assertions (debug-time guard).
- Keyword validation is space-token based; formatting quirks in input can change acceptance.
- Some entries are intentionally permissive (`str_allowed == NULL`), delegating deeper validation to supplicant.
- UTF-8 validator counts characters but allows invalid byte sequences by design for compatibility-sensitive fields.

**Study notes**
- When adding new supplicant options: keep `opt_table` sorted, choose strictest correct `NMSupplOptType`, and define bounded lengths/ranges.
- Recheck special-case keys (like `mode`) to avoid schema drift from table-driven logic.

---

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-settings-verify.h`

**Purpose**
- Declares option-type enum and verifier API for supplicant setting validation.

**Important symbols/configuration**
- `NMSupplOptType` enum values:
  - `INVALID`, `INT`, `BYTES`, `UTF8`, `KEYWORD`, `STRING`, sentinel `_NUM`.
- Function:
  - `nm_supplicant_settings_verify_setting(const char *key, const char *value, guint32 len)`.

**Dependencies**
- GLib scalar types via included compilation context (`guint32`).

**Integration role**
- Shared interface for modules that must validate/interpret key/value options before writing supplicant config.

**Risks / edge cases**
- `NM_SUPPL_OPT_TYPE_STRING` exists in enum but is not emitted by current verifier implementation; callers should not assume all enum values are actively produced.

**Study notes**
- Treat enum as ABI contract; changing ordering/values may impact dependent code.

---

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-types.h`

**Purpose**
- Central type/constants header for supplicant integration: D-Bus identifiers, capability encoding, driver enums, and shared data structs for BSS/peer state.

**Important symbols/configuration**
- D-Bus constants:
  - service/path/interface: `NM_WPAS_DBUS_SERVICE`, `NM_WPAS_DBUS_PATH`, `NM_WPAS_DBUS_INTERFACE`.
  - derived interface/error names (`...Interface`, `...BSS`, `...InterfaceExists`, etc.).
- Default Wi-Fi driver string:
  - `NM_WPAS_DEFAULT_WIFI_DRIVER` depends on `HAVE_WEXT`.
- Capability model:
  - `NMSupplCapType` enum.
  - two-bit ternary encoding per capability in `NMSupplCapMask`.
  - helpers: `NM_SUPPL_CAP_MASK_SET/GET`, `NM_SUPPL_CAP_TO_CHAR`.
- Error/driver enums:
  - `NMSupplicantError`, `NMSupplicantDriver`.
- Shared runtime structs:
  - `NMSupplicantBssInfo` and `NMSupplicantPeerInfo` (scan/peer metadata + list/cancellable bookkeeping).

**Dependencies**
- `c-list` intrusive list API.
- `libnm-base` core types (`NMTernary`, Wi-Fi flags, addresses, etc.).
- GLib object/value types through transitive includes.

**Integration role**
- Foundational schema consumed by manager/interface/config code; standardizes how NM represents supplicant capabilities, object paths, and discovery state.

**Risks / edge cases**
- Capability packing is bit-layout sensitive; adding `NMSupplCapType` requires synchronized updates (including logging/parsing sites).
- Driver default conditional on build-time `HAVE_WEXT` can change behavior across builds.
- BSS/peer structs include mutable flags/list links; lifecycle misuse can corrupt intrusive lists.

**Study notes**
- Read capability helper macros carefully; ternary semantics (`DEFAULT/TRUE/FALSE`) are encoded as `0/2/1`-style bit patterns.
- Follow comment reminder: new capability types require logging support in manager capability callback.

