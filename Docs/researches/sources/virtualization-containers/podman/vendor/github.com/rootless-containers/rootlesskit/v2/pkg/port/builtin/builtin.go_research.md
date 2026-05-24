# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/builtin.go

Source group: `group-035458-156b38cb759a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/builtin.go`

### Purpose
Defines the exported constructor entry points for RootlessKit’s `builtin` port driver by wiring parent/child driver factories to concrete implementations.

### Important Symbols / Configuration
- `NewParentDriver`: package-level function variable  
  - Signature: `func(logWriter io.Writer, stateDir string) (port.ParentDriver, error)`
  - Default target: `parent.NewDriver`
- `NewChildDriver`: package-level function variable  
  - Signature: `func(logWriter io.Writer) port.ChildDriver`
  - Default target: `child.NewDriver`

These are variables (not `const`/plain funcs), so callers/tests can replace them at runtime.

### Dependencies
- Standard lib: `io` (for `io.Writer`)
- Internal RootlessKit packages:
  - `pkg/port` (interfaces `ParentDriver`, `ChildDriver`)
  - `pkg/port/builtin/parent` (parent implementation)
  - `pkg/port/builtin/child` (child implementation)

### Integration Role
Acts as a thin indirection layer between higher-level code selecting the `builtin` driver and the concrete parent/child driver packages. It centralizes constructor exposure and keeps consumers dependent on interface-returning factory signatures.

### Risks
- Global mutable function variables can be overridden unintentionally, causing non-obvious runtime behavior.
- If replaced concurrently without synchronization, potential race conditions in tests or dynamic reconfiguration scenarios.
- Minimal file-level validation; correctness depends entirely on `parent.NewDriver` / `child.NewDriver` and callers’ handling.

### Study Notes
- This file is an API wiring point, not business logic.
- To understand behavior, follow into:
  - `.../builtin/parent` for host-side forwarding setup/state handling.
  - `.../builtin/child` for child-namespace side behavior.
- When reviewing testability patterns, this is a common dependency-injection seam via overridable package vars.

