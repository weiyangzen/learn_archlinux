# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/internal/convert.go

Source group: `group-033254-ed677e3ee119`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/internal/convert.go`

**Purpose**
- Implements runtime conversion routing between CNI `types.Result` spec versions.
- Provides a registry of converter functions keyed by `(fromVersion, toVersion)`.

**Important symbols / behavior**
- `type ConvertFn func(from types.Result, toVersion string) (types.Result, error)`: conversion contract.
- `type converter { fromVersion, toVersions, convertFn }`: registry entry.
- `var converters []*converter`: global in-memory registry.
- `findConverter(fromVersion, toVersion string)`: linear lookup across registered converters.
- `Convert(from types.Result, toVersion string)`:
  - Normalizes empty `toVersion` to `"0.1.0"`.
  - Fast-path: returns `from` unchanged when versions match.
  - Otherwise dispatches via `findConverter`; errors if missing route.
- `RegisterConverter(...)`:
  - Enforces uniqueness of each `(fromVersion, toVersion)` pair.
  - Panics on duplicate registration.

**Dependencies**
- Standard library: `fmt` for errors/panic messages.
- CNI API: `github.com/containernetworking/cni/pkg/types` (`types.Result`, `Version()`).

**Integration role**
- Core internal glue for cross-version interoperability in vendored CNI types handling.
- Other CNI version packages are expected to register converters during init-time.

**Risks / caveats**
- Global mutable registry (`converters`) is unsynchronized; concurrent mutation is unsafe.
- Registration failures use `panic`, so bad duplicate registration can crash process init.
- Lookup is O(n) over registered converters; fine for small registries, not optimized.

**Study notes**
- Track where `RegisterConverter` is called to map supported version graph.
- Verify assumption that registration occurs before concurrent use (typically package init).
- Note default target version fallback (`"" -> 0.1.0`) when debugging legacy behavior.

---

### `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/internal/create.go`

**Purpose**
- Implements factory routing to parse/create `types.Result` objects from JSON bytes by CNI result version.

**Important symbols / behavior**
- `type ResultFactoryFunc func([]byte) (types.Result, error)`: parse/create contract.
- `type creator { versions, createFn }`: registry entry for one factory serving multiple versions.
- `var creators []*creator`: global in-memory creator registry.
- `findCreator(version string)`: linear scan for first creator supporting version.
- `Create(version string, bytes []byte)`:
  - Dispatches to registered factory.
  - Returns `unsupported CNI result version` error if no match.
- `RegisterCreator(versions []string, createFn ResultFactoryFunc)`:
  - Rejects duplicate version ownership.
  - Panics if any version already registered.

**Dependencies**
- Standard library: `fmt`.
- CNI API: `github.com/containernetworking/cni/pkg/types`.

**Integration role**
- Entry point for version-aware deserialization of CNI result JSON.
- Works with converter layer: parse into concrete versioned result first, then optionally convert.

**Risks / caveats**
- Same global-state/thread-safety concerns as converter registry.
- Panic-based duplicate protection can fail hard at startup.
- Linear lookup and first-match semantics rely on strict uniqueness to avoid ambiguity.

**Study notes**
- Identify all `RegisterCreator` call sites to enumerate supported JSON schema versions.
- Check init order and vendored package composition when diagnosing “unsupported version” errors.
- Pair with `convert.go` in flow tracing: `Create` (deserialize) -> `Convert` (version normalization).

