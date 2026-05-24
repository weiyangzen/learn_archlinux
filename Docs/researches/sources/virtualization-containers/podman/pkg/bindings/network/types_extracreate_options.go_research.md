# Research: sources/virtualization-containers/podman/pkg/bindings/network/types_extracreate_options.go

Source group: `group-034686-9e227b92a7d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/bindings/network/network.go`
- **Purpose:** Client-side Podman bindings for network lifecycle and membership operations (`create/update/inspect/remove/list/connect/disconnect/exists/prune`) over HTTP.
- **Important symbols/configuration:** `CreateWithOptions` supports query-only `ExtraCreateOptions` plus JSON body `types.Network`; `Disconnect` conditionally includes `Force` only if explicitly set (`Changed("Force")`); `Exists` maps to `/exists` endpoint and returns `response.IsSuccess()` instead of decoding JSON.
- **Dependencies:** `bindings.GetClient` and `conn.DoRequest` transport layer; `jsoniter` for body serialization; network/domain structs from `libnetwork/types` and `entities/types`.
- **Integration role:** Thin translation layer from Go API to Podman REST paths (`/networks/...`), handling nil-option defaults, query param generation, and response decoding.
- **Risks:** `Update` marshals `options` directly and will send JSON `null` if caller passes `nil`; create defaults `nil network` to empty object (server-side validation burden); path/endpoint coupling is hardcoded and sensitive to API drift.
- **Study notes:** Compare this file against server handlers to confirm required/optional fields per endpoint and whether omitted vs zero-value semantics are intentional.

### `sources/virtualization-containers/podman/pkg/bindings/network/types.go`
- **Purpose:** Declares option/data carrier structs for network binding operations, with `go:generate` hooks for fluent setters/getters and param conversion helpers.
- **Important symbols/configuration:** Pointer fields encode “unset vs set” for booleans/strings/IPs; tags include `scheme:"range"` (`IPRange`) and `schema:"ignoreIfExists"` (`ExtraCreateOptions`); `UpdateOptions` uses explicit JSON keys (`adddnsservers`, `removednsservers`).
- **Dependencies:** `net` package types (`net.IP`, `net.IPNet`); generator at `../generator/generator.go`.
- **Integration role:** Schema contract used by both generated helper files and runtime request builders in `network.go`.
- **Risks:** Mixed tag keys (`scheme` vs `schema`) could be easy to misread/maintain; map/slice fields default to `nil`, so callers must know whether “empty” means clear/no-op server-side.
- **Study notes:** Verify generator behavior for pointer vs non-pointer fields and map/slice serialization to query params.

### `sources/virtualization-containers/podman/pkg/bindings/network/types_create_options.go`
- **Purpose:** Generated fluent API and param helpers for `CreateOptions`.
- **Important symbols/configuration:** `With*` mutators for all fields; `Get*` returns zero value when unset; `ToParams()` delegates serialization to shared utility.
- **Dependencies:** `bindings/internal/util` (`Changed`, `ToParams`), `net`, `net/url`.
- **Integration role:** Convenience layer for callers constructing create query options consistently.
- **Risks:** Zero-value fallback in `Get*` can hide “unset” state if caller ignores `Changed`; map fields returned directly (no defensive copy).
- **Study notes:** Track whether `CreateOptions` is still used by current create code path (current `CreateWithOptions` takes `types.Network` + `ExtraCreateOptions`).

### `sources/virtualization-containers/podman/pkg/bindings/network/types_disconnect_options.go`
- **Purpose:** Generated helpers for `DisconnectOptions`.
- **Important symbols/configuration:** `WithForce`, `GetForce`, `Changed`, `ToParams`.
- **Dependencies:** `bindings/internal/util`, `net/url`.
- **Integration role:** Supports explicit-force semantics; in `Disconnect`, `Changed("Force")` gates inclusion of force in JSON body.
- **Risks:** If callers only use `GetForce` and not `Changed`, they may conflate unset with explicit `false`.
- **Study notes:** This file is key to the subtle behavior difference between omitted `Force` and sending `Force:false`.

