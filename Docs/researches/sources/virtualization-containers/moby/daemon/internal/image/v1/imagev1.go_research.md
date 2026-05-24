# Research: sources/virtualization-containers/moby/daemon/internal/image/v1/imagev1.go

Source group: `group-032459-f1d61c920ef9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/image/v1/imagev1.go`

### Purpose
Provides legacy v1 image-ID generation logic (`CreateID`) for backward compatibility with older Docker/Moby clients by hashing a JSON config derived from `V1Image` plus explicit `layer_id` and optional `parent`.

### Important symbols / configuration
- `CreateID(v1Image image.V1Image, layerID layer.ChainID, parent digest.Digest) (digest.Digest, error)`
  - Clears `v1Image.ID` before hashing, so prior ID value does not affect computed digest.
  - Marshals `v1Image` to JSON, then unmarshals into `map[string]*json.RawMessage` to mutate fields.
  - Injects:
    - `config["layer_id"] = rawJSON(layerID)`
    - `config["parent"] = rawJSON(parent)` only when `parent != ""`.
  - Re-marshals modified map and returns `digest.FromBytes(configJSON)`.
  - Emits debug log: `CreateV1ID <json>`.
- `rawJSON(value any) *json.RawMessage`
  - Marshals arbitrary value into `json.RawMessage` pointer.
  - Returns `nil` if marshalling fails (silent failure behavior).

### Dependencies
- Stdlib: `context`, `encoding/json`.
- External:
  - `github.com/containerd/log` for debug logging.
  - `github.com/opencontainers/go-digest` for digest creation/type.
- Internal:
  - `daemon/internal/image` (`V1Image`).
  - `daemon/internal/layer` (`ChainID`).

### Integration role
Sits in daemon image internals as a compatibility bridge for legacy v1 identity semantics, likely used where modern image metadata must still interoperate with old client expectations.

### Risks / edge cases
- Commented known incompatibility: `FIXME` notes slight mismatch with RootFS logic.
- Uses map re-marshalling; output hash depends on JSON encoding behavior and field treatment.
- `rawJSON` can return `nil` on marshal error without surfacing error, potentially producing missing/null fields silently.
- Debug logging includes full config JSON, which may expose metadata in logs.

### Study notes
- Compare this v1 hash path against current RootFS-based ID logic to understand divergence impact.
- Trace call sites of `CreateID` to see when legacy path is still exercised.
- Validate whether silent `rawJSON` failure is acceptable or should be error-propagated in future hardening.

