# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/json/json.go

Source group: `group-029348-20180773d838`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/json/json.go`

**Purpose**
- Provides a Kubernetes vendored JSON utility wrapper compatible with common `encoding/json` call patterns while enforcing Kubernetes-specific unmarshal behavior.
- Ensures JSON object keys are case-sensitive and preserves integer semantics when decoding into `interface{}`-typed structures.

**Important symbols / configuration**
- `NewEncoder(w io.Writer) *json.Encoder`: passthrough to `encoding/json.NewEncoder`.
- `Marshal(v interface{}) ([]byte, error)`: passthrough to `encoding/json.Marshal`.
- `Unmarshal(data []byte, v interface{}) error`: delegates to `kjson.UnmarshalCaseSensitivePreserveInts`.
- `maxDepth = 10000`: recursion guard for nested map/slice traversal.
- `ConvertInterfaceNumbers`, `ConvertMapNumbers`, `ConvertSliceNumbers`: recursive walkers converting `json.Number` to `int64` or `float64`.
- `convertNumber(n json.Number)`: tries `Int64()` first, falls back to `Float64()`.

**Dependencies**
- Standard library: `encoding/json`, `fmt`, `io`.
- External: `sigs.k8s.io/json` (aliased `kjson`) for stricter/case-sensitive unmarshal with int preservation.

**Integration role**
- Acts as a drop-in utility layer in Kubernetes/containerd vendored code where callers expect `encoding/json`-like API but need Kubernetes decoding semantics.
- Number-conversion helpers support post-unmarshal normalization of dynamic objects (`map[string]interface{}`, `[]interface{}`), useful in generic API object handling.

**Risks / edge cases**
- Numeric precision/overflow risks on fallback to `float64` for non-`int64` values.
- Deeply nested/untrusted JSON may trigger `maxDepth` errors; this is protective but can reject extreme valid payloads.
- Conversion only handles `json.Number`, map, and slice branches; other numeric representations are untouched.
- In-place mutation of maps/slices may surprise callers if shared references are reused.

**Study notes**
- `Unmarshal` behavior differs materially from plain `encoding/json.Unmarshal`; this is the key semantic choice in this file.
- Recursion guard is implemented in map/slice converters (depth increments on descent), so callers should pass a sensible initial depth (typically `0`).
- Design balances compatibility (wrapper functions) with targeted behavioral overrides (case sensitivity + int preservation).

