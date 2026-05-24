# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/cni/registry.go

Source group: `group-028658-584f599775a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/cni/doc.go`
- **Purpose**: Declares package `cni` only.
- **Important symbols/configuration**: No package docs or symbols defined here.
- **Dependencies**: None in this file.
- **Integration role**: Acts as package anchor; actual behavior is in sibling files.
- **Risks**: No inline package documentation, so intent/contract discovery must come from implementation files.
- **Study notes**: Treat as structural-only; prioritize `registry.go` for real behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/cni/registry.go`
- **Purpose**: Windows-only persistence layer for CNI namespace-to-container/UVM identity mapping in registry-backed state.
- **Important symbols/configuration**:
  - Build constraint: `//go:build windows`.
  - Constants: `cniRoot = "cni"`, `cniKey = "cfg"` (registry namespace/key selection).
  - `PersistedNamespaceConfig`:
    - Internal state: `namespaceID` (lookup key), `stored` (in-memory flag for create vs update/remove behavior).
    - Persisted payload fields: `ContainerID string`, `HostUniqueID guid.GUID`.
  - Constructors/loaders:
    - `NewPersistedNamespaceConfig(...)` creates unstored in-memory config.
    - `LoadPersistedNamespaceConfig(namespaceID)` loads from registry; marks `stored=true`; returns `regstate.NotFoundError` when absent.
  - Mutators:
    - `Store()` validates required values, then `Create` (first write) or `Set` (update) based on `stored`.
    - `Remove()` deletes registry entry; not-found is treated as success.
- **Dependencies**:
  - `github.com/Microsoft/hcsshim/internal/regstate` for open/get/create/set/remove and not-found classification.
  - `github.com/Microsoft/go-winio/pkg/guid` for GUID identity handling.
  - `errors` for validation errors.
- **Integration role**: Provides durable state bridging runtime CNI namespace identity to container/UVM identifiers, likely used across restarts/crash recovery on Windows hosts.
- **Risks**:
  - No synchronization in this type; concurrent callers may race on `stored` and registry operations.
  - Correctness depends on `regstate` behavior/atomicity and how it encodes struct fields.
  - Validation relies on zero-GUID check and non-empty strings only (no stronger format checks).
  - Minor typo in error text (`'empy'`) can reduce diagnostics quality.
- **Study notes**:
  - Confirm `regstate.Open(cniRoot, false)` semantics (scope, permissions, transaction guarantees).
  - Verify serialization: only exported fields should persist, which appears intentional (`namespaceID`, `stored` remain in-memory control state).
  - Track where `namespaceID` values originate to assess key stability and cleanup guarantees.

