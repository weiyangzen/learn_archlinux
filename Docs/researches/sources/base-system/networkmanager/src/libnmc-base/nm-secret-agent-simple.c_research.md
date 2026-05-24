# Research: sources/base-system/networkmanager/src/libnmc-base/nm-secret-agent-simple.c

Source group: `group-004072-ffecc83c20ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnmc-base/README.md`
- **Purpose:** Defines `libnmc-base` as a client-side helper layer on top of `libnm`, intended for tools like nmcli/nmtui.
- **Important symbols/configuration:** Conceptual scope note: similar to `libnm-client-aux-extern` but with a different functional scope.
- **Dependencies:** Explicitly claims no extra deps beyond `libnm`.
- **Integration role:** Meant to be statically linkable by any `libnm` client.
- **Risks:** Scope boundaries vs. adjacent helper libs can drift and cause duplicate helpers or unclear ownership.
- **Study notes:** Treat this as module intent/contract documentation; use it to evaluate whether helpers belong here or in other client-aux libs.

### `sources/base-system/networkmanager/src/libnmc-base/meson.build`
- **Purpose:** Builds `libnmc-base` as a static library target `nmc-base`.
- **Important symbols/configuration:** `static_library('nmc-base', sources: ...)` with four C units: `nm-client-utils.c`, `nm-secret-agent-simple.c`, `nm-vpn-helpers.c`, `nm-polkit-listener.c`.
- **Dependencies:** `libnm_dep`, `glib_dep`.
- **Integration role:** Aggregates client utility/auth/secret/VPN helpers into one linkable internal client library.
- **Risks:** Static linking means ABI stability is less critical than API consistency, but duplicate symbol/ODR-like conflicts can still occur across large builds.
- **Study notes:** Good entry point for mapping feature ownership in this submodule.

### `sources/base-system/networkmanager/src/libnmc-base/nm-client-utils.c`
- **Purpose:** General client-side utility implementation: parsing/validation, state-to-string mapping, activation-state synthesis, terminal glyph handling, QR printing, and password-file parsing.
- **Important symbols/configuration:**  
  - Parsing: `nmc_string_to_uint`, `nmc_string_to_bool`, `nmc_string_to_ternary_full`, `_nmc_string_is_valid`.  
  - Device/connection text mapping via many `NM_UTILS_LOOKUP_STR_DEFINE(...)` tables.  
  - Activation logic: `nmc_activation_get_effective_state()`.  
  - Terminal output: `nmc_wifi_strength_bars()`, `nmc_password_subst_char()`, `nmc_print_qrcode()`.  
  - Secret file parsing: `nmc_utils_read_passwd_file()`, `nmc_utils_parse_passwd_file()`.
- **Dependencies:** `libnm` object/state APIs, `libnm-glib-aux` helpers (`nm-secret-utils`, `nm-io-utils`), included local `qrcodegen.c`, and GLib facilities.
- **Integration role:** Shared utility core for nmcli/nmtui-style clients; centralizes user-facing state strings and secret-input parsing.
- **Risks:**  
  - Legacy conversion path still uses `strtoul` (`FIXME` present).  
  - Password parser mutates input buffer and enforces UTF-8; callers must pass mutable data and handle strict validation failures.  
  - Terminal feature detection (`TERM=linux`, locale) can produce environment-specific output behavior.  
  - Huge enum→string tables must track upstream enum additions to avoid stale “unknown” messaging.
- **Study notes:** Focus on three high-impact paths: ternary/bool parsing behavior, activation effective-state decision tree, and `<setting>.<property>:<secret>` parsing semantics.

### `sources/base-system/networkmanager/src/libnmc-base/nm-client-utils.h`
- **Purpose:** Public header for client utility APIs from `nm-client-utils.c`.
- **Important symbols/configuration:** Exposes conversion helpers, state/reason string APIs, activation-state resolver, QR/password helpers, and password-file parsers; includes `NMCStringToTernaryFlags`.
- **Dependencies:** `nm-active-connection.h`, `nm-device.h`, `nm-libnm-core-utils.h`.
- **Integration role:** Primary include for consumers needing these client-side helpers.
- **Risks:** Header exposes some APIs marked as questionable (`FIXME` for `nmc_bond_validate_mode` visibility), indicating possible future API churn.
- **Study notes:** Use this header as the index for tracing utility usage across nmcli/nmtui.

