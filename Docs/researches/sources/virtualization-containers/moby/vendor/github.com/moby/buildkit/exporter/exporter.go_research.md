# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/exporter.go

Source group: `group-033564-a1de4d938e15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/exporter.go`

### Purpose
Defines the core exporter interfaces/types for BuildKit output handling. It separates:
- export-time artifact creation (`Export`)
- optional post-export completion (`FinalizeFunc`, e.g., network push)

This file is an abstraction layer; concrete exporters implement behavior elsewhere.

### Important symbols and configuration
- `type Source = result.Result[cache.ImmutableRef]`
- `type Attestation = result.Attestation[cache.ImmutableRef]`  
  Generic aliases binding solver results/attestations to immutable cache refs.

- `type Exporter interface { Resolve(context.Context, int, map[string]string) ... }`  
  Factory-like resolver for per-request exporter instances.

- `type ExporterInstance interface`
  - Identity/introspection: `ID()`, `Name()`, `Type()`, `Attrs()`, `Config()`
  - Main operation:  
    `Export(ctx, src, buildInfo) (response, finalize, ref, err)`

- `type FinalizeFunc func(context.Context) error`  
  Explicitly documented as optional, completion-only, and concurrency-safe.

- `type ExportBuildInfo`  
  Carries build/export metadata:
  - `Ref`
  - `InlineCache` (`exptypes.InlineCache`)
  - `SessionID`
  - `CompatibilityVersion`

- `type DescriptorReference interface`
  - `Descriptor() ocispecs.Descriptor`
  - `Release() error`  
  Suggests lifecycle-managed descriptor handles.

- `type Config struct { compression compression.Config }`
  - Field intentionally private to avoid nil/invalid external initialization.
  - Constructors:
    - `NewConfig()` defaults to `compression.Default`
    - `NewConfigWithCompression(comp)`
  - Accessor: `Compression()`

### Dependencies
- `context`
- BuildKit internals:
  - `cache` (`ImmutableRef`)
  - `solver/result` (generic `Result`, `Attestation`)
  - `exporter/containerimage/exptypes` (`InlineCache`)
  - `util/compression` (`Config`, defaults)
- OCI image spec:
  - `ocispecs.Descriptor`

### Integration role
Acts as the contract between BuildKit solver/output pipeline and specific export backends (image, local, tar, cache, etc.). The `Export` + `FinalizeFunc` split enables orchestration where sequential artifact generation can be followed by parallelizable completion steps.

### Risks / edge considerations
- Callers may skip `FinalizeFunc` (allowed), yielding intentionally incomplete exports.
- Concurrency safety requirement for `FinalizeFunc` is contractual; implementers must honor it.
- `Attrs() map[string]string` returns a mutable map; unclear ownership/copy semantics could cause accidental mutation races if not handled by implementations/callers.
- `DescriptorReference.Release()` implies resource management; leaked refs are possible if callers forget release paths.

### Study notes
- This file is purely API surface + light config defaults; no export logic here.
- Key architectural signal: exporter completion is decoupled from export artifact creation for scheduling/performance reasons.
- Compression policy is centralized via `Config` constructors to enforce a sane default (`compression.Default`).

