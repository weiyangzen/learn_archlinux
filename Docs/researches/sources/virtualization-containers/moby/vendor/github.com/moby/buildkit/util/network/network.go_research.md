# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/network.go

Source group: `group-033673-faa79430666c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/host.go`

**Purpose**
- Implements a non-Windows network `Provider` that places executor processes in the **host network namespace**.

**Important symbols / configuration**
- Build constraint: `//go:build !windows` (excluded on Windows).
- `NewHostProvider() Provider`: constructor.
- `type host` implementing `Provider`:
  - `New(context.Context, hostname string) (Namespace, error)` returns `&hostNS{}`.
  - `Close() error` is a no-op.
- `type hostNS` implementing `Namespace`:
  - `Set(*specs.Spec) error` calls `oci.WithHostNamespace(specs.NetworkNamespace)` to mutate OCI spec.
  - `Close() error` no-op.
  - `Sample() (*NetworkSample, error)` returns `nil, nil` (no metrics).

**Dependencies**
- `github.com/containerd/containerd/v2/pkg/oci` for OCI spec mutator.
- `github.com/opencontainers/runtime-spec/specs-go` for `Spec` and `NetworkNamespace`.
- BuildKit resource type alias for network sampling type.

**Integration role**
- Concrete strategy behind `network.Provider` for “host networking” mode in BuildKit executor setup.
- `Set()` is the key hook that injects namespace behavior into runtime spec generation.

**Risks / caveats**
- `Sample()` silently returns no data; callers must handle absent network metrics.
- `hostname` and `context` are currently unused; future assumptions about either would require code changes.
- Host network mode can reduce isolation by design (security/port-collision implications depend on caller policy).

**Study notes**
- Compare with other providers (bridge/CNI if present elsewhere) to see how non-host network setup differs.
- Trace where provider selection occurs to map which build modes choose `host` vs alternatives.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/network.go`

**Purpose**
- Defines the package-level abstractions for network handling in executor workers.

**Important symbols / configuration**
- `type Provider interface`:
  - `New(ctx, hostname) (Namespace, error)`
  - `io.Closer`
- `type Namespace interface`:
  - `Set(*specs.Spec) error` to apply namespace config to OCI spec.
  - `Sample() (*NetworkSample, error)` for resource observation.
  - `io.Closer`

**Dependencies**
- Standard `context`, `io`.
- OCI runtime spec type.
- BuildKit executor resource sampling type.

**Integration role**
- Contract layer used by concrete implementations (`host`, `none`, likely others).
- Enables pluggable network behavior while keeping executor code provider-agnostic.

**Risks / caveats**
- Interface permits no-op implementations (as seen in `none`), so consumers must not assume `Set` or `Sample` has effect.
- Lifecycle semantics rely on callers consistently invoking `Close()`.

**Study notes**
- Find call sites of `Provider.New` and `Namespace.Set` to confirm error-handling and cleanup discipline.
- Check whether `Sample()` is optional in practice or expected by monitoring paths.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/none.go`

**Purpose**
- Implements a “no explicit network namespace mutation” provider.

**Important symbols / configuration**
- `NewNoneProvider() Provider`: constructor.
- `type none` implementing `Provider`:
  - `New(...)` returns `&noneNS{}`.
  - `Close()` no-op.
- `type noneNS` implementing `Namespace`:
  - `Set(*specs.Spec) error` returns `nil` without changing spec.
  - `Close()` no-op.
  - `Sample()` returns `nil, nil`.

**Dependencies**
- OCI spec type (only for method signature).
- BuildKit network sample type alias.
- `context` imported but unused input in behavior.

**Integration role**
- Baseline/null strategy for cases where network config should be left untouched by this layer.
- Useful as a default/fallback provider implementing the same lifecycle contract.

**Risks / caveats**
- Behavior is intentionally silent; easy to misread as “network disabled” when it really means “no spec changes here.”
- No sampling data, same observability gap as `host`.
- `hostname` ignored.

**Study notes**
- Validate upstream provider-selection logic to understand semantic meaning of “none” in actual executor behavior.
- Confirm whether downstream runtime defaults then decide network isolation when `Set` is a no-op.

