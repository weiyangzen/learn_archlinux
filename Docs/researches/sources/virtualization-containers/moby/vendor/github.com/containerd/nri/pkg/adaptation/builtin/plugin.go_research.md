# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/builtin/plugin.go

Source group: `group-033225-1fa54ebd9a32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/builtin/plugin.go`

### Purpose
Implements an in-process (“builtin”) NRI plugin adapter that satisfies the NRI `PluginService` API by delegating each RPC/event callback to optional function fields in `BuiltinHandlers`. It provides default no-op/empty responses when handlers are absent.

### Important symbols and configuration
- `type BuiltinPlugin struct`
  - `Base`, `Index`: identity/ordering metadata fields (not used in this file’s logic).
  - `Handlers BuiltinHandlers`: injected callback set.
- `type BuiltinHandlers struct`
  - Function pointers for lifecycle hooks:
    - Plugin lifecycle: `Configure`, `Synchronize`
    - Pod sandbox events: `RunPodSandbox`, `StopPodSandbox`, `RemovePodSandbox`, `UpdatePodSandbox`, `PostUpdatePodSandbox`
    - Container events: `CreateContainer`, `PostCreateContainer`, `StartContainer`, `PostStartContainer`, `UpdateContainer`, `PostUpdateContainer`, `StopContainer`, `RemoveContainer`
    - Validation: `ValidateContainerAdjustment`
- `Configure(...)`
  - Calls custom `Handlers.Configure` if present.
  - If returned `ConfigureResponse.Events == 0`, auto-derives event subscriptions from non-nil handler functions using `api.EventMask`.
- Per-event methods
  - Pattern: if handler exists, call it; otherwise return empty response with `nil` error.
- `ValidateContainerAdjustment(...)`
  - Special behavior: converts handler error into **non-transport rejection response** (`Reject: true`, `Reason: err.Error()`), returns `nil` Go error.

### Dependencies
- `context`
- `github.com/containerd/nri/pkg/api`
  - Request/response/event types and `EventMask` bit operations.
- No other local package dependencies in this file.

### Integration role
Acts as the glue layer between container runtime internals and NRI wire/service contracts for builtin plugins:
- Lets runtime compose a plugin by assigning only the handlers it needs.
- Ensures API compatibility by always returning valid response objects.
- Auto event mask generation reduces config burden and keeps subscriptions aligned with implemented callbacks unless explicitly overridden in `Configure`.

### Risks / edge cases
- `Configure` fallback behavior depends on `rpl.Events == 0`; an intentional “subscribe to nothing” from custom configure cannot be distinguished from “unset” and will be overwritten by inferred events.
- `Configure` initializes `rpl` to empty response before custom call; if custom handler returns `nil, err`, subsequent `rpl.Events` access would panic (caller contract likely expects non-nil response, but not enforced here).
- Silent no-op defaults can hide missing handler wiring during integration/testing.
- `ValidateContainerAdjustment` returns rejection details via response instead of error; callers must interpret `Reject` properly or risk accepting invalid adjustments.
- `StateChange` is legacy no-op with TODO; protocol evolution may remove/alter this path.

### Study notes
- This is an adapter/facade pattern implemented with function fields.
- Event subscription inference in `Configure` is the core behavior to remember.
- Most methods are transport shims; real policy logic lives in injected `BuiltinHandlers` callbacks.

