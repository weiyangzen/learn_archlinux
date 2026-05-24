# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/cni/registry.go

Source group: `group-032905-6623157a75f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/cni/doc.go`

- **Purpose**
  - Placeholder package doc file for `internal/cni`; currently contains only `package cni` with no package comment.
- **Important symbols/config**
  - No symbols, constants, or behavior.
- **Dependencies**
  - None.
- **Integration role**
  - Likely exists for package-level documentation/convention in upstream `hcsshim`; functionally inert.
- **Risks**
  - No runtime risk.
  - Documentation gap: no package comment explaining scope/boundaries of this internal CNI persistence layer.
- **Study notes**
  - Treat as structural metadata only; all functional behavior is in sibling files (e.g., `registry.go`).

---

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/cni/registry.go`

- **Purpose**
  - Windows-only persistence layer for mapping a CNI namespace ID to container/UVM identity in registry-backed state (`regstate`).
  - Encapsulates load/store/remove lifecycle via `PersistedNamespaceConfig`.
- **Important symbols/configuration**
  - Build tag: `//go:build windows` (excluded on non-Windows builds).
  - Registry path constants:
    - `cniRoot = "cni"`
    - `cniKey = "cfg"`
  - `PersistedNamespaceConfig`:
    - Internal fields: `namespaceID` (key identity), `stored` (whether object is believed persisted).
    - Persisted payload fields: `ContainerID string`, `HostUniqueID guid.GUID`.
  - Constructors/operations:
    - `NewPersistedNamespaceConfig(...)` creates in-memory object (`stored=false`).
    - `LoadPersistedNamespaceConfig(namespaceID)` opens root, reads existing entry, returns with `stored=true`.
    - `Store()` validates required fields, then `Create` vs `Set` based on `stored` flag.
    - `Remove()` best-effort delete; `NotFound` treated as success and flips `stored=false`.
- **Dependencies**
  - `github.com/Microsoft/go-winio/pkg/guid` for GUID type/zero-value validation.
  - `github.com/Microsoft/hcsshim/internal/regstate` for registry abstraction (`Open/Get/Set/Create/Remove`, `NotFound` helpers).
  - Standard `errors`.
- **Integration role**
  - Acts as a small state bridge between CNI/network namespace orchestration and persistent host state recovery.
  - Enables restart/reconciliation flows: callers can reload namespace linkage after process/service restarts.
- **Risks / edge cases**
  - **State flag correctness risk**: `stored` is in-memory truth; if stale, `Store()` may call `Set` when key does not exist (or `Create` when it does), depending on `regstate` semantics.
  - **Validation typo/message quality**: error string `"empy"` typo; low impact but noisy for diagnostics.
  - **Unexported key identity**: `namespaceID` unexported, so callers cannot mutate directly (good), but object correctness depends on constructor/load usage.
  - **Concurrency assumptions**: no locking in this type; concurrent Store/Remove on same namespace relies entirely on registry backend behavior.
  - **Windows-only behavior**: cross-platform consumers need build-conditional call paths.
- **Study notes**
  - Verify `regstate.Create`/`Set` exact overwrite semantics to assess stale-`stored` failure modes.
  - Trace call sites that construct/load `PersistedNamespaceConfig` to confirm lifecycle discipline (create once, load on restart, remove on teardown).
  - Confirm whether `namespaceID` uniqueness aligns with CNI namespace scope across container runtimes.

