# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/protowire/wire.go

Source group: `group-034482-a3a2713a9436`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/protowire/wire.go`

### Purpose
Low-level protobuf wire-format codec utilities used to parse/encode raw fields, tags, and scalar wire representations. This is infrastructure below high-level `proto` marshaling/unmarshaling.

### Important Symbols / Configuration
- Types/constants:
  - `Number` (field number), `Type` (wire type).
  - Field-number bounds: `MinValidNumber`, `MaxValidNumber`, reserved range constants.
  - Wire types: `VarintType`, `Fixed32Type`, `Fixed64Type`, `BytesType`, `StartGroupType`, `EndGroupType`.
  - `DefaultRecursionLimit = 10000` for nested group parsing.
- Error model:
  - Internal negative error codes (`errCode*`) returned by `Consume*` APIs.
  - `ParseError(int)` maps code to concrete `error` (`io.ErrUnexpectedEOF`, invalid field number, overflow, etc.).
- Core parsing/encoding:
  - Field flow: `ConsumeField` -> `ConsumeTag` + `ConsumeFieldValue`.
  - Tag conversions: `EncodeTag`, `DecodeTag`, `AppendTag`, `SizeTag`.
  - Varint: `AppendVarint`, `ConsumeVarint`, `SizeVarint` (optimized with `bits.LeadingZeros64`).
  - Fixed-width: `Append/Consume/SizeFixed32`, `Append/Consume/SizeFixed64`.
  - Length-delimited: `Append/Consume/SizeBytes`, `AppendString`, `ConsumeString`.
  - Groups: `AppendGroup`, `ConsumeGroup`, `SizeGroup`, recursion-aware `consumeFieldValueD`.
  - Scalar transforms: `Encode/DecodeZigZag`, `Encode/DecodeBool`.

### Dependencies
- Stdlib: `io`, `math`, `math/bits`.
- Internal protobuf package: `google.golang.org/protobuf/internal/errors`.

### Integration Role
- Vendored dependency in Moby’s tree; serves as foundational wire codec for protobuf handling in vendored modules.
- Designed for callers that need precise byte-level control; higher-level message APIs are explicitly delegated to `google.golang.org/protobuf/proto`.

### Risks / Edge Cases
- Negative-length return convention is easy to misuse if caller forgets `n < 0` checks.
- Group parsing recursion relies on `DefaultRecursionLimit`; malformed deeply nested input can trigger recursion-depth errors.
- `ConsumeGroup` trims denormalized varint tails; subtle behavior if caller expects raw end-marker bytes untouched.
- `DecodeTag` may return `Number(-1)` on overflow; callers must validate field numbers (`IsValid` / `ConsumeTag` path).
- Reserved/invalid wire types and field numbers are rejected; mixed handling paths can produce generic `errParse`.

### Study Notes
- This file prioritizes speed and allocation-free slice operations (`Append*`, direct indexing).
- Varint decoding is manually unrolled (10-byte max) for performance and deterministic overflow/truncation checks.
- Good place to understand protobuf binary compatibility and parser hardening behaviors before touching higher-level proto logic.

