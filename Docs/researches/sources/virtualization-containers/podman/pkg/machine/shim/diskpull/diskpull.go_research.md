# Research: sources/virtualization-containers/podman/pkg/machine/shim/diskpull/diskpull.go

Source group: `group-034755-3cb44ada60c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/machine/shim/diskpull/diskpull.go`

### Purpose
`GetDisk(...)` is a small strategy/dispatch function that chooses how to obtain a VM disk image based on `userInputPath`, then executes the selected puller via `mydisk.Get()`.

### Important symbols and configuration
- `GetDisk(userInputPath string, dirs *define.MachineDirs, imagePath *define.VMFile, vmType define.VMType, name string, skipTlsVerify types.OptionalBool) error`
  - Central entry point.
- `ocipull.Disker`
  - Interface-like abstraction used as common execution target (`Get()`), regardless of source type.
- Decision rules:
  - `userInputPath == ""` or prefix `docker://`:
    - OCI artifact pull path via `ocipull.NewOCIArtifactPull(...)`.
  - Prefix `http`:
    - URL-based pull via `stdpull.NewDiskFromURL(...)`.
  - Otherwise:
    - Local/standard path via `stdpull.NewStdDiskPull(...)`.
- TLS behavior:
  - `skipTlsVerify` is only passed into OCI pull constructor in this file.

### Dependencies
- Internal Podman machine packages:
  - `define` (machine dirs, VM file, VM type)
  - `ocipull` (OCI artifact disk pulling)
  - `stdpull` (URL/local disk pulling)
- External:
  - `go.podman.io/image/v5/types` for `OptionalBool`
  - `context` (uses `context.Background()`)
  - `strings` for prefix checks

### Integration role
Acts as a shim-layer entry that normalizes three disk acquisition modes into one call path:
1. OCI registry artifact pull,
2. HTTP(S) download,
3. local/standard disk source.
This keeps caller logic simple and source-agnostic.

### Risks / edge cases
- URL detection is broad: `strings.HasPrefix(userInputPath, "http")` matches both `http://` and `https://`, but also any string starting with `http` (potential false positives).
- `context.Background()` is hardcoded; no cancellation/deadline propagation from caller.
- TODO notes potential data-placement concern: URL pull currently uses `dirs.DataDir` rather than a temp dir.
- TLS skip setting appears unused for non-OCI pulls in this file (may or may not be intentional based on downstream APIs).

### Study notes
- Follow up in:
  - `ocipull.NewOCIArtifactPull` for auth, transport, and TLS semantics.
  - `stdpull.NewDiskFromURL` for download validation, checksum, temp-file handling, and final move logic.
  - `ocipull.Disker` definition to confirm contract guarantees around `Get()`.