### `sources/base-system/networkmanager/src/libnmc-base/nm-polkit-listener.c`
- **Purpose:** Implements `NMPolkitListener`, a PolicyKit authentication agent listener used by CLI/TUI clients.
- **Important symbols/configuration:**  
  - D-Bus constants for polkit/logind names, paths, interfaces.  
  - Signals: `registered`, `request-sync`, `error`.  
  - Core flow: `agent_register()`, `retrieve_session_id()`, `dbus_method_call_cb()` for `BeginAuthentication`/`CancelAuthentication`.  
  - Per-request state machine: `AuthRequest` with child helper I/O watchers to `polkit-agent-helper-1`.
- **Dependencies:** GObject/GIO/GDBus, logind+polkit D-Bus contracts, `nm-auth-subject`, `nm-dbus-aux`, `nm-str-buf`, c-list.
- **Integration role:** Bridges polkit D-Bus auth requests to synchronous user credential prompting via emitted signal callbacks in client UIs.
- **Risks:**  
  - Complex async I/O and lifecycle cleanup; race/cancellation edge cases are non-trivial.  
  - Reliance on external helper `polkit-agent-helper-1` path presence.  
  - Authentication protocol parsing is string-command based (`PAM_PROMPT_*`, `SUCCESS`/`FAILURE`), so unexpected helper output fails auth.
- **Study notes:** Read in event-flow order: construction/subscription → name-owner handling → registration → BeginAuthentication request lifecycle → cleanup/dispose.

### `sources/base-system/networkmanager/src/libnmc-base/nm-polkit-listener.h`
- **Purpose:** Public type/signals/constructor declarations for `NMPolkitListener`.
- **Important symbols/configuration:** Signal name macros (`REGISTERED`, `REQUEST_SYNC`, `ERROR`, plus legacy success/failure names), type macros, `nm_polkit_listener_new()`.
- **Dependencies:** GObject type system via included framework headers from compilation unit.
- **Integration role:** Consumer-facing contract for attaching to auth prompts and listener state events.
- **Risks:** Declares `AUTH_SUCCESS`/`AUTH_FAILURE` signal macros not visibly emitted in current C file, which may indicate legacy API residue.
- **Study notes:** Verify actual emitted signal set in class init when wiring client handlers.

### `sources/base-system/networkmanager/src/libnmc-base/nm-secret-agent-simple.c`
- **Purpose:** Implements `NMSecretAgentSimple`, a lightweight NetworkManager secret agent for interactive secret requests.
- **Important symbols/configuration:**  
  - Request tracking: `RequestData`, `priv->requests` hash keyed by request ID.  
  - Signal: `request-secrets`.  
  - Secret modeling: `NMSecretAgentSimpleSecret` via `SecretReal` wrappers for property/secret/VPN/WireGuard peer PSK.  
  - Secret collection logic per connection type: Wi-Fi/802.1X/PPPoE/GSM/CDMA/Bluetooth/MACsec/WireGuard/VPN.  
  - VPN external UI path: `try_spawn_vpn_auth_helper()` async IPC with plugin auth dialog; fallback to hardcoded VPN secret hints.
- **Dependencies:** `NMSecretAgentOld` API, connection/setting types from libnm, VPN helper layer (`nm-vpn-helpers`), GLib async streams/processes.
- **Integration role:** Core credential acquisition backend for nmcli/nmtui; emits UI-facing prompt payload and accepts response via `nm_secret_agent_simple_response()`.
- **Risks:**  
  - Many protocol-specific branches; regression risk when new setting types/secret semantics change.  
  - Async helper IPC parsing depends on expected keyfile schema (`[VPN Plugin UI]`).  
  - No persistent storage (`save_secrets`/`delete_secrets` are no-op), so behavior depends on interactive availability.
- **Study notes:** Key lifecycle to learn: `get_secrets()` enqueue → `nm_secret_agent_simple_enable()` gate → `request-secrets` emission → `response()` builds connection variant → callback completion.

### `sources/base-system/networkmanager/src/libnmc-base/nm-secret-agent-simple.h`
- **Purpose:** Public declarations/types for `NMSecretAgentSimple`.
- **Important symbols/configuration:** `NMSecretAgentSecretType`, `NMSecretAgentSimpleSecret` fields (`pretty_name`, `entry_id`, `value`, flags), request signal macro, constructor/response/enable APIs.
- **Dependencies:** `nm-secret-agent-old.h`.
- **Integration role:** Defines UI contract for secret prompts and response payload structure.
- **Risks:** Caller must manage `GPtrArray` secret values correctly and preserve semantic meaning of `entry_id`/`secret_type`; mistakes can mis-map secrets.
- **Study notes:** `entry_id` format conventions (especially VPN prefix `vpn.secrets.`) are central for correct round-trip mapping.