### `sources/virtualization-containers/podman/pkg/bindings/network/types_exists_options.go`
- **Purpose:** Generated boilerplate for empty `ExistsOptions`.
- **Important symbols/configuration:** Only `Changed` and `ToParams`; no fields.
- **Dependencies:** `bindings/internal/util`, `net/url`.
- **Integration role:** Keeps API signature pattern consistent across bindings even when endpoint has no options.
- **Risks:** Minimal; could create confusion because options type exists but has no effect.
- **Study notes:** Check whether other bindings follow the same empty-options convention for consistency.

### `sources/virtualization-containers/podman/pkg/bindings/network/types_extracreate_options.go`
- **Purpose:** Generated helpers for `ExtraCreateOptions`.
- **Important symbols/configuration:** `IgnoreIfExists` pointer bool with fluent setter/getter; serialized via `ToParams()` using struct tag in `types.go`.
- **Dependencies:** `bindings/internal/util`, `net/url`.
- **Integration role:** Enables query-level create behavior that is intentionally outside the network JSON config body.
- **Risks:** Behavior depends on correct tag handling in util serializer; unset vs false distinction matters for backward-compatible default behavior.
- **Study notes:** Validate wire output key is exactly `ignoreIfExists` and matches server expectation.

### `sources/virtualization-containers/podman/pkg/bindings/network/types_inspect_options.go`
- **Purpose:** Generated boilerplate for empty `InspectOptions`.
- **Important symbols/configuration:** `Changed`, `ToParams` only.
- **Dependencies:** `bindings/internal/util`, `net/url`.
- **Integration role:** Placeholder for future inspect query params while preserving stable API shape.
- **Risks:** None functional today; possible false impression that options are supported.
- **Study notes:** Low-priority unless server adds inspect filters/flags.

### `sources/virtualization-containers/podman/pkg/bindings/network/types_list_options.go`
- **Purpose:** Generated helpers for `ListOptions`.
- **Important symbols/configuration:** `Filters map[string][]string` with fluent setter/getter; `ToParams` handles query encoding.
- **Dependencies:** `bindings/internal/util`, `net/url`.
- **Integration role:** Main client-side mechanism to narrow `/networks/json` results.
- **Risks:** Query encoding of nested map/slice must match server parser; mutable map returned directly.
- **Study notes:** Inspect `util.ToParams` output format for filter keys (often a common source of API mismatch).

### `sources/virtualization-containers/podman/pkg/bindings/network/types_prune_options.go`
- **Purpose:** Generated helpers for prune filters.
- **Important symbols/configuration:** Same pattern as list: `Filters` map and param conversion.
- **Dependencies:** `bindings/internal/util`, `net/url`.
- **Integration role:** Controls selection scope for `/networks/prune`.
- **Risks:** Incorrect filter encoding could prune unintended networks or none.
- **Study notes:** Treat as high-impact path; confirm expected filter syntax in API docs/server tests.

### `sources/virtualization-containers/podman/pkg/bindings/network/types_remove_options.go`
- **Purpose:** Generated helpers for remove options (`Force`, `Timeout`).
- **Important symbols/configuration:** Pointer fields preserve explicit set state; fluent setters and zero-value getters.
- **Dependencies:** `bindings/internal/util`, `net/url`.
- **Integration role:** Feeds query params for DELETE `/networks/%s`, influencing removal aggressiveness and timing.
- **Risks:** `Timeout` zero vs unset ambiguity if caller uses getter only; dangerous combinations with `Force=true`.
- **Study notes:** Verify server behavior for `Timeout` units and default when omitted.

### `sources/virtualization-containers/podman/pkg/bindings/network/types_update_options.go`
- **Purpose:** Generated helpers for network DNS update options.
- **Important symbols/configuration:** Slice fields `AddDNSServers`, `RemoveDNSServers` with fluent setters/getters; `ToParams` exists but update flow in `network.go` uses JSON body marshal directly.
- **Dependencies:** `bindings/internal/util`, `net/url`.
- **Integration role:** Caller-facing construction API for payload consumed by `Update`.
- **Risks:** `ToParams` is likely unused for update, which may confuse maintainers; nil vs empty slices can produce different JSON semantics depending on marshal path.
- **Study notes:** Confirm whether server interprets omitted DNS lists differently from empty arrays (important for no-op vs clear operations).

