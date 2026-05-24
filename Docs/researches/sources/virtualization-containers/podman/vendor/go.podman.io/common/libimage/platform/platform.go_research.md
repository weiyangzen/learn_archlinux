# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/platform/platform.go

Source group: `group-035601-a310f0e8dada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/platform/platform.go`

### Purpose
Utility helpers for platform string handling in Podman’s vendored `libimage` path:
- Normalize OS/arch/variant values to OCI/containerd conventions.
- Convert platform triples to canonical string form (`os/arch[/variant]`).

### Important symbols / behavior
- `Normalize(rawOS, rawArch, rawVariant) (os, arch, variant string)`
  - Builds `v1.Platform`, calls `platforms.Normalize`.
  - Preserves a non-empty input variant if normalization drops it.
  - Round-trips through `ToString(...)` + `platforms.Parse(...)` to enforce parseable canonical values.
  - Only rewrites fields that were explicitly provided (except variant may be filled from normalized output even when input variant is empty).
  - On parse failure, returns original raw inputs and logs debug.
- `ToString(os, arch, variant string) string`
  - Defaults empty `os`/`arch` to `runtime.GOOS`/`runtime.GOARCH`.
  - Emits `os/arch` or `os/arch/variant`.

### Dependencies
- `github.com/containerd/platforms` (normalization + parsing)
- OCI platform struct: `github.com/opencontainers/image-spec/specs-go/v1`
- Logging: `github.com/sirupsen/logrus`
- Go stdlib: `fmt`, `runtime`

### Integration role
Acts as a normalization boundary before image/platform matching or selection logic elsewhere in libimage/Podman. Ensures platform inputs are consistent with containerd/OCI expectations.

### Risks / edge cases
- `ToString` host-defaulting can be surprising if caller intended “unspecified” rather than local runtime.
- Parse failure is soft (debug log + fallback), which may hide bad platform input at higher layers.
- Variant logic is intentionally conservative; unusual variants may survive normalization.

### Study notes
- Key subtlety: field-by-field rewrite policy avoids mutating omitted inputs, except variant backfill behavior.
- The parse round-trip is the main canonicalization check, not `Normalize` alone.