### `sources/base-system/networkmanager/src/libnmc-base/nm-vpn-helpers.c`
- **Purpose:** VPN-specific helper utilities: plugin discovery/loading, IPv6 capability checks, known secret-name catalogs, and OpenConnect authentication helper integration.
- **Important symbols/configuration:**  
  - Plugin APIs: `nm_vpn_get_plugin_infos()`, `nm_vpn_get_editor_plugin()`, `nm_vpn_supports_ipv6()`.  
  - Secret catalog: `nm_vpn_get_secret_names()` with hardcoded mappings by service type suffix.  
  - OpenConnect flow: `nm_vpn_openconnect_authenticate_helper()` spawns `openconnect --authenticate`, parses `COOKIE/HOST/FINGERPRINT/CONNECT_URL/RESOLVE`, writes results back into secret entries.
- **Dependencies:** libnm VPN plugin-info/editor interfaces, process spawning, utility file/path search, secret struct from `nm-secret-agent-simple`.
- **Integration role:** Shared support layer used by secret agent and potentially other client components for VPN UX/capability decisions.
- **Risks:**  
  - External binary dependency and output-format coupling (`openconnect` text variables).  
  - Hardcoded service-type handling may lag new VPN plugins.  
  - Error messages and fallback behavior depend on plugin metadata consistency.
- **Study notes:** For VPN troubleshooting, start at plugin lookup/load path, then inspect OpenConnect parser expectations and secret `entry_id` rewrite logic.

### `sources/base-system/networkmanager/src/libnmc-base/nm-vpn-helpers.h`
- **Purpose:** Header for VPN helper APIs and `NmcVpnPasswordName`.
- **Important symbols/configuration:** Declarations for plugin info retrieval, editor plugin load, IPv6 support check, secret-name lookup, OpenConnect helper.
- **Dependencies:** libnm VPN-related types (included transitively in users/build).
- **Integration role:** Public interface consumed by secret agent and other client code needing VPN metadata/auth helpers.
- **Risks:** API couples consumers to internal secret-name conventions and OpenConnect-specific helper behavior.
- **Study notes:** Small surface area; easiest entry for understanding available VPN utility hooks.

### `sources/base-system/networkmanager/src/libnmc-base/qrcodegen.c`
- **Purpose:** Embedded third-party QR Code generation engine (Project Nayuki) used for terminal QR rendering.
- **Important symbols/configuration:**  
  - Public encoders: `qrcodegen_encodeText`, `qrcodegen_encodeBinary`, `qrcodegen_encodeSegments*`.  
  - Core internals: RS ECC (`calcReedSolomon*`), mask scoring/application, module drawing, segment bit accounting.  
  - Constants/tables for ECC codewords, block counts, penalties.
- **Dependencies:** Standard C only (`assert`, `stdlib`, `string`); no GLib/libnm coupling inside library code.
- **Integration role:** Included directly by `nm-client-utils.c` (not linked separately) to generate in-terminal QR patterns.
- **Risks:**  
  - Vendored code divergence from upstream security/bugfixes.  
  - Heavy assert-based defensive checks; behavior differs between debug/release assert configurations.  
  - Must preserve expected buffer sizing contracts from header macros.
- **Study notes:** Treat as mostly self-contained algorithm module; integration-relevant part is API contract and buffer-size constraints.

### `sources/base-system/networkmanager/src/libnmc-base/qrcodegen.h`
- **Purpose:** Public API/spec header for QR generation library.
- **Important symbols/configuration:** Enums (`qrcodegen_Ecc`, `qrcodegen_Mask`, `qrcodegen_Mode`), `qrcodegen_Segment`, size macros (`qrcodegen_BUFFER_LEN_FOR_VERSION`, `qrcodegen_BUFFER_LEN_MAX`), encode/query APIs.
- **Dependencies:** C std headers only (`stdbool.h`, `stddef.h`, `stdint.h`).
- **Integration role:** Defines all caller-facing constraints used by `nmc_print_qrcode` path.
- **Risks:** Caller misuse of buffer sizing or overlap constraints can corrupt output; API assumes strict preconditions.
- **Study notes:** Header comments are unusually complete; use them as authoritative contract when reviewing QR integration correctness.

