# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/create/create.go

Source group: `group-028808-05ac9a6c5027`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/types/create/create.go`

### Purpose
Factory helpers for constructing CNI `types.Result` objects from JSON, with version detection and fallback behavior. This file is a thin wrapper over internal conversion logic.

### Important symbols / configuration
- `DecodeVersion(jsonBytes []byte) (string, error)`
  - Unmarshals `{ "cniVersion": ... }`.
  - If missing/empty, defaults to `"0.1.0"`.
  - Returns wrapped decode error on invalid JSON.
- `Create(version string, bytes []byte) (types.Result, error)`
  - Delegates directly to `convert.Create(version, bytes)`.
- `CreateFromBytes(bytes []byte) (types.Result, error)`
  - Calls `DecodeVersion`, then `convert.Create(...)`.

### Dependencies
- Direct:
  - `encoding/json`, `fmt`
  - `github.com/containernetworking/cni/pkg/types`
  - `github.com/containernetworking/cni/pkg/types/internal` (aliased `convert`)
- Side-effect imports (blank `_`):
  - `pkg/types/020`
  - `pkg/types/040`
  - `pkg/types/100`
- Likely role of side-effect imports: register version-specific result types so `convert.Create` can instantiate/convert by version.

### Integration role
- Entry point for callers that have raw CNI config/result JSON and need a typed CNI `Result`.
- Keeps callers decoupled from version-specific packages and registration details.
- Encapsulates legacy-version fallback (`0.1.0`) consistent with older CNI inputs.

### Risks / edge cases
- Missing `cniVersion` silently maps to `0.1.0`; can hide malformed or unexpectedly modern input.
- Only registered versions are creatable; unknown versions will fail downstream in `convert.Create`.
- `DecodeVersion` error text says “network config” even though function is used for config or result JSON.

### Study notes
- Review `pkg/types/internal` `Create` implementation to confirm registration mechanism and error paths.
- Cross-check behavior against CNI spec expectations for absent `cniVersion`.
- Verify how vendored `020/040/100` packages expose/init registration and what conversion matrix is supported.

