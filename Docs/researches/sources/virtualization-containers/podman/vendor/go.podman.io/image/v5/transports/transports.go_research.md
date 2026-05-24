# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/transports.go

Source group: `group-035732-fd3412f02242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/stub.go`

**Purpose**
- Provides a fallback `types.ImageTransport` implementation (`stubTransport`) for transport names that should exist but are unsupported in the current build.
- Preserves transport-name visibility while making actual reference parsing fail explicitly.

**Important symbols / behavior**
- `type stubTransport string`: lightweight transport keyed only by name.
- `NewStubTransport(name string) types.ImageTransport`: constructor returning the stub as interface.
- `(s stubTransport) Name() string`: transport identity.
- `(s stubTransport) ParseReference(reference string)`: always errors with: `The transport "<name>:" is not supported in this build`.
- `(s stubTransport) ValidatePolicyConfigurationScope(scope string) error`: always returns `nil` to avoid policy parsing breakage.

**Dependencies**
- `fmt` for deterministic error formatting.
- `go.podman.io/image/v5/types` for `ImageTransport` / `ImageReference` interfaces.

**Integration role**
- Lets code register/use a transport name even when transport support is compiled out.
- Keeps signature policy configs loadable when they mention these transports (explicitly documented in comments).

**Risks / edge cases**
- Scope validation is intentionally permissive; invalid scopes are accepted and may cause user confusion later rather than early failure.
- Runtime failures shift to `ParseReference`, so unsupported-transport errors may appear later in flow.

**Study notes**
- This is a compatibility/stability shim: prioritize config/policy continuity over strict validation.
- Error string format likely user-facing and may be relied upon in tests/log handling.


### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/transports.go`

**Purpose**
- Central registry for image transports (`types.ImageTransport`) with registration, lookup, deletion, canonical naming, and user-facing listing.

**Important symbols / behavior**
- `knownTransports`:
  - `transports map[string]types.ImageTransport`
  - `mu sync.Mutex`
- Methods:
  - `Get(k string) types.ImageTransport`
  - `Remove(k string)`
  - `Add(t types.ImageTransport)`; panics on duplicate name.
- Package globals/APIs:
  - `var kt *knownTransports` initialized in `init()`.
  - `Get`, `Delete`, `Register` wrapper functions around `kt`.
- Naming utility:
  - `ImageName(ref)` => `<transport-name>:<string-within-transport>`.
- Visibility filtering:
  - `deprecatedTransports = set.NewWithValues("atomic", "ostree")`
  - `ListNames()` excludes deprecated names, sorts lexicographically.

**Dependencies**
- Standard libs: `fmt`, `sort`, `sync`.
- Internal package: `go.podman.io/image/v5/internal/set`.
- Public interfaces: `go.podman.io/image/v5/types`.

**Integration role**
- Acts as shared process-wide transport registry used by higher-level parse/dispatch paths.
- `ImageName` provides canonical UI/API-friendly serialization independent of original input form.
- `ListNames` drives discoverability/help UX while still allowing deprecated transport usage.

**Risks / edge cases**
- Duplicate registration causes `panic` (hard failure), so init ordering/plugin behavior must avoid collisions.
- Uses `sync.Mutex` (not `RWMutex`); high read concurrency could serialize access.
- `Delete` allows removing transports at runtime; consumers assuming stable registry may fail if mutation is unexpected.
- Deprecation list is hardcoded; drift risk if transport lifecycle changes elsewhere.

**Study notes**
- Registry design is simple and global; important for understanding transport extensibility and initialization side effects.
- Distinction between “usable” and “listed” transports (deprecated filtering) is intentional and can affect CLI/UI behavior.

