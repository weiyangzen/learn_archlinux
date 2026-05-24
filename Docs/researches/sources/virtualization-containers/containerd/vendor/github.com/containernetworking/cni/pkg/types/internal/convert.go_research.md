# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/internal/convert.go

Source group: `group-028809-0d29b60fad5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/internal/convert.go`

- **Purpose:** Central registry and dispatcher for converting `types.Result` objects between CNI spec versions.
- **Key symbols:**
  - `ConvertFn`: function contract `func(from types.Result, toVersion string) (types.Result, error)`.
  - `converter`: binds one `fromVersion` to many `toVersions` plus `convertFn`.
  - `converters` (package-global `[]*converter`): in-memory registry.
  - `findConverter(fromVersion, toVersion)`: linear lookup.
  - `Convert(from, toVersion)`: public conversion entrypoint; defaults empty `toVersion` to `"0.1.0"`, fast-path when versions match.
  - `RegisterConverter(...)`: registers mappings; panics on duplicates.
- **Dependencies/configuration:** Depends only on `fmt` and `github.com/containernetworking/cni/pkg/types`; behavior is configured entirely by runtime registrations.
- **Integration role:** Acts as shared internal plumbing so version-specific result packages can register conversion handlers and expose one uniform conversion API.
- **Risks/constraints:**
  - Global mutable registry has no locking; concurrent registration/use could race.
  - Duplicate registration is a `panic` (startup safety, but harsh failure mode).
  - Lookup is O(n) over registered converters.
  - If no mapping exists, returns explicit error (`no converter ...`).
- **Study notes:** Understand this file together with where `RegisterConverter` is called (typically init-time in versioned result packages) to map actual supported upgrade/downgrade paths.

## `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/internal/create.go`

- **Purpose:** Registry and factory dispatcher for constructing version-specific `types.Result` from raw JSON bytes.
- **Key symbols:**
  - `ResultFactoryFunc`: function contract `func([]byte) (types.Result, error)`.
  - `creator`: groups supported `versions` and one `createFn`.
  - `creators` (package-global `[]*creator`): in-memory factory registry.
  - `findCreator(version)`: linear version lookup.
  - `Create(version, bytes)`: public constructor; errors if version unsupported.
  - `RegisterCreator(versions, createFn)`: registers factory; panics on duplicate version ownership.
- **Dependencies/configuration:** Depends on `fmt` and `types`; supported versions are entirely determined by registrations.
- **Integration role:** Provides a single internal creation API so callers do not need direct knowledge of each version’s concrete result type/parser.
- **Risks/constraints:**
  - Same global-state/no-locking caveat as converter registry.
  - Duplicate registration panics.
  - O(n) lookup across registered creators.
  - Unsupported version returns deterministic error (`unsupported CNI result version ...`).
- **Study notes:** Pair with conversion flow: typical lifecycle is `Create(version, json)` then optional `Convert(result, targetVersion)`; both rely on complete init-time registration coverage.

