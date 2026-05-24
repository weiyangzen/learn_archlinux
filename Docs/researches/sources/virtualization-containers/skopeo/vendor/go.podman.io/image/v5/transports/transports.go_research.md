# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/transports.go

Source group: `group-037540-b097e6cc7397`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/stub.go`

**Purpose**
- Provides a placeholder `types.ImageTransport` implementation for transports compiled out of the build.
- Keeps transport names visible/addressable while making all actual reference parsing fail with a clear unsupported-build error.

**Important symbols / behavior**
- `type stubTransport string`: lightweight transport identified only by name.
- `NewStubTransport(name string) types.ImageTransport`: constructor returning the stub as interface.
- `(s stubTransport) Name() string`: returns the transport key used in registry and image names.
- `(s stubTransport) ParseReference(...)`: always returns error: `The transport "<name>:" is not supported in this build`.
- `(s stubTransport) ValidatePolicyConfigurationScope(scope string) error`: always `nil` to tolerate policy entries for stubbed transports.

**Dependencies**
- `fmt` for formatted error text.
- `go.podman.io/image/v5/types` for `ImageTransport` and `ImageReference` interfaces.

**Integration role**
- Supports partial-feature builds without breaking policy loading or transport registry semantics.
- Allows higher layers to keep handling transport-prefixed names uniformly, failing only when resolution/parsing is attempted.

**Risks**
- Policy scope validation is intentionally permissive; misconfigured scopes won’t be caught here and may confuse operators.
- Failure is deferred to `ParseReference`, so unsupported transport issues surface at runtime call sites.

**Study notes**
- Compare with real transport implementations to see expected `ParseReference` and scope validation strictness.
- Check where stubs are registered in build-tag-specific files to understand feature gating.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/transports.go`

**Purpose**
- Implements global transport registry and transport utility helpers for image name handling and UI-facing transport listing.

**Important symbols / behavior**
- `knownTransports` with `map[string]types.ImageTransport` + `sync.Mutex`: central mutable registry.
- `Get`, `Remove`, `Add` methods: synchronized map access.
- `Add` panics on duplicate `t.Name()` to enforce unique transport identifiers.
- Package-global `kt` initialized in `init()`; public wrappers: `Get`, `Delete`, `Register`.
- `ImageName(ref types.ImageReference) string`: canonical-ish `<transport>:<within-transport-ref>` formatter.
- `deprecatedTransports = set.NewWithValues("atomic", "ostree")`.
- `ListNames()`: returns sorted, non-deprecated registered names.

**Dependencies**
- Standard: `fmt`, `sort`, `sync`.
- Internal: `go.podman.io/image/v5/internal/set`.
- External interface contracts: `go.podman.io/image/v5/types`.

**Integration role**
- Shared infrastructure used by concrete transport packages at init/registration time.
- Provides discoverability (`ListNames`) for CLI/UI help flows while preserving backward compatibility for deprecated transports.
- Bridges generic `ImageReference` objects to user-displayable names via `ImageName`.

**Risks**
- Global mutable state can create test coupling/order sensitivity if not reset carefully.
- Duplicate registration causes panic (hard failure), so import/init ordering bugs can crash startup.
- Simple mutex (not RWMutex) is correct but may become contention point in very hot registry access paths.
- `Delete` allows runtime deregistration; misuse could create surprising behavior if called outside controlled contexts.

**Study notes**
- Trace call sites of `Register` and `Delete` to confirm lifecycle expectations (mostly init-time vs runtime mutation).
- Inspect parser entrypoints that consume `ImageName` output to validate round-trip assumptions in practice.
- Review deprecated transport handling in user-facing commands to confirm hidden-but-usable behavior is intentional end-to-end.

