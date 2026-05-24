# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/protowire/wire.go

Source group: `group-028218-dec28bd5acac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/protowire/wire.go`

**Purpose**
- Provides low-level protobuf wire-format encode/decode primitives (tags, varints, fixed32/64, bytes, groups, zigzag, bool).
- Focuses on raw field parsing/formatting, not full message marshaling (`proto` package handles full messages).

**Important Symbols / Configuration**
- Types and bounds:
  - `type Number int32`, `type Type int8`
  - Field number constants: `MinValidNumber`, reserved range `19000..19999`, `MaxValidNumber`
  - `DefaultRecursionLimit = 10000` for nested group parsing safety
- Wire types:
  - `VarintType`, `Fixed32Type`, `Fixed64Type`, `BytesType`, `StartGroupType`, `EndGroupType`
- Error model:
  - Internal negative error codes (`errCodeTruncated`, `errCodeOverflow`, etc.)
  - Public conversion via `ParseError(int) error`
  - Parsing funcs return `(value, n)` or `(…, n)` where `n < 0` means parse error code
- Core parse/encode APIs:
  - Field/tag: `ConsumeField`, `ConsumeFieldValue`, `ConsumeTag`, `AppendTag`, `EncodeTag`, `DecodeTag`, `SizeTag`
  - Scalars: `AppendVarint`/`ConsumeVarint`/`SizeVarint`, fixed32/64 append/consume/size
  - Length-delimited: bytes/string/group append/consume/size
  - Value transforms: `EncodeZigZag`/`DecodeZigZag`, `EncodeBool`/`DecodeBool`
- Performance-sensitive implementation details:
  - `AppendVarint` unrolled by size range
  - `ConsumeVarint` fully unrolled up to 10 bytes
  - `SizeVarint` uses `bits.LeadingZeros64` with compiler/CPU-focused micro-optimizations

**Dependencies**
- Stdlib: `io` (EOF mapping), `math` (int32 bound in tag decode), `math/bits` (size computation)
- Internal protobuf package: `google.golang.org/protobuf/internal/errors` for sentinel error values

**Integration Role**
- Foundational utility layer for vendored protobuf stack in Buildah dependency tree.
- Upstream callers can parse raw wire records incrementally and map negative lengths through `ParseError`.
- Serves as a correctness/performance-critical boundary when handling untrusted protobuf bytes.

**Risks**
- API contract is easy to misuse if callers forget `n < 0` checks before slicing/advancing.
- Group parsing is recursive; protected by limit, but very deep/malicious inputs can still trigger recursion-depth failures.
- `ConsumeTag` enforces `num >= 1`, but semantic checks like reserved field-number range are not enforced there.
- `DecodeTag` can return `Number(-1)` on overflow; downstream code must handle invalid numbers.
- Denormalized varints and malformed inputs require careful handling; code includes specific logic (notably in `ConsumeGroup`) to avoid truncation mistakes.

**Study Notes**
- This file uses a “negative length = error code” pattern for speed/low allocation; `ParseError` is the bridge to Go `error`.
- Group wire type support is retained for compatibility, despite modern protobuf usage favoring length-delimited submessages.
- Reading order for understanding: `ConsumeVarint`/`AppendVarint` -> tag encode/decode -> `ConsumeFieldValue` dispatch -> bytes/group helpers.

