# Research: sources/virtualization-containers/podman/pkg/bindings/internal/util/util.go

Source group: `group-034683-e15f9e5970a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/internal/util/util.go`

### Purpose
Utility helpers for converting reflected option structs into HTTP query parameters (`url.Values`) in Podman bindings. The file centers on identifying “simple” scalar types, serializing them safely, and skipping unset optional fields.

### Important Symbols / Behavior
- `IsSimpleType(f reflect.Value) bool`
  - Treats values as simple if they implement `fmt.Stringer` or are one of:
    - `bool`, `int`, `int64`, `uint`, `uint64`, `string`.
- `SimpleTypeToParam(f reflect.Value) string`
  - Converts simple values to string form for query params.
  - Uses `String()` for `fmt.Stringer`.
  - Panics if called with non-simple type (caller must guard via `IsSimpleType`).
- `Changed(o any, fieldName string) bool`
  - Checks whether a struct field is set by testing `!value.IsNil()`.
  - Implies expected pattern: option struct fields are pointer types to encode “unset vs set”.
- `ToParams(o any) (url.Values, error)`
  - Main serializer from options object to query params.
  - Skips nil input and nil pointers.
  - For each struct field:
    - includes only “changed” fields (`Changed`).
    - default param name is lowercased field name.
    - `schema` tag overrides name; `schema:"-"` skips field.
  - Supports:
    - simple scalars via `Set`.
    - slices of simple types via repeated `Add`.
    - maps serialized as JSON string (using `jsoniter`), then `Set`.

### Dependencies
- Standard library: `errors`, `fmt`, `net/url`, `reflect`, `strconv`, `strings`.
- External: `github.com/json-iterator/go` (`ConfigCompatibleWithStandardLibrary`) for map JSON encoding.

### Integration Role
Acts as internal glue between typed binding option structs and HTTP querystring construction. It enforces a pointer-based optional-field contract and normalizes values before request dispatch.

### Risks / Edge Cases
- `Changed` uses `IsNil`; non-nilable field kinds would panic if present in processed structs.
- `ToParams` calls `f.Elem()` on pointer fields after `Changed`; if contract breaks (nil pointer slips through), panic risk.
- Slice elements are not dereferenced; slice of pointers to simple types will fail validation.
- Map key handling assumes `string` keys (`iter.Key().Interface().(string)`), can panic for other key types.
- Comment says map keys are lowercased, but code currently copies keys unchanged.
- `SimpleTypeToParam` panic is intentional but unforgiving if guards are bypassed.

### Study Notes
- This file encodes an important API design choice: pointer fields represent “field was set”.
- `schema` tags are central to wire-format compatibility; lowercased field names are fallback only.
- Map values are passed as a JSON blob in a single query parameter, unlike slices which become repeated keys.

