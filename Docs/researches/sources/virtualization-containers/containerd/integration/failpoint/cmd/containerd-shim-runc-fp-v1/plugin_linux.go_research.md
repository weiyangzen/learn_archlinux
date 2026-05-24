# Research: sources/virtualization-containers/containerd/integration/failpoint/cmd/containerd-shim-runc-fp-v1/plugin_linux.go

Source group: `group-028447-6a227fbdeecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/integration/failpoint/cmd/containerd-shim-runc-fp-v1/main_linux.go`

**Purpose**
- Minimal Linux entrypoint for a failpoint-enabled shim binary variant.
- Starts containerd shim runtime manager under a distinct runtime type: `io.containerd.runc-fp.v1`.

**Important symbols / configuration**
- `main()`: calls `shim.RunShim(context.Background(), manager.NewShimManager("io.containerd.runc-fp.v1"))`.
- Runtime type string is the key integration knob; this identifies this shim implementation to containerd.

**Dependencies**
- `cmd/containerd-shim-runc-v2/manager` for shim manager construction.
- `pkg/shim` for generic shim lifecycle bootstrap.

**Integration role**
- Provides the executable that containerd launches when runtime type `io.containerd.runc-fp.v1` is selected.
- Delegates functional behavior to plugin registration logic in companion files (notably `plugin_linux.go`).

**Risks**
- Very little local risk; correctness depends on matching runtime type registration/config in higher layers.
- If runtime type string drifts from expected config, shim selection fails.

**Study notes**
- This file is intentionally thin; behavior customization is injected via plugin system side effects at init time in other files.

---

### FILE: `sources/virtualization-containers/containerd/integration/failpoint/cmd/containerd-shim-runc-fp-v1/plugin_linux.go`

**Purpose**
- Registers a `task` TTRPC plugin that wraps standard runc-v2 task service with failpoint interception.
- Enables per-API fault injection driven by OCI annotations in `config.json`.

**Important symbols / configuration**
- `const failpointPrefixKey = "io.containerd.runtime.v2.shim.failpoint."`
  - Annotation key format: `io.containerd.runtime.v2.shim.failpoint.<MethodName>`.
  - Example value syntax (from comment): `1*off->1*error(please retry)`.
- `init()`: `registry.Register(...)` for plugin `{Type: TTRPCPlugin, ID: "task"}` requiring:
  - `plugins.EventPlugin` (`publisher`)
  - `plugins.InternalPlugin` (`shutdown`)
- `taskServiceWithFp`:
  - `fps map[string]*failpoint.Failpoint` (method-name keyed controllers)
  - `local taskapi.TTRPCTaskService` (real service)
- `UnaryServerInterceptor()`:
  - Extracts method name via `filepath.Base(info.FullMethod)`.
  - Evaluates corresponding failpoint before invoking actual RPC method.
- `newFailpointFromOCIAnnotation()`:
  - Reads cwd, expects shim cwd is bundle dir.
  - Loads OCI spec from `bundle/config.json` (`oci.ConfigFilename`).
  - Parses matching annotations into failpoint objects.

**Dependencies**
- Containerd task API v3, shim task service (`cmd/containerd-shim-runc-v2/task`).
- Internal failpoint package (`internal/failpoint`).
- OCI spec reader (`pkg/oci`), plugin framework (`plugin`, `registry`, `plugins`), TTRPC.

**Integration role**
- Acts as fault-injection layer for shim task unary APIs without replacing core task implementation.
- Useful for integration tests of retry/error handling in container lifecycle operations.

**Risks**
- Startup hard-fails if:
  - cwd is unexpected,
  - `config.json` cannot be read,
  - failpoint expression is invalid.
- Annotation-driven control is dynamic per bundle, but parsing occurs at init; no live reload.
- Method matching depends on `info.FullMethod` basename; naming mismatch would silently skip failpoint.
- Uses internal package path (`internal/failpoint`), coupling to containerd internals and possible refactor fragility.

**Study notes**
- Key extension point is `shim.TTRPCServerUnaryOptioner`; failpoints are enforced in interceptor, not by replacing RPC registrations.
- Design keeps normal task service behavior intact (`task.NewTaskService`) and injects failure only when annotation key/method matches.

