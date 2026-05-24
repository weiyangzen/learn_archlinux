# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/validate.go

Source group: `group-028941-411005b7d293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/lastcap.go`

**Purpose**
- Thin compatibility wrapper around `github.com/moby/sys/capability.LastCap()`.
- Preserves older call site API in runtime-tools while signaling deprecation.

**Important symbols / behavior**
- `func LastCap() capability.Cap`
  - Calls `capability.LastCap()`.
  - On error, returns `-1` (sentinel invalid cap value).
  - Otherwise returns detected last kernel capability number.

**Dependencies**
- `github.com/moby/sys/capability` for capability type and host capability query.

**Integration role**
- Used by validation or capability-related logic that needs the host’s maximum capability index.
- Since this is vendored, it helps old code compile against newer moby/sys APIs without immediate refactor.

**Risks / caveats**
- Error is silently collapsed to `-1`; caller must treat negative result as failure, or risk subtle logic bugs.
- Deprecated wrapper can drift from upstream expectations if callers ignore migration note.

**Study notes**
- Prefer direct use of `capability.LastCap()` in new code to keep error handling explicit.
- Track whether any callers still depend on sentinel `-1` semantics before cleanup.

---

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/validate/capabilities/validate.go`

**Purpose**
- Provides capability name validation with optional host-specific support checking.

**Important symbols / configuration**
- `CapValid(c string, hostSpecific bool) error`
  - Enforces `CAP_` prefix.
  - Verifies capability exists in `knownCaps()`.
  - If `hostSpecific=true`, also verifies presence in `supportedCaps()`.
- `capSet(list []capability.Cap) map[string]struct{}`
  - Normalizes capabilities into uppercase `CAP_*` map for O(1) membership checks.
- Cached maps via `sync.OnceValue`:
  - `knownCaps`: from `capability.ListKnown()` (compile/library-known capabilities).
  - `supportedCaps`: from `capability.ListSupported()` (host/runtime-supported capabilities).

**Dependencies**
- Stdlib: `fmt`, `strings`, `sync`.
- External: `github.com/moby/sys/capability`.

**Integration role**
- Central validator for OCI/runtime capability strings in runtime-tools validation paths.
- Separates schema-level validity (`known`) from environment-level validity (`supported`), enabling portable vs host-aware checks.

**Risks / caveats**
- `supportedCaps` ignores error from `ListSupported()` (`list, _ := ...`), potentially turning host-detection failures into false “not supported” results.
- Capability normalization assumes `capability.Cap.String()` naming maps cleanly to expected OCI `CAP_*` tokens.
- Cached values are process-lifetime snapshots; host capability changes after init are not re-read.

**Study notes**
- Good pattern: map-backed validation + one-time cache for low overhead.
- If improving robustness, propagate or log `ListSupported()` errors separately from unsupported-capability decisions.
- Distinction between `known` and `supported` is key when validating configs meant for cross-host portability.

