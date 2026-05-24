# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/create/create.go

Source group: `group-033253-fc00e2a2dacd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/types/create/create.go`

**Purpose**
- Provides a small factory layer for constructing `types.Result` from CNI JSON.
- Handles version detection (`cniVersion`) and delegates actual parsing/instantiation to internal conversion logic.
- Supplies backward-compatible default version behavior (`0.1.0`) when `cniVersion` is absent.

**Important symbols / configuration**
- `DecodeVersion(jsonBytes []byte) (string, error)`
  - Unmarshals only `cniVersion`.
  - Returns `"0.1.0"` if missing.
  - Wraps JSON decode errors with context.
- `Create(version string, bytes []byte) (types.Result, error)`
  - Direct pass-through to `convert.Create(version, bytes)`.
- `CreateFromBytes(bytes []byte) (types.Result, error)`
  - Calls `DecodeVersion`, then `convert.Create`.

**Dependencies**
- Stdlib: `encoding/json`, `fmt`.
- CNI public type: `github.com/containernetworking/cni/pkg/types`.
- Blank imports for version packages:
  - `pkg/types/020`
  - `pkg/types/040`
  - `pkg/types/100`
- Internal converter: `pkg/types/internal` as `convert`.

**Integration role**
- Acts as the entry point for callers that receive raw CNI config/result JSON and need a typed `Result`.
- Blank imports imply registry-style initialization side effects; this file ensures supported spec versions are registered before conversion.
- Sits between external consumers and internal versioned parsing machinery.

**Risks / edge cases**
- Silent default to `0.1.0` may mask malformed or incomplete inputs that forgot `cniVersion`.
- Supported versions are constrained to what is blank-imported here; missing newer version packages would fail conversion later.
- Error text in `DecodeVersion` says “network config” even when input may be a result JSON (minor ambiguity).

**Study notes**
- To understand actual object creation, inspect `pkg/types/internal` (`convert.Create`) and version package init registration.
- Trace how each version package (`020/040/100`) registers decoders/converters to see compatibility guarantees.
- Verify downstream call sites rely on default `0.1.0` behavior and whether that is still desired in modern CNI flows.

