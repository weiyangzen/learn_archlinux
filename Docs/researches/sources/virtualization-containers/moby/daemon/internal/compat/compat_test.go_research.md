# Research: sources/virtualization-containers/moby/daemon/internal/compat/compat_test.go

Source group: `group-032445-14369255cb9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/internal/compat/compat.go`

**Purpose**
- Provides a JSON compatibility wrapper to shape API responses for older clients without mutating source structs.
- Supports additive legacy fields and field omission during marshaling.

**Important symbols / configuration**
- `type Wrapper`: holds `Base`, `extraFields`, `omitFields`; implements `MarshalJSON()`.
- `MarshalJSON()` flow:
1. Marshal `Base` via `toJSON`.
2. Fast-path return if no options.
3. Unmarshal into `map[string]any`, delete omitted keys, merge extra fields, re-marshal.
- `appendFields(src, dst)`:
1. Recursive merge for nested `map[string]any`.
2. Additive-only: does not overwrite existing non-`nil` destination values.
3. If destination key exists as `nil`, it is replaced.
- `toJSON(v)`:
1. Uses `json.Encoder` with `SetEscapeHTML(false)`.
2. Trims trailing newline introduced by `Encode`.
- Options API:
- `Option func(*options)`
- `WithExtraFields(map[string]any)` accumulates extra fields; earlier option calls win on conflicts.
- `WithOmittedFields(...string)` appends omitted keys.
- `Wrap(base, opts...)` constructs configured wrapper.

**Dependencies**
- Standard library only: `bytes`, `encoding/json`.

**Integration role**
- Internal daemon utility for backward-compatible response shaping at API boundaries.
- Can be nested (`Wrapper` as extra field value) to apply compatibility transforms in sub-objects too.

**Risks / edge cases**
- Marshal/unmarshal roundtrip through `map[string]any` can lose strict type fidelity in transformed branch (acceptable for JSON output path, but notable).
- `WithOmittedFields` duplicates are not deduplicated (benign, minor overhead).
- Merge semantics are strictly additive; cannot replace existing non-`nil` fields (explicitly noted by TODO in tests).
- Only works meaningfully for JSON object outputs; non-object base values would fail unmarshal into `map[string]any`.

**Study notes**
- Behavior intentionally preserves existing output values; compatibility fields are “fill missing only.”
- Nil destination fields are treated as missing and can be populated by compatibility extras.

---

### FILE: `sources/virtualization-containers/moby/daemon/internal/compat/compat_test.go`

**Purpose**
- Validates wrapper behavior for base, omit, additive merge, nested wrapping, nil-pointer replacement, and HTML non-escaping.

**Important symbols / scenarios**
- Test fixtures:
- `Info` with JSON tags and optional nested pointer.
- `NestedStruct` for nested merge validation.
- `TestWrap`:
- Covers no options, extra fields, omitted fields, combined behavior.
- Confirms deterministic expected JSON strings.
- Includes commented TODO for future “replace” semantics (currently unsupported by merge rules).
- `TestWrapNilPtrField`:
- Verifies `extraFields` can populate `null` base fields (`intfield`, `structfield`) due to nil-replacement behavior.
- `TestNestedCompat`:
- Confirms nesting `compat.Wrap` instances composes correctly.
- `TestCompatDoesntEscapeHTML`:
- Confirms `<`/`&` remain unescaped when encoding wrapped output with `SetEscapeHTML(false)`.

**Dependencies**
- Standard lib: `bytes`, `encoding/json`, `strings`, `testing`.
- External test helpers: `gotest.tools/v3/assert`, `gotest.tools/v3/assert/cmp`.

**Integration role**
- Serves as executable contract for compatibility semantics used by daemon response shaping.
- Documents intended merge policy and non-escaping behavior critical for API output parity.

**Risks / gaps**
- Tests assert raw JSON string equality; this is strict and catches ordering expectations but may be brittle if map-encoding behavior changes.
- No explicit test for non-object `Base` marshal path failure.
- No coverage for conflicting nested object/non-object key types beyond implicit behavior.

**Study notes**
- Test suite clarifies design intent: additive compatibility layer, omission support, nested composition, and exact JSON output characteristics.

