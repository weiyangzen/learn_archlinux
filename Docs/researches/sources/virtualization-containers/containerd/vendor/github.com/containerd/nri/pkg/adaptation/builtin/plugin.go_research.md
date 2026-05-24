# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/builtin/plugin.go

Source group: `group-028777-574a25a46b69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/builtin/plugin.go`

- **Purpose**
  - Implements an in-process “builtin” NRI plugin adapter (`BuiltinPlugin`) that satisfies the NRI `PluginService` RPC surface by delegating each RPC/event to optional function handlers.
  - Provides safe default behavior (mostly empty success responses) when specific handlers are not installed.

- **Important symbols / configuration points**
  - `BuiltinPlugin`:
    - `Base`, `Index`: identity/placement metadata fields (used externally; not interpreted in this file).
    - `Handlers BuiltinHandlers`: injection point for all lifecycle callbacks.
  - `BuiltinHandlers`:
    - Function fields for pod sandbox and container lifecycle hooks (`RunPodSandbox`, `CreateContainer`, `UpdateContainer`, etc.).
    - `Configure` and `Synchronize` are optional top-level control handlers.
  - `Configure(...)` behavior:
    - Calls custom `Handlers.Configure` first if present.
    - If returned `ConfigureResponse.Events == 0`, auto-builds event subscription mask from non-`nil` handlers via `api.EventMask.Set(...)`.
    - This auto-detection is the core “configuration” mechanism in this file.
  - `ValidateContainerAdjustment(...)` special contract:
    - Handler error is converted to a response with `Reject: true` and `Reason`, and returned as RPC success (`error == nil`).

- **Dependencies**
  - `context` from stdlib for request scoping/cancellation.
  - `github.com/containerd/nri/pkg/api` for all request/response/event types and `EventMask`.

- **Integration role**
  - Acts as the lightweight bridge between containerd runtime internals and NRI wire/API contracts for builtin plugins.
  - Lets higher layers provide only the callbacks they need while still exposing a complete NRI service implementation.
  - Maintains compatibility shim with `StateChange(...)` (currently no-op, TODO notes eventual removal from wire protocol).

- **Risks / edge cases**
  - `Configure`: if custom `Handlers.Configure` returns `nil` response, `rpl.Events` dereference will panic.
  - If custom `Configure` returns a nonzero `Events`, auto-detected events are skipped; stale/manual masks can silently miss intended callbacks.
  - Default no-op success responses can hide missing handler wiring during integration/testing.
  - `ValidateContainerAdjustment` maps handler errors to reject responses rather than RPC errors; callers must inspect `Reject` instead of RPC status.

- **Study notes**
  - Read this file as a dispatch table pattern: each RPC method is a thin wrapper around one optional handler.
  - The most consequential logic is in `Configure` (event subscription derivation) and `ValidateContainerAdjustment` (error-to-policy translation).
  - For behavior tracing, pair this with where `BuiltinPlugin.Handlers` is constructed to see actual runtime policy.

