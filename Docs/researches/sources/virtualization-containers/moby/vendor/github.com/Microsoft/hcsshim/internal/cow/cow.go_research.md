# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/cow/cow.go

Source group: `group-032906-981248419b0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/cow/cow.go`

### Purpose
Defines core **Windows-only** (`//go:build windows`) interfaces for container/utility-VM operations in hcsshim’s `internal/cow` package:
- `Process`: lifecycle + stdio + signaling for a process inside a container/VM.
- `ProcessHost`: factory/host abstraction for creating processes.
- `Container`: container lifecycle + process hosting + property queries + modification hooks.

This file is an API contract layer (interfaces only), not an implementation.

### Important symbols and configuration
- `Process` methods capture process control surface: `Create` is absent here (done via host), but includes `Close*`, `Pid`, `Stdio`, `ResizeConsole`, `Kill`, `Signal`, `Wait`, `ExitCode`.
- `ProcessHost.CreateProcess(ctx, config interface{})`: host-specific process config contract.
- `ProcessHost.IsOCI()`: key behavioral switch for expected process config shape (OCI spec vs HCS-specific params).
- `Container` embeds `ProcessHost`, so containers are also process hosts.
- Dual property APIs:
  - `Properties(...schema1.PropertyType)` -> V1 (`schema1.ContainerProperties`)
  - `PropertiesV2(...hcsschema.PropertyType)` -> V2 (`hcsschema.Properties`)
- Wait model:
  - blocking `Wait()`
  - channel-based `WaitChannel()`
  - `WaitError()` with explicit thread-safety caveat (call only after channel close).

### Dependencies
- Stdlib: `context`, `io`.
- HCS schema packages:
  - `internal/hcs/schema1`
  - `internal/hcs/schema2` (aliased `hcsschema`).

These dependencies show this interface is designed to bridge multiple HCS schema generations.

### Integration role
This is a central abstraction seam for higher-level runtime code (containerd/Moby integration paths) to interact with WCOW/LCOW implementations without binding to concrete host/container types. It standardizes lifecycle, signaling, stdio, and property inspection across host and utility VM boundaries.

### Risks / sharp edges
- Heavy use of `interface{}` (`CreateProcess`, `Signal`, `Modify`) pushes type safety to runtime.
- `Close()` semantics are implementation-dependent and may terminate process/container unexpectedly if callers assume “resource-only” close.
- `Stdio()` may return nil streams; callers must nil-check.
- `Wait()` may return due to connection failure, not only normal exit.
- `WaitError()` explicitly not thread-safe before `WaitChannel` closure; misuse can race.

### Study notes
- Track concrete implementers of `Process`, `ProcessHost`, and `Container` to understand actual WCOW/LCOW behavior and error mapping.
- Verify how `IsOCI()` is consumed by callers to select config object types.
- Compare where V1 vs V2 property paths are used; this indicates compatibility boundaries and migration state.

