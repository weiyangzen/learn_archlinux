# Research: sources/base-system/networkmanager/src/core/nm-connectivity.h

Source group: `group-003937-5f44b19d8bfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/core/nm-connectivity.c`

**Purpose**
Implements NetworkManager’s active connectivity-check engine (`NMConnectivity`), including config tracking, per-interface async checks, DNS resolution path selection, HTTP probing, result classification, and lifecycle/cancellation handling.

**Important symbols/configuration**
- `NMConnectivity` singleton (`nm_connectivity_get`) with private state:
  - active handles list, completed-queue list
  - current connectivity config (`ConConfig`: `uri`, `host`, `port`, `response`, `timeout`)
  - `enabled`, `uri_valid`, `interval`
- `NMConnectivityCheckHandle` tracks one async check (iface spec, family, callback, timeout source, completion state/reason, request id).
- `WITH_CONCHECK` gates real connectivity probing; without it, checks produce fake/error paths.
- `update_config()` consumes `NMConfigData` connectivity keys (URI/response/timeout/interval/enabled), validates URI scheme, parses host/port, emits `config-changed`.
- Probing pipeline:
  - preflight `check_platform_config()` (carrier/address/route checks)
  - DNS via `systemd-resolved` D-Bus if available, else GLib resolver
  - libcurl multi-socket request with timeout + callbacks
  - response classification into `FULL`, `PORTAL`, `LIMITED`, `ERROR`, etc.

**Dependencies**
- GLib/GObject main loop, async/D-Bus/cancellable APIs.
- libcurl multi interface (`curl_multi_*`, socket/timer callbacks).
- NM core services: `NMConfig`, `NMDnsManager`, platform cache/route/address objects (`nm_platform_*`, `nmp-cache`), logging macros.
- Linux route scope constants (`RT_SCOPE_UNIVERSE`) for IPv4 global-route check.

**Integration role**
- Acts as the central connectivity-check service used by core NM logic.
- Bridges runtime config changes to behavior immediately.
- Produces normalized connectivity states for higher-level policy/state decisions.
- Uses interface binding (`CURLOPT_INTERFACE`) and resolver strategy to probe from specific link context.

**Risks / edge cases**
- Lifetime sensitivity: callbacks may free/affect `self`; code warns `self` can become dangling after callback invocation.
- libcurl callback constraints are handled via deferred completion queue; regression risk if future changes call completion directly from curl callbacks.
- URI parser intentionally rejects bracketed IPv6 literals (`host_and_port_from_uri` returns `FALSE` on `[`), limiting accepted URI formats.
- HTTPS is allowed but explicitly warned as unreliable for connectivity checks.
- If D-Bus connection is absent while resolved path selected, check returns `NM_CONNECTIVITY_ERROR`.
- Large unexpected body when empty response expected (>100KB) is treated as portal to cap resource use.

**Study notes**
- Result determination is not just HTTP code: header match (`X-NetworkManager-Status: online`) and body-prefix matching are first-class signals.
- `nm_connectivity_check_start()` may short-circuit to idle-completed states (`NONE`, `LIMITED`, `FAKE`, `ERROR`) before any network I/O.
- `check_platform_config()` semantics differ by family: IPv4 requires at least one global-scope route; IPv6 accepts any route.

---

### FILE: `sources/base-system/networkmanager/src/core/nm-connectivity.h`

**Purpose**
Public interface for the connectivity-check component: type/macros, state helpers, and async check API surface.

**Important symbols/configuration**
- `nm_connectivity_state_cmp()` defines ordering nuance: treats `PORTAL` as “greater” than `LIMITED` regardless of enum numeric ordering.
- Internal/special states exposed as negative values:
  - `NM_CONNECTIVITY_ERROR`, `NM_CONNECTIVITY_FAKE`, `NM_CONNECTIVITY_CANCELLED`, `NM_CONNECTIVITY_DISPOSING`.
- Main API:
  - `nm_connectivity_get()`
  - `nm_connectivity_check_enabled()`
  - `nm_connectivity_get_interval()`
  - `nm_connectivity_check_start(...)`
  - `nm_connectivity_check_cancel(...)`
- Signal name constant: `NM_CONNECTIVITY_CONFIG_CHANGED`.

**Dependencies**
- Depends on NM D-Bus interface types for `NMConnectivityState`.
- Uses platform type (`NMPlatform`) in `check_start` signature for preflight link checks.

**Integration role**
- Defines the contract other core components use to trigger/cancel checks and consume completion callbacks.
- Encapsulates implementation details behind opaque `NMConnectivityCheckHandle`.

**Risks / edge cases**
- Consumers must handle both standard connectivity states and negative internal states from callbacks.
- State comparison logic is non-trivial (`PORTAL` vs `LIMITED` special-case); callers should use helper rather than raw enum comparison.

**Study notes**
- Header shows deliberate separation: “public-ish” API + opaque handle, while complex resolver/curl behavior remains private in `.c`.
- Callback receives both manager object and per-request handle, enabling callers to correlate async completions safely.

