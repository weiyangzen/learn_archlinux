# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/cow/cow.go

Source group: `group-028659-ef1361a779d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/cow/cow.go`

**Purpose**
- Defines core abstraction interfaces for “container on Windows” (`cow`) runtime objects in `hcsshim`: process lifecycle, process creation host, and container lifecycle.
- This file is contract-only (no implementation), shaping how higher layers interact with host containers and utility VMs.

**Important symbols / configuration**
- Build constraint: `//go:build windows`  
  - This API surface is Windows-only.
- `type Process interface`  
  - Process lifecycle and I/O control: `Close`, `Wait`, `ExitCode`, `Kill`, `Signal`.
  - Stream management: `Stdio()`, `CloseStdin`, `CloseStdout`, `CloseStderr`.
  - Terminal behavior: `ResizeConsole`.
  - Identity: `Pid`.
- `type ProcessHost interface`  
  - Factory and capability metadata: `CreateProcess`, `OS`, `IsOCI`.
  - `CreateProcess` takes host-specific config (`interface{}`), with comments indicating OCI vs HCS-specific parameter models.
- `type Container interface` (extends `ProcessHost`)  
  - Container lifecycle: `Start`, `Shutdown`, `Terminate`, `Wait`, `Close`.
  - State/identity: `ID`, `WaitChannel`, `WaitError`.
  - Management/introspection: `Properties` (schema1), `PropertiesV2` (schema2), `Modify`.

**Dependencies**
- Standard library: `context`, `io`.
- Internal HCS schemas:
  - `github.com/Microsoft/hcsshim/internal/hcs/schema1`
  - `github.com/Microsoft/hcsshim/internal/hcs/schema2` (aliased `hcsschema`)
- Strong dependency on Windows container stack semantics and HCS schema types.

**Integration role**
- Serves as a boundary layer between containerd/hcsshim orchestration logic and concrete implementations (host container vs utility VM, WCOW/LCOW modes).
- Enables polymorphic handling of process/container operations while preserving host-specific details via `interface{}` config and signal options.
- `WaitChannel` + `WaitError` suggests async termination observation patterns used by runtime/shim components.

**Risks / caveats**
- Heavy use of `interface{}` for `CreateProcess`, `Signal`, `Modify` weakens compile-time type safety and shifts validation to runtime.
- `WaitError` explicitly not thread-safe before `WaitChannel` closes; misuse can introduce races.
- Dual schema support (`schema1` and `schema2`) increases compatibility burden and potential behavioral divergence.
- `Close` semantics may include termination “depending on implementation,” so callers must not assume purely resource cleanup.

**Study notes**
- When tracing behavior, focus on concrete implementations of these interfaces in adjacent `hcsshim/internal/cow` platform-specific files.
- Track how OCI vs non-OCI selection (`IsOCI`) influences the expected process config type at callsites.
- Validate call ordering around process/container waits and stream closure to avoid deadlocks/leaks in shim integrations.

