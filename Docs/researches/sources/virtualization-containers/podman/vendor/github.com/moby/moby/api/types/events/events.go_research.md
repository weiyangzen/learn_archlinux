# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/events/events.go

Source group: `group-035342-0ef1c4ab27c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/events/events.go`

### Purpose
Defines the canonical event data model for Docker/Moby-style API events:
- Event category (`Type`)
- Event verb/status (`Action`)
- Event producer metadata (`Actor`)
- Full event payload (`Message`)

This is a shared contract layer for event emission, serialization, filtering, and client interpretation.

### Important Symbols / Configuration
- `type Type string`: event domain namespace.
- `const ...EventType`: known domains (`builder`, `container`, `image`, `network`, `service`, etc.).
- `type Action string`: operation/status namespace.
- `const Action...`: large action vocabulary (`create`, `start`, `die`, `pull`, `prune`, `connect`, etc.).
- Compatibility-prefixed actions:
  - `ActionExecCreate`, `ActionExecStart` (often emitted as prefix + `": <command>"`)
  - `ActionHealthStatus` plus fixed variants (`running`, `healthy`, `unhealthy`)
- `type Actor`:
  - `ID string`
  - `Attributes map[string]string` (labels/properties attached to event source)
- `type Message`:
  - `Type`, `Action`, `Actor`
  - `Scope` (`json:"scope,omitempty"`) for local vs swarm semantics
  - `Time`, `TimeNano` (`omitempty`)

### Dependencies
- No external imports in this file.
- Uses only Go built-ins and JSON struct tags for marshaling behavior.

### Integration Role
- Core schema/types package under vendored Moby API.
- Upstream and downstream components (daemon, CLI/API clients, filters, log/event consumers) rely on these exact string constants and struct field names.
- In vendored form, this stabilizes Podman-side compatibility with Docker/Moby event semantics.

### Risks / Edge Cases
- `Action` is not strictly normalized: some events are prefix-based free-form strings (`exec_*`, `health_status`), so equality checks can be brittle.
- Stringly-typed enums allow unknown/new values at runtime; consumers must be forward-compatible.
- `Actor.Attributes` is optional/unbounded; assumptions about key presence can break parsers.
- `Scope`, `Time`, `TimeNano` are optional (`omitempty`), so missing values must be handled.

### Study Notes
- Treat `ActionExec*` and `ActionHealthStatus*` as filtering anchors, not always exact whole-value matches.
- When building filters/parsers, prefer prefix-aware logic for `exec_*` and `health_status`.
- Validate how `Time` vs `TimeNano` are populated by emitters before using for ordering/deduplication.
- If comparing across versions, check for newly introduced `Type`/`Action` constants rather than hard-failing unknowns.

