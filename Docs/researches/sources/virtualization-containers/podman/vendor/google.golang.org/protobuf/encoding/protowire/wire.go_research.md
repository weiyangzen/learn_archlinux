# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/protowire/wire.go

Source group: `group-035996-6095de0f8e82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/protowire/wire.go`

**Purpose**
- Low-level protobuf wire-format toolkit: parse (`Consume*`), encode (`Append*`/`Encode*`), and size (`Size*`) raw field/tag/value data.
- Explicitly not full message marshal/unmarshal; this is the primitive layer used underneath higher-level protobuf APIs.

**Important symbols / configuration**
- Core types:
  - `type Number int32` (field number), with validity bounds: `MinValidNumber=1`, `MaxValidNumber=1<<29-1`, reserved range `19000..19999`.
  - `type Type int8` with wire types: `VarintType`, `Fixed32Type`, `Fixed64Type`, `BytesType`, `StartGroupType`, `EndGroupType`.
- Parsing error model:
  - Internal negative error codes (`errCodeTruncated`, `errCodeOverflow`, etc.) returned in length slots.
  - `ParseError(n int) error` maps those codes to Go errors (`io.ErrUnexpectedEOF`, typed parse errors).
- Recursion guard:
  - `DefaultRecursionLimit = 10000`.
  - Group parsing routes through `consumeFieldValueD(..., depth)` and fails with `errCodeRecursionDepth` when exhausted.
- Key APIs:
  - Field/tag: `ConsumeField`, `ConsumeFieldValue`, `ConsumeTag`, `AppendTag`, `DecodeTag`, `EncodeTag`.
  - Wire primitives: `ConsumeVarint`/`AppendVarint`, `ConsumeFixed32/64`, `ConsumeBytes`, `ConsumeString`, `ConsumeGroup`.
  - Sizing: `SizeVarint`, `SizeTag`, `SizeFixed32/64`, `SizeBytes`, `SizeGroup`.
  - Scalar transforms: zig-zag and bool encode/decode helpers.

**Dependencies**
- Stdlib: `io` (EOF error), `math` (int32 bound check), `math/bits` (`SizeVarint` bit math optimization).
- Internal protobuf package: `google.golang.org/protobuf/internal/errors` for package-consistent error values.

**Integration role**
- Acts as the shared wire codec layer for vendored protobuf handling in Podman’s dependency tree.
- Enables performant streaming/partial decode behavior without allocating full message structs.
- Group handling includes strict end-marker matching (`errCodeEndGroup`) to preserve wire correctness.

**Risks / edge cases**
- Callers must treat negative lengths as errors and convert via `ParseError`; ignoring this can silently mis-parse.
- `ConsumeTag` only checks `num >= MinValidNumber`; semantic checks like reserved range validity are not enforced there.
- Deeply nested groups can hit recursion depth limit.
- `ConsumeGroup` trims denormalized varint bytes at tail; subtle behavior if callers assume canonical encoding only.
- `DecodeTag` returns `Number(-1)` on overflow; downstream code must validate.

**Study notes**
- `AppendVarint`/`ConsumeVarint` are heavily unrolled for speed; useful reference for branch-optimized varint code.
- `SizeVarint` contains architecture/compiler-aware micro-optimizations (`bits.LeadingZeros64`, `v |= 1` trick).
- Error-by-negative-length is a deliberate design for allocation-free fast paths in hot decode loops.

