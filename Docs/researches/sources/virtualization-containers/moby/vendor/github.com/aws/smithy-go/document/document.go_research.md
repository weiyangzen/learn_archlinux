# Research: sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/document/document.go

Source group: `group-033029-1d75699349e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/document/doc.go`
- **Purpose**: Package-level contract for Smithy “document” handling (protocol-agnostic JSON-like model with strings, arbitrary-precision numbers, booleans, null, lists, maps).
- **Important symbols/config**: No code symbols here; this file defines intended semantics and points users to `Marshaler`/`Unmarshaler` behavior.
- **Dependencies**: None directly.
- **Integration role**: Serves as the conceptual entrypoint for AWS Smithy document serde used by generated/service-specific client document packages.
- **Risks**: Misreading this as a full implementation file; actual behavior is in adjacent files and protocol-specific client code.
- **Study notes**: Treat this as the schema/expectation layer, not runtime logic.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/document/document.go`
- **Purpose**: Defines core serde interfaces and shared numeric/sentinel types for Smithy document encoding/decoding.
- **Important symbols/config**:
  - `Marshaler` / `Unmarshaler`: protocol-specific byte serde interfaces.
  - Struct tag contract: ``document:"name,omitempty"``, `"-"`, etc.; controls field naming/omission.
  - `NoSerde` + internal `noSerde` + `IsNoSerde(...)`: opt-out sentinel mechanism for document serde.
  - `Number` (string-backed arbitrary-precision representation) with conversion helpers:
    - `Int64`, `Uint64`, `Float32`, `Float64`, `BigInt`, `BigFloat`, `String`.
- **Dependencies**: `fmt`, `math/big`, `strconv`.
- **Integration role**: Shared abstraction layer consumed by Smithy protocol implementations; enables consistent type mapping and field-tag behavior across AWS client code.
- **Risks**:
  - Marshaling cyclic graphs causes infinite recursion (explicitly unsupported).
  - `time.Time` unsupported and should be represented by app-level string/number.
  - Unsupported kinds (chan/complex/func) are skipped, which can silently drop data.
  - `BigInt()` error message says `"failed to convert to big.Float"` (likely copy/paste defect; confusing diagnostics).
- **Study notes**:
  - `Number` preserves lexical numeric form until explicit conversion (useful for precision-sensitive paths).
  - Unmarshal into `interface{}` yields `document.Number` for numbers (not plain `float64`), which affects downstream type assertions.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/document/errors.go`
- **Purpose**: Centralized error taxonomy for marshal/unmarshal failures.
- **Important symbols/config**:
  - `UnmarshalTypeError`: type mismatch without wrapped inner error.
  - `InvalidUnmarshalError`: invalid destination target (`nil`, non-pointer, nil pointer case messaging).
  - `UnmarshalError`: wraps underlying error (`Unwrap()` implemented).
  - `InvalidMarshalError`: invalid marshal input/state.
- **Dependencies**: `fmt`, `reflect`.
- **Integration role**: Gives callers structured failure classes for precise handling/logging in Smithy document pipelines.
- **Risks**:
  - Error handling can be too string-based if callers don’t type-assert concrete error structs.
  - `reflect.Type` can be `nil`; code handles this, but callers should avoid assuming non-nil metadata.
- **Study notes**:
  - Distinction between `UnmarshalTypeError` vs `UnmarshalError` is important: one is direct type incompatibility, the other preserves causal chain via wrapping.

