# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/version/version.go

Source group: `group-033710-859e4bf429e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/version/ua.go`

### Purpose
Builds the BuildKit `User-Agent` string and allows other components to append product/version tokens dynamically.

### Important symbols / configuration
- `UserAgent() string`
  - Starts from `defaultVersion`.
  - Normalizes `Version` to major.minor form:
    - Release pattern: `vX.Y.Z` -> `vX.Y`
    - Dev-like pattern: `vX.Y...` -> `vX.Y-dev`
  - Base token format: `buildkit/<normalized-version>`.
  - Appends registered product callbacks as ` <name>/<version>`.
- `SetUserAgentProduct(name string, cb func() string)`
  - Registers callback in `uapCbs` map; callback runs every `UserAgent()` call.
- Lazy regex init via `sync.Once`:
  - `reRelease`: `^(v[0-9]+\.[0-9]+)\.[0-9]+$`
  - `reDev`: `^(v[0-9]+\.[0-9]+)\.[0-9]+`

### Dependencies
- Stdlib only: `fmt`, `regexp`, `strings`, `sync`.
- Depends on package-level `Version` and `defaultVersion` from `version.go`.

### Integration role
This is the outward version identity surface for HTTP/gRPC-style traffic where BuildKit includes its client/server fingerprint and optionally ecosystem component versions.

### Risks
- `uapCbs` is a package-global map with no mutex; concurrent registration/read can race.
- Map iteration order is random in Go, so appended product order is non-deterministic.
- Expensive callbacks can add latency since they execute on every `UserAgent()` call.

### Study notes
- The normalization intentionally limits UA granularity to major.minor (plus optional `-dev`) rather than full patch/build metadata.
- Callback design enables extension without import cycles or hard-coded product dependencies.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/version/version.go`

### Purpose
Defines canonical BuildKit version metadata variables and defaults, with intended linker-time override points.

### Important symbols / configuration
- `const defaultVersion = "v0.0.0+unknown"`
- `var Package = "github.com/moby/buildkit"` (link-time override target)
- `var Version = defaultVersion` (full version string; link-time override target)
- `var Revision = ""` (VCS revision; link-time override target)

### Dependencies
- No imports; pure metadata holder.

### Integration role
Central source of truth for build identity used by other package code (notably `ua.go`) to present version/revision/package info at runtime.

### Risks
- If linker flags are missing, runtime metadata remains placeholder (`v0.0.0+unknown`, empty revision), reducing diagnosability and traceability.
- Consumers may assume semantic version shape; default/placeholder may not satisfy strict parsers.

### Study notes
- This file is designed for reproducible injection from build tooling (`-ldflags -X ...`) rather than runtime discovery.
- `Version` format directly affects UA normalization behavior in `ua.go`.

