# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/protowire/wire.go

Source group: `group-037747-14de041dadb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/protowire/wire.go`

### Purpose
Low-level protobuf wire-format codec utilities: parse/append tags and primitive wire values directly on `[]byte`, with explicit length/error-code returns for fast, allocation-light decoding.

### Important symbols and configuration
- Types/constants:
  - `Number` (field number), `Type` (wire type).
  - Field-number bounds: `MinValidNumber`, `MaxValidNumber`, reserved range `19000..19999` (declared but not enforced here except generic validity check).
  - Wire types: `VarintType`, `Fixed32Type`, `Fixed64Type`, `BytesType`, `StartGroupType`, `EndGroupType`.
  - `DefaultRecursionLimit = 10000` for nested group parsing.
- Error model:
  - Internal negative error codes (`errCodeTruncated`, `errCodeOverflow`, etc.) returned as negative lengths.
  - `ParseError(int)` maps codes to concrete errors (`io.ErrUnexpectedEOF`, invalid field number, overflow, reserved type, end-group mismatch).
- Core parse/encode entry points:
  - Field-level: `ConsumeField`, `ConsumeFieldValue`, `ConsumeTag`, `AppendTag`.
  - Primitive wire values: `Consume/Append/SizeVarint`, `Fixed32`, `Fixed64`, `Bytes`, `String`, `Group`.
  - Tag conversion: `EncodeTag`, `DecodeTag`.
  - Scalar transforms: ZigZag (`EncodeZigZag`, `DecodeZigZag`) and bool encode/decode.

### Dependencies
- Stdlib: `io`, `math`, `math/bits`.
- Internal protobuf package: `google.golang.org/protobuf/internal/errors`.
- No external runtime/config dependencies; pure byte-slice logic.

### Integration role
- Foundational helper layer under protobuf marshal/unmarshal stacks.
- Intended for callers that need raw wire control (streaming/partial parsers, custom codecs) rather than full message APIs.
- In Skopeo vendored tree, this is transitive infrastructure used by components relying on Go protobuf internals.

### Risks and edge cases
- Caller contract risk: many functions return `(value, n int)` where `n<0` means error; misuse can silently corrupt parse flow.
- `ConsumeTag` rejects `num < 1`; overflow in `DecodeTag` yields `-1` number.
- Reserved wire types are rejected (`errCodeReserved`), but reserved *field-number range* is not explicitly blocked during consume.
- Group handling is recursive; depth guard exists, but malformed deeply nested input can still be a CPU hot path until limit is hit.
- `ConsumeString` converts bytes to string (copy/alloc), unlike most other slice-based operations.
- `ConsumeGroup` has denormalized-varint trimming logic for end marker; subtle behavior worth testing against malformed encodings.

### Study notes
- Varint code is intentionally unrolled for speed (`ConsumeVarint`, `AppendVarint`), avoiding loops in hot paths.
- `SizeVarint` uses bit tricks (`bits.LeadingZeros64`) and compiler-aware micro-optimizations; comments document architecture/compiler rationale.
- This file encodes protobuf wire semantics, including legacy groups, so it is useful for debugging raw protobuf bytes and wire-compat issues.

