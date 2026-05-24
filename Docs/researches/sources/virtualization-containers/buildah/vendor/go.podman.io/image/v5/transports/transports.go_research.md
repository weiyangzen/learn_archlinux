# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/transports.go

Source group: `group-028003-e0f48cfde388`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/stub.go`

**Purpose**
- Provides a placeholder `types.ImageTransport` implementation (`stubTransport`) for transport names that exist logically but are disabled in the current build.
- Preserves transport-name visibility while hard-failing actual reference parsing.

**Important symbols / configuration**
- `type stubTransport string`: transport identity is encoded directly as a string name.
- `NewStubTransport(name string) types.ImageTransport`: factory for registering stubs.
- `Name() string`: returns the declared transport name.
- `ParseReference(...)`: always returns error: `The transport "<name>:" is not supported in this build`.
- `ValidatePolicyConfigurationScope(scope string) error`: always `nil` by design.

**Dependencies**
- `fmt` for error formatting.
- `go.podman.io/image/v5/types` for `ImageTransport`/`ImageReference` interfaces.

**Integration role**
- Lets higher-level code keep a consistent transport registry/API surface even when some transports are compiled out.
- Policy validation remains permissive so signature policy files referencing stubbed transports do not immediately break tooling.

**Risks / edge cases**
- Deferred failure: scope validation accepts everything, so policy mistakes for stubbed transports are not surfaced early.
- User confusion possible: transport appears present by name but is unusable at parse time.
- Error string stability may matter if callers match on text.

**Study notes**
- Compare behavior with unknown transport handling in policy unmarshalling (comment references `policyTransportScopesWithTransport.UnmarshalJSON`).
- Check where `NewStubTransport` is registered to understand build-tag feature gating patterns.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/transports.go`

**Purpose**
- Central registry for image transports, with registration, lookup, deletion, listing, and canonical image-name formatting.

**Important symbols / configuration**
- `knownTransports`:
  - `transports map[string]types.ImageTransport`
  - `mu sync.Mutex` for serialized access.
- Global singleton `kt` initialized in `init()`.
- API:
  - `Get(name)`, `Delete(name)`, `Register(t)` (thin wrappers over `kt`).
  - `ImageName(ref)` => `<transport>:<string-within-transport>` canonical display/round-trip form.
  - `ListNames()` returns sorted non-deprecated names.
- `deprecatedTransports = set.NewWithValues("atomic", "ostree")`: hidden from listing but still usable if registered.

**Dependencies**
- Stdlib: `fmt`, `sort`, `sync`.
- Internal: `go.podman.io/image/v5/internal/set` for deprecated-name set.
- Public types: `go.podman.io/image/v5/types`.

**Integration role**
- Acts as global transport discovery point used by parsing/UI/CLI layers.
- Enforces name uniqueness at registration (`panic` on duplicates), preventing ambiguous transport resolution.
- `ImageName` is the canonical outward-facing image reference formatter.

**Risks / edge cases**
- `Register` panics on duplicate names: bad plugin/init ordering can crash process.
- Coarse mutex is simple but can become contention point if used heavily in hot paths.
- Global mutable registry (`Delete`) can affect behavior across tests/components if lifecycle is not isolated.
- `ListNames` excludes deprecated transports, so UIs may hide still-functional transport backends.

**Study notes**
- Audit package init order across transport implementations; duplicates or missing registration are critical.
- Review call sites of `Delete` (often test cleanup) to ensure no production-time dynamic deregistration hazards.
- Verify round-trip assumptions around `ImageName` with transport-specific `StringWithinTransport()` normalization.

