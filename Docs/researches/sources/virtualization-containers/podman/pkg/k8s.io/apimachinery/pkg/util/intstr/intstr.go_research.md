# Research: sources/virtualization-containers/podman/pkg/k8s.io/apimachinery/pkg/util/intstr/intstr.go

Source group: `group-034727-55f334063e52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/k8s.io/apimachinery/pkg/util/intstr/intstr.go`

### Purpose
Defines `IntOrString`, a Kubernetes utility type for fields that may be either numeric (`int32`) or textual (e.g., named port). It preserves this dual representation through JSON marshal/unmarshal so API payloads can accept either form.

### Important symbols / configuration
- `type IntOrString struct { Type, IntVal, StrVal }`
  - `Type` indicates active variant (`Int` or `String`).
- `type Type int64` with constants:
  - `Int`
  - `String`
- Constructors/parsers:
  - `FromInt(int) IntOrString` (casts to `int32`)
  - `FromString(string) IntOrString`
  - `Parse(string) IntOrString` (`Atoi`-based auto-detect)
- Behavior helpers:
  - `(*IntOrString).String() string`
  - `(*IntOrString).IntValue() int` (best-effort parse if string)
- Serialization:
  - `(*IntOrString).UnmarshalJSON([]byte) error`
  - `(IntOrString).MarshalJSON() ([]byte, error)`
- Generation metadata comments:
  - protobuf/openapi markers for Kubernetes codegen integration.

### Dependencies
- Standard library only:
  - `encoding/json` for JSON representation passthrough
  - `strconv` for numeric/string conversion
  - `fmt` for impossible-type error formatting

### Integration role
This is a foundational API-machinery primitive used broadly in Kubernetes-style object schemas. In Podman vendored Kubernetes code, it supports compatibility with K8s resource specs where fields can be literal numbers or symbolic strings.

### Risks / edge cases
- `UnmarshalJSON` assumes non-empty input (`value[0]`), so empty byte slices would panic.
- `FromInt(int)` silently narrows to `int32`; large `int` values can overflow.
- `IntValue()` ignores parse errors and returns `0`, which can hide invalid string input.
- `Parse()` treats parseable numeric strings as `Int`, potentially losing original formatting semantics (e.g., leading zeros).
- `MarshalJSON()` default branch returns an “impossible” error if `Type` is corrupted.

### Study notes
- This is effectively a tagged union with manual discriminator management.
- The design prioritizes wire-format flexibility and backward compatibility over strict validation.
- TODO indicates intended future rename (`Int32OrString`) to reflect real integer width.

